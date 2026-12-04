"""Single-window offline launch/profile adapter. No account or GM UI imports."""
import asyncio
import hashlib
import json
import os
from pathlib import Path
import secrets
import sqlite3
import sys
import threading
import time
import xml.etree.ElementTree as ET
from contextlib import closing
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parent
NATIVE_MANIFEST=ROOT/'backend/assets/native-entry-manifest.json'
TARGET_SHA='59784c80eb90f47e13e72469a293d2fc9ff3d3e5c309e1896c838060f62ac896'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'backend'))
sys.path.insert(0,str(ROOT/'adapter'))


def no_secondary_ui(event,args):
    if event=='import' and args:
        name=str(args[0])
        forbidden={'tkinter','launcher','launcher_ui','launcher_access','gm_tool','gm_service','multiplayer_ui'}
        if name.split('.')[0] in forbidden or name.rsplit('.',1)[-1] in forbidden:
            raise ImportError('Pure offline entry does not load account or GM windows')
sys.addaudithook(no_secondary_ui)


def local_path(value):
    from python_desktop_adapter import checked_path
    return checked_path(Path(value),within_case=False)


def preferences(*, require_save=True):
    path=ROOT/'config/runtime.local.xml'
    if not path.is_file():raise ValueError('Select the game executable and save directory first.')
    raw=path.read_bytes()
    if len(raw)>65536 or b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():raise ValueError('Invalid launch configuration.')
    doc=ET.fromstring(raw)
    if doc.tag!='OfflineRuntimeSettings':raise ValueError('Launch configuration version mismatch.')
    def resolve(name):
        value=doc.findtext(name) or ''
        if not value:raise ValueError('Select the game executable and save directory first.')
        path=Path(value)
        return local_path(path if path.is_absolute() else ROOT/path)
    return {'game':resolve('ClientExecutable'),'save':resolve('SaveDirectory') if require_save else None,
            'echo':doc.findtext('EchoCompatibility','false').lower()=='true'}


def verified_game(exe):
    exe=local_path(exe)
    if not exe.is_file() or exe.name.lower()!='m1-win64-shipping.exe':raise ValueError('Select the correct M1 executable.')
    from build_info import TARGET_CLIENT_SHA256
    if TARGET_CLIENT_SHA256!=TARGET_SHA:raise ValueError('Backend differs from new client registration.')
    with exe.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=TARGET_SHA:raise ValueError('Client version mismatch. Select the supported 773919 version.')
    return TARGET_SHA


def inspect_profile(directory):
    """Read-only admission; never invoke constructors that recreate a missing DB."""
    directory=local_path(directory)
    if not directory.is_dir():raise ValueError('Selected save directory does not exist; no new save or fallback directory will be created.')
    manifest=directory/'world-profile-773919.json'
    if not manifest.is_file():raise ValueError('This directory lacks the new save ownership record; old saves will not be marked as new.')
    account_db=directory/'launcher-accounts.sqlite3'
    if not account_db.is_file():raise ValueError('This is not a compatible offline save directory; old or incomplete saves will not be overwritten.')
    def read_db(path,version,query):
        if not path.is_file():raise ValueError('Save file missing; replacement progress will not be created.')
        with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
            if db.execute('PRAGMA quick_check').fetchone()[0]!='ok' or db.execute('PRAGMA user_version').fetchone()[0]!=version:
                raise ValueError('Incompatible save format or failed integrity check.')
            return db.execute(query).fetchall()
    rows=read_db(account_db,1,'SELECT account_id,username FROM launcher_accounts')
    if len(rows)!=1:raise ValueError('Select a compatible save directory containing exactly one progress record.')
    aid,name=rows[0]
    if len(aid)!=32 or any(c not in '0123456789abcdef' for c in aid):raise ValueError('Invalid offline save identifier.')
    try:
        session=json.loads((directory/'licensing/local-session.json').read_text(encoding='utf-8'))
        device=json.loads((directory/'licensing/local-device.json').read_text(encoding='utf-8'))
    except (OSError,ValueError):raise ValueError('Save ownership record missing; existing progress will not be rebuilt or overwritten.') from None
    if session.get('account_id')!=aid or session.get('username')!=name or session.get('device_id')!=device.get('id'):
        raise ValueError('Save ownership record mismatch.')
    save=local_path(directory/'saves'/aid/'characters.sqlite3')
    if not save.is_relative_to(directory):raise ValueError('Character save escapes selected directory.')
    game_accounts=read_db(save,23,'SELECT uid,name FROM accounts')
    if len(game_accounts)!=1:raise ValueError('Character progress ownership is not unique.')
    with closing(sqlite3.connect(save.as_uri()+'?mode=ro',uri=True)) as db:
        chars=db.execute('SELECT COUNT(*) FROM characters WHERE account_uid=?',(game_accounts[0][0],)).fetchone()[0]
    from world_compat_773919 import FreshWorldProfile773919
    try:FreshWorldProfile773919(SimpleNamespace(path=save),manifest,verified_game_sha256=TARGET_SHA)
    except Exception as exc:raise ValueError('New save ownership or format check failed; no rebuilding or overwriting occurred.') from exc
    return dict(directory=str(directory),account_id=aid,username=name,save=str(save),uid=game_accounts[0][0],characters=chars)


