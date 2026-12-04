"""Explicitly selected, copy-only V71 import; never reset or edit a source save."""
from contextlib import closing, contextmanager, ExitStack
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import sqlite3
import tempfile
import time
import uuid

ROOT=Path(__file__).resolve().parent

def move_directory(source,target):
    # A freshly closed SQLite directory may still be held briefly by an indexer.
    for attempt in range(30):
        try:source.rename(target);return
        except PermissionError:
            if attempt==29:raise
            time.sleep(0.1)

def digest(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def source_file(value):
    from offline_entry import local_path
    path=local_path(value)
    if not path.is_file() or path.suffix.lower()!='.sqlite3':
        raise ValueError('Select the characters.sqlite3 file to import. The old account directory is not required.')
    return path

def _source_stat(path):
    try:
        info=path.stat();return (info.st_size,info.st_mtime_ns)
    except FileNotFoundError:return None
    except OSError as exc:raise ValueError('Cannot read the old save in read-only mode. Original unchanged.') from exc

def _source_read(path):
    # A read-only SQLite connection may change/create the source SHM. Instead,
    # hold raw read handles that deny both write and delete, including existing
    # launcher.lock files. A stale sidecar/lock filename alone is not occupancy.
    if os.name!='nt':raise ValueError('This safe legacy save reader is supported only on Windows.')
    import ctypes
    from ctypes import wintypes
    import msvcrt
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    create=kernel.CreateFileW
    create.argtypes=[wintypes.LPCWSTR,wintypes.DWORD,wintypes.DWORD,ctypes.c_void_p,wintypes.DWORD,wintypes.DWORD,wintypes.HANDLE]
    create.restype=wintypes.HANDLE
    close=kernel.CloseHandle;close.argtypes=[wintypes.HANDLE];close.restype=wintypes.BOOL
    name=str(path)
    if not name.startswith('\\\\?\\'):
        name='\\\\?\\UNC\\'+name[2:] if name.startswith('\\\\') else '\\\\?\\'+name
    handle=create(name,0x80000000,1,None,3,0x08000000,None)
    if handle==ctypes.c_void_p(-1).value:
        error=ctypes.get_last_error()
        if error in (32,33):raise ValueError('Old progress is still in use. Close the old game and launcher normally and try again.')
        raise ValueError('Cannot read the old save in read-only mode. Original unchanged.') from ctypes.WinError(error)
    try:fd=msvcrt.open_osfhandle(handle,os.O_RDONLY|os.O_BINARY)
    except Exception:close(handle);raise
    try:return os.fdopen(fd,'rb')
    except Exception:os.close(fd);raise

@contextmanager
def source_snapshot(source):
    source=Path(source).resolve(strict=True)
    paths={'main':source,'wal':Path(str(source)+'-wal'),'shm':Path(str(source)+'-shm'),
           'save_lock':source.parent/'launcher.lock'}
    if source.parent.parent.name=='saves':paths['root_lock']=source.parent.parent.parent/'launcher.lock'
    state={name:_source_stat(path) for name,path in paths.items()}
    if state['main'] is None:raise ValueError('Old save file no longer exists. Select it again.')
    with ExitStack() as stack:
        handles={name:stack.enter_context(_source_read(paths[name])) for name,info in state.items() if info is not None}
        if state!={name:_source_stat(path) for name,path in paths.items()}:
            raise ValueError('Old save changed during reading. Read it again later.')
        def fingerprint():
            result={}
            for name,stream in handles.items():
                stream.seek(0);info=_source_stat(paths[name])
                if info is None:raise ValueError('Old save changed during reading. Read it again later.')
                result[name]=dict(bytes=info[0],mtime_ns=info[1],sha256=hashlib.file_digest(stream,'sha256').hexdigest())
            return result
        before=fingerprint()
        private=ROOT/'data';private.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='legacy-read-',dir=private) as directory:
            view=Path(directory)/'source.sqlite3'
            for name,suffix in (('main',''),('wal','-wal'),('shm','-shm')):
                if name not in handles:continue
                stream=handles[name];stream.seek(0)
                with Path(str(view)+suffix).open('xb') as output:shutil.copyfileobj(stream,output,1024*1024)
                if digest(Path(str(view)+suffix))!=before[name]['sha256']:
                    raise ValueError('Old save changed during reading. Read it again later.')
            metadata={name:dict(before[name]) if name in before else None for name in ('main','wal','shm')}
            try:yield view,metadata
            finally:
                if before!=fingerprint() or state!={name:_source_stat(path) for name,path in paths.items()}:
                    raise ValueError('Old save changed during reading. Read it again later.')

