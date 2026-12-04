# Changelog

English edition of the upstream release history. The `preview` suffix denotes a test build. Promotion to stable follows the specified acceptance tests, with version, build, file version and channel advanced together. Released artifacts are not overwritten with different source. The historical upstream record is preserved in [CHANGELOG.upstream.zh.md](CHANGELOG.upstream.zh.md); this English edition summarizes its engineering and acceptance details. Historical test results below are upstream results, not results for the English localization.

## 0.5.1 - 2026-12-03

Stable; Build `20261203.8`, file version `0.5.1.8`. Target `1.4.10.773919`, Steam Build `26892955`.

- Correct field-map X waypoints using the client-confirmed map, difficulty and sector, resolving erroneous current-map reads in normal and hard Kingston.
- Customization opens shop products associated with unowned cosmetics; reduce repeated checks during dye switching and preview, preserving native purchase confirmation.
- Restore vehicle modification slots from each preset on relogin; handle bulk weapon sales and clean up the solo reward model after the first successful reward claim in Fallen Ark Area C.
- Accept signed upgrades directly from 0.5.0 and the 0.5.1 previews; save format remains 23.

Uses preview.7 logic confirmed by the user. Cosmetic product navigation and vehicle slots received recovery feedback. Module dismantling, multiple battle-pass levels and discounted purchases, dye frame time and other mission models retain their individual verification scopes.

## 0.5.1-preview.7 - 2026-12-03

Test; Build `20261203.7`, file version `0.5.1.7`. Target `1.4.10.773919`, Steam Build `26892955`.

- Preview.6 logs confirmed X remained absent in normal and hard Kingston sector 301. The client applied the correct sector; an additional map read in the waypoint path discarded its return value.
- Prompts, X handling and diagnostics now share the map reader that preserves its output buffer. The old implementation misread all 1,000 isolated native reproductions; the corrected implementation read all correctly. In-game prompts, placement and cancellation still required testing.

## 0.5.1-preview.6 - 2026-12-03

Test; Build `20261203.6`, file version `0.5.1.6`; same target client and Steam build.

- Logs showed four hover records in hard Kingston sector 301 and hard Agna-area sector 1101 still blocked by current sector 0.
- Read accepted sectors from the two client account-entry application paths, checking map and account against map player ownership. Clear old sectors on successful native departure.
- Add program identity, entry sector and client application stage to isolated-profile waypoint diagnostics. In-game mission-icon X prompts, placement and cancellation remained unverified.

## 0.5.1-preview.5 - 2026-12-03

Test; Build `20261203.5`, file version `0.5.1.5`; same target client and Steam build.

- Diagnostics showed map, difficulty and target eligibility passed for hard Kingston, but sector 301 was rejected because the character sector was read as 0.
- World-entry replies include the accepted normal field sector. Supplement waypoint comparison only when the character sector is unset, the actual map matches the entry reply, and the target is in the same sector; preserve native checks once the client has a valid sector.
- Unlocked field-sector changes return the expected success status; native logic updates the sector after entry.
- Record waypoint diagnostics in an independent test profile. In-game X prompt, placement, distance and cancellation remained to be retested.

## 0.5.1-preview.4 - 2026-12-03

Waypoint diagnostics; Build `20261203.4`, file version `0.5.1.4`; same target client and Steam build.

- User confirmed recovery of unowned cosmetic product navigation and vehicle modification slots after relogin. The Kingston communications adapter in hard Kingston still showed only T.
- Record the first failing condition for native X prompts and actions in the selected isolated test profile's `waypoint-diagnostic.jsonl`, including map, difficulty, target category and prompt-widget decisions.
- Diagnostic collection and profile isolation were tested; the in-game X issue still required investigation.

## 0.5.1-preview.3 - 2026-12-03

Test; Build `20261203.3`, file version `0.5.1.3`; same target client and Steam build.