def prepare_profile(directory):
    directory=local_path(directory)
    if not directory.is_dir():raise ValueError('Create and select a save folder in the directory picker first.')
    contents=list(directory.iterdir())
    if contents:
        if not (directory/'world-profile-773919.json').is_file():
            raise ValueError('Selected folder is not empty and is not an existing new-format save. To create a save, open an empty folder and select it; original files are unchanged. Actual selection: '+str(directory))
        result=inspect_profile(directory)
        save_launcher_settings(result,preferences(require_save=False)['game'])
        return result
    game=preferences(require_save=False)['game']
    game_sha=verified_game(game)
    from world_compat_773919 import prepare_fresh_account
    # The API owns its lock and requires a still-empty root; never wrap it in a second lock.
    prepare_fresh_account(ROOT/'backend',directory,directory/'world-profile-773919.json',
                          verified_game_sha256=game_sha,purpose='tester-local')
    result=inspect_profile(directory)
    if result['characters']!=0:raise ValueError('New save did not preserve the native zero-character starting point.')
    save_launcher_settings(result,game)
    return result


def save_launcher_settings(profile,game):
    """Keep V71's real settings/backup layout without loading its Tk launcher."""
    from datetime import datetime, timezone
    from licensing_core import atomic
    directory=Path(profile['directory'])
    value={'username':profile['username'],'exe':str(game),'diagnostics_enabled':False}
    path=directory/'launcher-settings.json'
    backups=directory/'settings-backups'
    backups.mkdir(exist_ok=True)
    (directory/'runs').mkdir(exist_ok=True)
    if path.exists():
        old=path.read_bytes()
        if json.loads(old)==value:return value
        stamp=datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f')
        with (backups/(stamp+'.json')).open('xb') as output:output.write(old)
    atomic(path,(json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
    return value


def validate_components():
    from python_desktop_adapter import load_config,validate_inputs
    validate_inputs(load_config(ROOT/'config/python-backend.local.xml'))


def waypoint_diagnostic_output(directory, run):
    # This diagnostic build only records a manually selected, verified test copy.
    test_profile = ROOT/'data/test-launcher'
    if directory != test_profile:
        return None
    from python_desktop_adapter import AdapterError
    try:
        test_profile = local_path(test_profile)
        from test_profile_copy import _marker
        _marker(test_profile, local_path)
        return str(run/'waypoint-diagnostic.jsonl')
    except (OSError, ValueError, AdapterError):
        return None


def launch_config():
    prefs=preferences();profile=inspect_profile(prefs['save'])
    exe=prefs['game']
    verified_game(exe)
    # This is the same settings record exposed in data/launcher, consumed here
    # after synchronizing it with the shared configuration and verified account.
    settings=save_launcher_settings(profile,exe)
    from local_licensing import LocalLicenseClient
    client=LocalLicenseClient(ROOT/'backend',prefs['save'])
    if not client.restore() or client.account.account_id!=profile['account_id']:raise ValueError('Selected progress cannot restore local session.')
    client.validate_local()
    try:
        config=dict(exe=settings['exe'],data=str(prefs['save']),account_id=profile['account_id'],username=settings['username'],
            ticket=secrets.token_urlsafe(36),authorization=client.runtime_session(),
            native_entry_manifest=str(NATIVE_MANIFEST),
            world_profile_manifest=str(prefs['save']/'world-profile-773919.json'))
        return config,prefs,profile
    finally:client.close()


def isolated_game_arguments(original,user_dir,run):
    """Keep the old package's explicit UserDir while reusing the sealed native entry."""
    user_dir=local_path(user_dir)
    user_dir.mkdir(parents=True,exist_ok=True)
    def arguments(exe,login_port,local_appdata=None):
        argv=original(exe,login_port,local_appdata)
        if any(p.is_file() and p.stat().st_size for p in user_dir.glob('**/GameUserSettings.ini')):
            argv=[value for value in argv if value not in ('-windowed','-ResX=1280','-ResY=720')]
        argv.extend(('-SaveToUserDir','-UserDir='+str(user_dir)+os.sep,'-abslog='+str(run/'client-native.log')))
        return argv
    return arguments


def configure_echo(enabled):
    from launcher_runtime import LauncherService
    LauncherService._offline_echo=bool(enabled)
    if getattr(LauncherService,'_offline_echo_wrapped',False):return
    original=LauncherService.unknown_game_request
    def unknown(service,procedure,body):
        result=original(service,procedure,body)
        if result is None and service._offline_echo:
            service.event('GameService','echo_unknown_empty_envelope',procedure=procedure,no_business_claim=True)
            return b''
        return result
    LauncherService.unknown_game_request=unknown
    LauncherService._offline_echo_wrapped=True


def emit(run,state,**fields):
    values=dict(pid=str(os.getpid()),run=str(run),state=state)
    values.update({k:str(v).lower() if isinstance(v,bool) else str(v) for k,v in fields.items()})
    print(ET.tostring(ET.Element('offline',values),encoding='unicode'),flush=True)


def main(action,run_directory,directory=''):
    run=local_path(run_directory)
    if not run.is_relative_to(ROOT/'logs/runs'):raise ValueError('This session directory does not belong to the current launcher.')
    run.mkdir(parents=True,exist_ok=True)
    result=dict(action=action,pid=os.getpid(),game_started=False,success=False)
    try:
        validate_components()
        if action=='prepare-profile':
            result['requested_directory']=str(directory)
            result.update(profile=prepare_profile(directory),success=True)
        elif action in ('prepare-test-profile','use-test-profile'):
            from test_profile_copy import prepare_test_profile, use_test_profile
            operation=prepare_test_profile if action=='prepare-test-profile' else use_test_profile
            result.update(profile=operation(ROOT,directory,local_path=local_path,
                preferences=preferences,inspect_profile=inspect_profile),success=True)
        elif action=='import-legacy':
            from legacy_import import migrate
            request=json.loads(directory)
            result.update(profile=migrate(request['source'],request.get('expected_game_name',''),request.get('source_fingerprint','')),success=True)
        elif action=='inspect-legacy':
            from legacy_import import candidates
            result.update(profile={'candidates_json':json.dumps(candidates(directory),ensure_ascii=False)},success=True)
        elif action in ('launch','launch-plan'):
            config,prefs,profile=launch_config()
            result['profile']=dict(directory=profile['directory'],save=profile['save'],characters=profile['characters'])
            os.environ['GPW_OFFLINE_PROFILE_ROOT']=str(prefs['save'])
            from client_state import prepare_client_state,environment
            client_state=prepare_client_state(ROOT,profile)
            for name,folder in environment(client_state).items():os.environ[name]=str(folder)
            import launcher_runtime as runtime
            runtime.game_arguments=isolated_game_arguments(runtime.game_arguments,client_state['user'],run)
            if action=='launch-plan':
                result.update(success=True,authentication_prepared=True,echo=prefs['echo'],
                    arguments=runtime.game_arguments(prefs['game'],17001),native_runtime='launcher_runtime.run',
                    native_entry_manifest=config['native_entry_manifest'],
                    world_profile_manifest=config['world_profile_manifest'],
                    target_protocol_revision=773919,target_game_sha256=TARGET_SHA)
                result['client_user_dir']=str(client_state['user'])
                result['client_local_appdata']=str(client_state['local'])
            else:
                stop=threading.Event()
                def watch():
                    while not stop.wait(0.2):
                        if (run/'stop-requested').exists():stop.set()
                threading.Thread(target=watch,daemon=True).start()
                def event(kind,**values):
                    text=values.get('text','').replace('Launcher Account','Offline Save').replace('Account','Save')
                    if kind=='started':result['game_started']=True
                    emit(run,kind,message=text,gamePid=values.get('pid',0))
                runtime.emit=event
                configure_echo(prefs['echo'])
                diagnostic_output = waypoint_diagnostic_output(prefs['save'], run)
                if diagnostic_output:
                    config['waypoint_diagnostic_output'] = diagnostic_output
                try:asyncio.run(runtime.run(config,stop))
                finally:stop.set()
                result['success']=True
        else:raise ValueError('Unknown offline operation.')
        emit(run,'complete',success=True)
        return 0
    except Exception as exc:
        result['error']=str(exc)
        emit(run,'error',message=str(exc))
        return 2
    finally:
        doc=ET.Element('offlineResult',action=action,pid=str(os.getpid()),success=str(result['success']).lower(),gameStarted=str(result['game_started']).lower())
        ET.SubElement(doc,'error').text=result.get('error','')
        for key,value in result.get('profile',{}).items():ET.SubElement(doc,key).text=str(value)
        (run/'offline-result.xml').write_bytes(ET.tostring(doc,encoding='utf-8',xml_declaration=True))
        (run/'offline-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