def backup(source,target,*,source_files=None):
    source,target=Path(source),Path(target)
    if source.resolve()==target.resolve():raise ValueError('Backup target cannot overwrite the original old save.')
    with source_snapshot(source) as (view,metadata):
        target.parent.mkdir(parents=True,exist_ok=True)
        # Only the owned raw copy is ever opened by SQLite. Normal WAL handling
        # includes committed frames; immutable=1 would silently omit them.
        with closing(sqlite3.connect(view.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(target)) as dst:
            src.backup(dst)
            if dst.execute('PRAGMA quick_check').fetchone()[0]!='ok':raise ValueError('Old save integrity check failed; original unchanged.')
        if source_files is not None:source_files.update(metadata)
    return metadata['main']['sha256']

def rows(path):
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
        return {name:db.execute('SELECT * FROM "'+name+'"').fetchall() for name, in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}

def selection_fingerprint(files):
    return hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def verify_world_copy(staging,save,uid,name):
    """Run mutating runtime preparation only on a disposable compatibility copy."""
    from storage import Store
    from world_snapshot import build_world_snapshot
    from world_compat_773919 import FreshWorldProfile773919,CLIENT_SHA256
    with tempfile.TemporaryDirectory(prefix='import-check-',dir=staging.parent) as directory:
        probe=Path(directory)
        probe_save=probe/save.relative_to(staging)
        probe_save.parent.mkdir(parents=True)
        with closing(sqlite3.connect(save.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(probe_save)) as dst:
            src.backup(dst)
        # Both records bind relative paths. Preserve their bytes and evidence;
        # the regular profile validator must still accept the independent copy.
        for filename in ('migration-receipt.json','world-profile-773919.json'):
            shutil.copyfile(staging/filename,probe/filename)
        store=Store(probe_save)
        profile=FreshWorldProfile773919(store,probe/'world-profile-773919.json',verified_game_sha256=CLIENT_SHA256)
        snapshot=build_world_snapshot(store,{'AccountUid':uid,'Name':name},610000001,entered=False)
        profile.project(snapshot,{'AccountUid':uid,'Name':name})

def read_progress(path):
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
        if db.execute('PRAGMA quick_check').fetchone()[0]!='ok' or db.execute('PRAGMA user_version').fetchone()[0]!=23:
            raise ValueError('Character save version or integrity check failed; original unchanged.')
        if db.execute('PRAGMA foreign_key_check').fetchone():
            raise ValueError('Character save relationship check failed; original unchanged.')
        game=db.execute('SELECT uid,name,created_at FROM accounts').fetchall()
        if len(game)!=1:raise ValueError('Character save must contain exactly one game account.')
        uid,name,created=game[0]
        if type(uid) is not int or not isinstance(name,str) or not name:
            raise ValueError('Invalid game account record in character save.')
        count=db.execute('SELECT COUNT(*) FROM characters WHERE account_uid=?',(uid,)).fetchone()[0]
        selected=db.execute('SELECT c.level FROM characters c JOIN account_character_selection s ON s.character_uid=c.uid AND s.account_uid=c.account_uid WHERE c.account_uid=?',(uid,)).fetchone()
        gold=db.execute('SELECT amount FROM account_currencies WHERE account_uid=? AND currency_type=1',(uid,)).fetchone()
    return dict(game_uid=uid,game_name=name,account_created_at=created,character_count=count,
                selected_level=selected[0] if selected else 0,gold=gold[0] if gold else 0)

def candidates(value):
    source=source_file(value)
    with source_snapshot(source) as (view,files):
        info=read_progress(view)
    return [dict(info,path=str(source),file_name=source.name,source_fingerprint=selection_fingerprint(files))]

def migrate(value,expected_game_name='',source_fingerprint=''):
    from offline_entry import preferences,verified_game,inspect_profile,save_launcher_settings
    from local_licensing import LocalLicenseClient
    from world_compat_773919 import CLIENT_SHA256
    source=source_file(value)
    if source.is_relative_to(ROOT/'data'):
        raise ValueError('Select a character file outside this package\'s save directory; the original will not be moved or overwritten.')
    prefs=preferences(require_save=False);verified_game(prefs['game'])
    if not expected_game_name or not re.fullmatch('[0-9a-f]{64}',source_fingerprint):
        raise ValueError('Select the character save and review the in-game name and progress before confirming import.')
    staging=ROOT/'data'/('import-pending-'+uuid.uuid4().hex)
    staging.mkdir(parents=True,exist_ok=False)
    snapshot=staging/'selected-progress.sqlite3'
    game_files={};game_hash=backup(source,snapshot,source_files=game_files)
    if selection_fingerprint(game_files)!=source_fingerprint:
        raise ValueError('Selected file changed after confirmation. Select and review again; current progress was not switched.')
    chosen=read_progress(snapshot)
    uid,name,created,count=(chosen[key] for key in ('game_uid','game_name','account_created_at','character_count'))
    if name!=expected_game_name:raise ValueError('In-game name of selected progress does not match; not imported.')
    before=rows(snapshot)
    client=LocalLicenseClient(ROOT/'backend',staging)
    try:
        # No launcher credentials exist in a standalone character file. Use
        # the existing local API to create a separate identity, then replace
        # only its newly generated game DB with the selected consistent copy.
        client.login('Imported_'+secrets.token_hex(5),secrets.token_urlsafe(32))
        aid,username=client.account.account_id,client.account.username
        save=client.accounts.save_path(client.account)
        with closing(sqlite3.connect(snapshot)) as src,closing(sqlite3.connect(save)) as dst:src.backup(dst)
        snapshot.unlink()
        client.validate_local()
    finally:client.close()
    receipt=dict(schema='tfd.single-file-import-receipt.v3',account_id=aid,game_uid=uid,
        source_game_sha256=game_hash,source_game_files=game_files,
        password_verified=False,password_recorded=False,selection_confirmed=True,
        source_launcher_account_imported=False,local_launcher_account_created=True,
        selection_method='explicit-character-file',selected_account_id=aid,original_rows_preserved=True,initial_character_count=count,
        confirmed_game_name=name,source_file=source.name,selected_level=chosen['selected_level'],gold=chosen['gold'])
    receipt_path=staging/'migration-receipt.json'
    receipt_path.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    record=dict(schema='tfd.imported-world-profile773919.v1',purpose='v71-single-file-import',
        path_format='relative-to-manifest-parent-v1',data_root='.',protocol_revision=773919,
        client_sha256=CLIENT_SHA256,prepared_by='V71.single-file-selection/sqlite-backup',
        account_id=aid,username=username,game_username=name,game_uid=uid,account_created_at=created,
        store_path='saves/'+aid+'/characters.sqlite3',initial_character_count=count,
        initial_schema_user_version=23,original_account_imported=True,password_or_ticket_recorded=False,
        migration_receipt_sha256=digest(receipt_path))
    manifest=staging/'world-profile-773919.json'
    manifest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    client=LocalLicenseClient(ROOT/'backend',staging)
    try:
        client.restore();client.validate_local()
        if client.account.account_id!=aid:raise ValueError('Local account of imported copy differs; switching stopped.')
        verify_world_copy(staging,save,uid,name)
        if before!=rows(save):raise ValueError('Compatibility check changed original character progress; switching stopped.')
        profile_info=inspect_profile(staging)
        save_launcher_settings(profile_info,prefs['game'])
    finally:client.close()
    # Only the validated independent copy is promoted. Existing progress is
    # archived and machine client caches remain outside this directory.
    target=ROOT/'data/launcher';archived=None
    if target.exists():
        if any(target.iterdir()):
            backups=ROOT/'data/launcher-backups';backups.mkdir(exist_ok=True)
            archived=backups/('before-import-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6])
            move_directory(target,archived)
        else:target.rmdir()
    try:move_directory(staging,target)
    except Exception:
        if archived is not None and not target.exists():move_directory(archived,target)
        raise
    result=inspect_profile(target)
    if result['account_id']!=aid or result['characters']!=count:raise ValueError('Imported directory read-back mismatch.')
    return dict(result,imported=True,previous_save_backup=str(archived) if archived else '',game_started=False,
                world_payload_compatible=True,original_rows_preserved=True)