- Correct current-session difficulty comparison when an active field mission reads difficulty through the selected-marker branch. Preserve native selection and eligibility when the actual selected difficulty is read.
- Match the map confirmed during entry when a field region number is stored in the map-comparison field; regressions cover Kingston Grand Square and the other affected field area.
- Add the missing Related Products lookup for unowned cosmetics. Single products use direct confirmation; multiple products use the native selection list.
- Restore each vehicle preset's modification slots on relogin, including occupied slots, empty slots and empty presets.
- Normal/hard Kingston and hard-field waypoint behavior, cosmetic navigation and vehicle effects still required in-game retesting.

## 0.5.1-preview.2 - 2026-12-03

Test; Build `20261203.2`, file version `0.5.1.2`; same target client and Steam build.

- Use the same session difficulty for the waypoint hint and X action when the player has not explicitly selected difficulty. Offline checks cover 17 valid map/difficulty combinations across nine field maps plus Albion; preserve native eligibility, selection and marker behavior.
- Restore the actual left-click customization entry and both subsequent product lookups, retaining native confirmation, selection, price, sales-window and account checks.
- Reduce duplicate listener installation and irrelevant product callbacks in verified cosmetic preview paths. Stutter beginning at the fourth dye preview and any connection to earlier fullscreen anomalies remained unverified.
- Retain prior functionality and save format; live waypoint behavior, left-click purchase and preview performance still required testing.

## 0.5.1-preview.1 - 2026-12-03

Test; Build `20261203.1`, file version `0.5.1.1`; same target client and Steam build.

- Restore native shop sales-period checks; continue skipping known irrelevant cosmetic products. Offline transaction and readback tests passed; in-game purchase-confirmation freezes remained to be retested.
- Correct left-click lookup validation for on-sale skins, preserving native confirmation, price and ownership checks.
- Handle bulk weapon sales; synthetic saves verified credits, unsellable-item protection, whole-batch rollback and readback.
- Following the first successful solo reward claim in Fallen Ark Area C, the model follows its original timed fade-out path after the native result. In-game removal remained unverified.
- Module dismantling and battle-pass multi-level/discounted purchases received offline comparisons but actual failure stages were not located. Remaining models in Areas A/B and excavation needed specific identification. No game was launched for this build.

## 0.5.0 - 2026-12-02

Stable; Build `20261202.21`, file version `0.5.0.0`; integrates previews 0.4.1.1 through 0.4.1.8. Same target client and Steam build.

### Cosmetics and shop
- Reduce dye and unowned-outfit preview product queries by skipping confirmed irrelevant products early; restore left-click purchase of on-sale outfits while retaining X dye purchase and native confirmation, price and ownership checks.

### Missions, maps and rewards
- Correct return to Albion following normal Bio-Lab Infiltration in White-night Gulch's Hatchery; use the default arrival point if absent and no city preference is configured.
- Save and reload solo social tags and recruitment preferences; season weekly challenges retain existing settlement conditions.
- Restore three-tier encrypted-vault rewards in field maps such as Echo Swamp and Agna Desert, based on actual decoding type, difficulty and analyzer use; native pickup deposits the rewards.
- Restore U target selection/removal in Access Info and readback in Target Items.
- Restore timing and checkpoint refresh after the motorcycle race starts at the field observation point.
- Restore X waypoints for the current map and difficulty using native marks, distance and cancellation.

### Saves and updates
- Check selected old saves using an independent consistent SQLite copy, preserving the source and committed progress.
- Signed upgrades support 0.4.0 and all eight 0.4.1 previews; preserve personal configuration, saves and cache.

Testers accepted the latest cosmetic browsing optimization, without comparable live frame-time measurements. Other fixes had log regression, cold-read, native call and purchase-flow evidence; live acceptance is described in the relevant previews.

## 0.4.1-preview.8 - 2026-12-02

Test; Build `20261202.20`, file version `0.4.1.8`. Skip irrelevant products earlier during dye and unowned-outfit preview. Preserve native sales-window, price and ownership checks for matching products. Actual frame times and purchase confirmation remained unverified.

