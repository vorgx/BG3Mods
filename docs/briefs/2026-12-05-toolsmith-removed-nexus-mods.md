# Brief: Toolsmith · handle mods removed from Nexus (5 Dec 2026)

**Role:** Toolsmith ([SESSION-ROLES.md](../SESSION-ROLES.md)). **Lead:** `local_dbd0f178-3091-47a9-b414-beef0c7dba1c`. **Loop:** Tested + review. **Teno asked:** "can you start the tool and check if there are updates for our mods". The check crashes, so this fix is needed to answer them.

## The bug

`Run-ModCheck.ps1` fails at "Comparing versions":

```
analyze.py line 107, in nexus_eval
    mod, files = d["mod"], d["files"]["files"]
KeyError: 'files'
```

Two entries in `work/nexus_cache.json` (fetched 5 Dec 15:06) have `mod_status 200`, `files_status 403` and no `files` key. In both, `mod.status` is `"removed"` and `mod.available` is `false`:

| Nexus id | Installed pak | Author | Removed / last updated |
|---|---|---|---|
| 18306 | `Oath_Watchers_e0e1ffe2-….pak`, "Oath of the Watchers Lv20 Expansion" 2.0.2.1 (also has `modio_id` 5225429) | BigGreenMako_Ahdarugo | 2026-07-28 |
| 19315 | `Skynet.pak` (7.5, installed 31 Oct) | A Human | 2026-11-14 |

## What done looks like

- A Nexus mod that is removed, unavailable or missing its file list never crashes any step. That covers `analyze.py` (both passes), `verify.py`, `addons.py`, `build.py`, `update.py` and `newmod.py`; check each one's use of `["files"]`.
- Such a mod gets an automatic **"No longer hosted, keep your copy"** status with a note, for example "Removed from Nexus (status: removed, last updated 2026-11-14)". It counts with the hand-entered `gone` mods, not under "Need attention". `config/extra_matches.json` is not needed for it.
- If the mod also has a mod.io id, as Oath of the Watchers does, check mod.io before calling it gone. If mod.io still hosts it, use mod.io's version as normal.
- `update.py` never plans a download for a removed mod.
- A test for it in `tests/`, with a cached Nexus entry shaped like the ones above. The suite stays green, and the live files are unchanged.
- One fresh, read-only critic review of the diff.
- README: one line on how removed mods are shown.

**Then run the real check once** with `.\Run-ModCheck.ps1` (read-only; Teno's request covers it) and report what it shows: updates available, mods no longer hosted, check-manually items, and the load-order verdict. Give the report file name.

## Limits

- Only `Scripts/ModUpdateCheck/**`.
- No live writes: no `-Apply`, YES, `--install`, `-Install`, restores of a backup, or `Test-GameLoad.ps1`.
- No downloads.
- No commits; Teno decides. Never `git add -A`.