## 0.4.1-preview.7 - 2026-12-02

Test; Build `20261202.19`, file version `0.4.1.7`. Restore native product lookup for outfit left-clicks and actual dye previews, preserving confirmation, ownership, sales time and price. Exclude unrelated products earlier. Live purchase and both preview frame times remained to be retested.

## 0.4.1-preview.6 - 2026-12-02

Test; Build `20261202.18`, file version `0.4.1.6`. Recheck the character's actual field map and session difficulty in X waypoint prompts and placement. Retain native target eligibility, markers, distance and cancellation. Live prompts, markers and distance remained unverified.

## 0.4.1-preview.5 - 2026-12-02

Test; Build `20261202.17`, file version `0.4.1.5`.

- Look up encrypted-vault rewards using the actual decoded type; regress against both Agna Desert openings incorrectly rejected by preview.4's map-group association.
- Save the native selected target slot for U selection/removal in Access Info; use the same record on readback.
- Reduce synchronous shared shop queries for dye and unowned-outfit preview, retaining X purchase. Frame times and prompts remained unverified.
- On motorcycle race start, solo mode sends native timing-state and checkpoint refresh notifications. Completion still depends on the actual race result.

## 0.4.1-preview.4 - 2026-12-02

Test; Build `20261202.16`, file version `0.4.1.4`; retains earlier preview, return-to-city, social-tag and legacy-import fixes.

- Connect encrypted-vault rewards in Echo Swamp and other field maps. Resolve three colors by difficulty and native decoding result, including special-character variants.
- Consume one analyzer owned by the relevant account. Match drops to the same valid decode and deduction; items enter inventory via native pickup.
- Logs and player confirmation indicated Void Vessel chest drops and inventory worked.
- Offline coverage included normal and hard Echo Swamp vault tiers and variants; live vault opening, pickup notices and inventory after re-entry still required testing.

## 0.4.1-preview.3 - 2026-12-02

Test; Build `20261202.15`, file version `0.4.1.3`. Perform legacy world-compatibility checks on a disposable consistent SQLite copy. Preserve source data, account ownership and integrity checks. The actual problem save was imported, cold-read and archived; game entry and reconnect still required testing.

## 0.4.1-preview.2 - 2026-12-02

Test; Build `20261202.14`, retains prior dye-preview improvements.

- For automatic return from the White-night Gulch normal Bio-Lab, use Albion starting point 1 when the native destination has no start point and no city preference is set, based on the manually recovered route. Live landing and follow-up conversation were unverified.
- Save and reload solo social tags and recruitment preferences; native results follow commitment, and weekly challenges use existing settlement. Live display and challenge trigger were unverified.
- Void Vessel chest diagnosis awaited logs from the relevant session.

## 0.4.1-preview.1 - 2026-12-02

Test; Build `20261202.13`, file version `0.4.1.0`. Limit shop visibility listeners to cosmetic interaction or shop-category queries; other scans follow original client logic. Exclude irrelevant products before local-account lookup. Preserve verified product, account, sale-window and purchase checks. Actual dye-switching frame times remained unverified.

## 0.4.0 - 2026-12-02

Stable; Build `20261202.12`, file version `0.4.0.0`, channel `stable`; combines 0.3.4 candidates and later map/dye fixes, preserving 0.3.3. Target `1.4.10.773919`, Steam Build `26892955`.

- Fix the player's missing directional arrow on Agna Desert M maps by preventing NPC matching from taking over the player's map entity; user confirmed recovery.
- Restore X purchase for unowned dyes during character previews. Actual request, debit and inventory receipt for two dyes were checked.
- Correct chained season-pass challenges with increasing thresholds, preserving progress and genuine prerequisites, periods and rewards.
- Restore mission-success callbacks, inventory notifications and fortress cleanup compatibility; correct dye-notification layout while preserving transaction, ownership, native interaction and reward idempotence.
- Allow mixed bundles at the 60-character-slot limit by omitting excess bonus slots; preserve genuine slot, new-character and funds checks.
- Integrate display-name caching, wheel confirmation, default weapon dye, Luna waveform, Monet no-target hints, outpost markers, periodic rewards, rotating shop and local module recommendation compatibility.
- Enter chat receives an explicit Offline10 response without disconnecting or impersonating multiplayer chat.
- Import a standalone `characters.sqlite3` into a new independent local launcher identity, without old account folder/password. Preserve identity, progress and source files; retain v1/v2 receipts.
- Reduce repeated dye-save processing, correct depleted/re-purchased dye inventory, and preserve per-skin permanent binding, default/clear and wheel semantics.
- Retain purification, world-difficulty isolation, cold-login progress, Void Vessel, nickname, shop, Wall Crasher, signed update and rollback fixes. Updates preserve personal configuration, accounts, saves and cache.

Known issue: switching dyes still stuttered in both manual tests. Reduced script callbacks did not prove smoother rendering. Outfit F purchase and all cosmetic families lacked comprehensive live tests; multiplayer remained disabled.

Acceptance covered user-tested Desert M map and X purchase, plus SQL, script-control-flow, signed install and desktop import evidence for other features. It did not establish full gameplay, reward, relogin or map coverage. No GM tools or temporary protocol captures in the release. Program rollback does not roll back progress; older programs may not understand v3 single-file receipts, which 0.4.0 can read.

## 0.3.4-preview.8 - 2026-12-02

Test; Build `20261202.11`. Retains single-file imports.

- Reuse verified cosmetic inventory rows when saving dye. Across three offline trials with 3,211 cosmetics, median save-request time fell from 56.0 ms to 20.6 ms (backend only).
- Remove zero-count ordinary consumable dyes from owned inventory; retain paid colors permanently bound to skins. X purchase confirmation during preview remained unverified.
- No live frame-time evidence; Desert M player arrow remained broken, and an outfit F-purchase report lacked a specific outfit name.

## 0.3.4-preview.7 - 2026-12-02

Dye query performance test; Build `20261202.10`, retains preview.6 imports and existing functionality.

- Reuse identified shop lookup locations. Exclude unrelated queries, invalid and out-of-period products before costly stack checks. Preserve visible results; identity/product/sales period remain validated for changed results.
- Add separate counts for two dye-card lookup paths to 15-second local shop statistics, without recording physical keystrokes.
- Logs peaked near 64,600 product queries per second. Offline tests measured fewer repeated checks, not in-game frame times. X purchase of a whole dye preview set and Agna Desert G-map player arrow remained unresolved.

## 0.3.4-preview.6 - 2026-12-02

Standalone single-file import test; Build `20261202.9`, file version `0.3.4.6`, channel `test`; based on complete preview.5.

- Choose one `characters.sqlite3`; show game name, character count, level and gold before confirming. Create a new local launcher identity and ownership record automatically; old account folder/database/password not required.
- Preserve game UID, nickname, creation time and progress. Copy committed SQLite content consistently, including WAL when present, without altering the source or WAL/SHM. Archive current progress first; retain client cache.
- V3 receipts accurately describe a new local account, not old-account/password recovery. Preserve v1/v2 support and identity, directory, schema and receipt checks.
- Stop without changing current progress if the selected file changes, is in use, corrupt or incompatible. Older software cannot read v3 imports; program rollback does not roll back saves.

Tests covered synthetic imports, row comparison, cold reads, local sessions, WAL and actual launcher flow. Gameplay entry and play remained separate; Desert direction markers were still unresolved.

## 0.3.4-preview.5 - 2026-12-02

Combines preview.4 with five evidence-based feedback patches; Build `20261202.8`, file version `0.3.4.5`, channel `test`. Source and active program remain separate.

- Handle native chat requests 2100/2101 with Offline=10, maintaining authenticated connection without claiming a sent message or writing chat/account data.
- Unowned cosmetic and dye purchases use existing shop products within three verified UI calls, same thread/account and precise call scope, preserving product ownership, sales windows and purchase rules.
- Retain preview.4's nine compatibility chains and fortress/mission/inventory/bundle capabilities; retain 277 central checks in order, add eight precise entries, keep 30 modules enabled and ten disabled.
- Desert map direction and task markers remained unresolved. No desert behavior fix was included; offline checks isolated PlayerState readiness, map-entity registration and target-marker scope for later live evidence.

Live interface, natural play, native spending and save/re-entry remained unverified. Engineering evidence did not establish that all five reports were fixed.

## 0.3.4-preview.4 - 2026-12-02

Standalone remaining-compatibility candidate; Build `20261202.7`, file version `0.3.4.4`, channel `test`; does not overwrite preview.3.

- Migrate display-name synchronization, wheel, default weapon dye, Luna waveform, Monet no-target prompt, outpost markers, periodic rewards, rotating shop and local module recommendation preview after individual function/field/behavior checks.
- Retain season-pass, mission callback, inventory notice, fortress cleanup and 60-slot bundle fixes without changing eligibility, times, rewards or real purchase rules.
- Keep four multiplayer bridges, five diagnostic modules and withdrawn calendar modifications disabled; do not re-enable old task diagnostics in the recommendation code.

Static comparisons, JS control flow, synthetic SQL and signed install were recorded separately; no game operation, UI, natural play or relogin acceptance.

## 0.3.4-preview.3 - 2026-12-02

Mission callback, inventory notice and fortress candidate; Build `20261202.6`, file version `0.3.4.3`, channel `test`; stable remains 0.3.3.

- Port mission success, inventory notices and two fortress bridges to fixed client 773919, checking functions, fields and service tables and retaining native prefixes and source guards.
- Notify after actual database commitment; duplicate receipts do not duplicate rewards or callbacks. Preserve inventory delivery/ownership checks and different character-dye and skin-binding response layouts.
- Preserve fortress scheduling, final interaction and real settlement rather than manufacturing completion or rewards.
- At 60 slots, skip unusable bonus slots in mixed bundles while granting other goods through the real transaction; single slot purchases, new characters beyond capacity and insufficient funds still fail without debit.
- Retain earlier season-pass, purification, legacy-import, nickname, shop and Wall Crasher fixes; LAN code unchanged, unported bridges disabled.

Offline static/JS, SQL and signed installation evidence did not replace live acceptance. Final callbacks, inventory/cosmetic refresh, fortress cleanup and save re-entry remained to be tested.

## 0.3.4-preview.2 - 2026-12-02

Season-pass test; Build `20261202.5`, file version `0.3.4.2`, channel `test`; stable remains 0.3.3.

- Permit parallel reporting for same-target season challenges with nondecreasing thresholds and at least one increase per tier. Preserve real prerequisite chains, event periods, resets, eligibility and rewards.
- Rebuild incorrect prior bindings at login while retaining same-cycle progress; preserve reply order and reward idempotence.
- Retain 0.3.3 purification, difficulty, cold-login, import, nickname and signed update behavior. LAN code retained; multiplayer not enabled.

Offline evidence covered actual content templates, synthetic SQLite accounts, parallel increments, completion, duplicate reports and cold read. Signed installation and personal data protection were separate checks. Live season-pass UI, reward claims and relogin remained unverified; rollback does not roll back progress.

## 0.3.3 - 2026-12-02

Stable; Build `20261202.3`, file version `0.3.3.3`, channel `stable`. Promoted after user reported group confirmation of preview.2 purification fix; merges independent legacy import. Gameplay and 17 modules/141 native signatures retain confirmed candidate bytes.

- Correct two instruction-probe callbacks involved in purification loading crashes while preserving instance difficulty and native progress queries.
- Retain separate automatic purification difficulty and manual G-map world difficulty, plus cold-login floor synchronization for normal/hard.
- Import selected old game name, level and progress as a separate copy tied to its original account without re-entering credentials. Preserve account ID, password record, characters, progress and client cache; archive existing progress first.
- V2 selection receipt accurately records no old-password verification. Preserve v1 and fresh saves, UID, creation record, DB version, directory and receipt checks; retain WAL consistency and refusal of in-use files.
- Retain shop, Wall Crasher, Void Vessel, nickname and signed GitHub update/rollback; GM tools excluded. Stable package supports signed predecessor releases and import patch.

Promotion based on reported user testing; engineering, signed upgrade, actual launcher import, cold read, preflight and data-protection checks were separate, not new gameplay tests. Older 0.3.2 and pre-import purification builds cannot read v2 receipts; reinstall 0.3.3 to read them. Program rollback leaves personal progress unchanged.

## 0.3.3-preview.2 - 2026-12-02

Local repair candidate; Build `20261202.2`, file version `0.3.3.2`, channel `test`; initially unpublished, stable 0.3.2.

- Correct instruction-probe callback forms for purification difficulty isolation and G-map initialization; do not treat a mid-function instruction as a function entry/return. Preserve instance difficulty, manual world difficulty and native progress queries.
- Add hook contract checks distinguishing instruction probes and call listeners; retain preview.1 negative reproduction. Original simulations did not establish crash-free native execution.
- Preserve four reported crash logs and withdrawn preview.1 assets/source; new source uses a new version.
- No local game launch; purification loading, world difficulty after completion and cold relogin remained pending at build time. Later reported group confirmation supported stable 0.3.3 promotion without rewriting the original test record.

## 0.3.3-preview.1 - 2026-12-02

Test; Build `20261202.1`, file version `0.3.3.1`, channel `test`, stable 0.3.2. Withdrawn following purification loading crashes; draft and original assets preserved. Four logs reported `0xC0000005` after map-change notification; not a usable candidate.

- Distinguish automatic instance difficulty from manual G-map choice after Void Erosion Purge, preserving normal/hard selection and instance difficulty.
- Query and synchronize first cold-login normal/hard purification progress without requiring a prior click. Avoid repeated requests when cache is valid; bound retries and isolate account/connection changes.
- Add actual script-flow regressions reproducing 0.3.2 automatic-selection and cold-login defects; preserve progression time, eligibility, rewards and stored floors.

No real game launch; display, return and relogin still required live testing.

## 0.3.2 - 2026-12-01

Stable; Build `20261201.9`, file version `0.3.2.9`, channel `stable`. Promoted from confirmed local preview.1; backend and native entries unchanged from that candidate.

- Restore missing container selection/opening after Void Vessel completion with actual settlement, remaining-time tiers, key deduction and reward idempotence.
- Sync Void Erosion Purge floor progress, preserving actual clears, remaining time and per-difficulty saves.
- Prevent instance difficulty from changing public-map world difficulty; preserve player normal/hard choice.
- Retain shop, Wall Crasher, nickname and signed updates/rollback; GM tools independent; synchronize release identity and program package.

Promotion based on user confirmation; version, signed update and data retention checks were separate, not new gameplay tests or comprehensive reward/relogin acceptance. Preserve the historical unverified candidate records.

## 0.3.2-preview.1 - 2026-12-01

Test; Build `20261201.8`, file version `0.3.2.8`, channel `test`; unpublished, stable 0.3.1.

- Restore native Void Vessel completion, container candidate notifications and opening replies; use actual mission settlement, time tier, keys and idempotence rather than awarding from settlement screens alone.
- Deliver native Void Erosion floor-query replies, syncing unlocked floors while preserving three-minute progression criteria, genuine clears and per-difficulty saves.
- Separate current instance difficulty from public-world difficulty; restore previous selection on return, preserving manual switches.
- Validate relevant entry points and service slots for the target client; retain 109 earlier code signatures and activity-query contract, add only needed modules (17 modules, 129 signatures total). Retain nickname and update fixes.

Failure evidence: Void Vessel settlement 10802 without container selection, and floor one recorded with 1327 returning Step2 while UI remained locked. Live container selection/opening, second-floor entry, return difficulty and relogin remained pending.

## 0.3.1 - 2026-12-01

Stable; Build `20261201.7`, file version `0.3.1.7`, channel `stable`. Promoted following group confirmation of preview.1; target `1.4.10.773919`.

- Merge signed nickname-loading compatibility patch: current game nickname may change, but account UID, creation record, DB version, account ID, directory ownership and original import credentials remain checked. Preserve changed nickname, progress and historical import record.
- Integrate only backend fix and regressions; GM tools remain separate. Register previously signed nickname fix as an eligible predecessor.
- Preserve daily count/rotation queries, native replies, cache initialization and stable-channel rollback fix. Retain 15 modules, 109 code signatures and activity-service vtable contract.

Reported group confirmation supported promotion, not full gameplay/reward/mission acceptance. New nickname compatibility was verified with synthetic imports, cold reads, identity protections and signed updates, not gameplay. Older software may reject changed nicknames; reinstall 0.3.1 to restore reading without rolling back progress or nickname.

## 0.3.1-preview.1 - 2026-12-01

Test; Build `20261201.6`, file version `0.3.1.6`, channel `test`; stable 0.3.0, same client target.

- Restore Standalone native daily instance counts, invasion rotations, replies and cache initialization for missing/expired rotations. Only authenticated current accounts; avoid duplicate callbacks; preserve mission eligibility, availability, schedule, time and rewards.
- Retain 99 code signatures, add ten activity-query signatures and 16 service vtable checks; only 15 registered modules enabled.
- Fix signed-preview installation followed by stable-channel rollback incorrectly rejected as unknown modification. Require complete signed predecessor authorization per file; reject unknown/mixed/missing/extra files. Retain transaction format and interrupted-update recovery by older stable software.
- Preserve accounts, progress, configuration and cache across upgrade/rollback/channel changes.

Offline tests covered authenticated 1322/1323 requests, rejection of malformed requests, JS reply handling with native substitutes, entry/vtable checks and update/rollback. Daily gray entries, actual 400% instance entry, weekly gameplay and the full Frost Maiden flow still required live testing. Rotations open only scheduled entries; prerequisites and power requirements remain.

## 0.3.0 - 2026-12-01

Stable; Build `20261201.5`, file version `0.3.0.5`, channel `stable`; target `1.4.10.773919`.

- Fix missing Wall Crasher on natural entry into its battle map; preserve public scheduling and notification behavior. Select native battle mode only for the exact account, map, instance and Standalone case lacking a game option. User confirmed the boss appeared and functionality recovered.
- Restore ordinary shop categories; sample purchase processing and inventory commitment confirmed. Retain real product ownership, UTC sale windows, eligibility, price, ownership state and transaction checks. Do not convert external top-up products into ordinary goods.
- Preserve WinForms launcher and direct GitHub Releases signed checks/download/install. Same-directory update verified preservation of saves, configuration and cache.

Acceptance limited to boss appearance/functionality, ordinary shop categories and committed purchase; not comprehensive boss rewards, settlement, exact debit differences, relogin or gameplay. Mode and spawner diagnostics distinct from user tests. Preview.3 reached public announcements, callbacks and natural travel but lacked a boss; preview.4's restricted mode selection and diagnostics restored it. Failure and validation evidence were retained outside Git.

## 0.3.0-preview.2 - 2026-12-01

- Declare shared .NET Framework 4.8 target for launcher and updater, correcting anonymous GitHub checks that failed under older default TLS behavior without changing system proxy, certificates or TLS settings.
- Retain reviewed Python backend, desktop UI, standalone updater and consistent legacy-save import.

## 0.3.0-preview.1 - 2026-12-01

- First organized Python/WinForms mainline with GitHub Releases update entry.
- Public source uses independent clean history; personal runtime data, old private history, games and large runtime assets excluded from source members.

See [NOTICE.md](NOTICE.md) for free distribution, attribution and unauthorized-commercial-use restrictions.
