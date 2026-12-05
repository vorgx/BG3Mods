# Handoff: BG3Mods

Session-to-session and Claude ↔ Codex continuity for the mod-check tool and the team. Roles: [SESSION-ROLES.md](SESSION-ROLES.md) · Layout: [PROJECT-LAYOUT.md](PROJECT-LAYOUT.md) · Dashboard: [team-status.html](team-status.html) · Live changes: [LIVE-LOG.md](LIVE-LOG.md).

The Warrior mod's older handover docs (`../HANDOVER_SOURCE_OF_TRUTH_REVIEW_OCT26.md`, `../STARTER_PROMPT_FOR_NEW_SESSION.md`) cover that mod only. Read them only when the Warrior mod resumes.

## Baton

| Holder | Since | Notes |
|---|---|---|
| **Claude** (Lead `local_dbd0f178-3091-47a9-b414-beef0c7dba1c`) | 2026-10-31 | Team set up. Nothing in flight on the live game. |

Claim the baton by updating this table and `activeTool` in `team-status.html`. Release it by writing an entry below and setting the holder to "nobody".

## Entries (newest first)

### 2026-12-05 · Claude · Lead (31 updates installed)
- **Mod check** (Teno: "can you start the tool and check if there are updates for our mods"): it crashed on two mods removed from Nexus (Oath of the Watchers 18306, Skynet 19315). The Toolsmith fixed it: such mods now show as "No longer hosted"; 54 tests. Committed as `5a250e8`, not pushed.
- **Installed by the Gatekeeper** (Teno: "Yes, all 31"; scope "no1"; loot patch "Rebuild it"; load order "Stop and ask me"):
  - all 31 updates, none refused; backup `20261205_153257_update`;
  - loot patch rebuilt: 30 tables (29 AMP Plus pools + SCL_DarkShamblingMound), the same as 30 Oct; backup `20261205_153428_lootpatch`;
  - the load-order preview had nothing to change; the test launch kept 404 entries; the SE log has no errors or warnings.
- Lead checked these: 404 entries, 31 paks in the backup, the new AMP Plus and loot patch file times, a clean SE log, the LIVE-LOG line, and that BG3 is closed.
- **Waiting on Teno:** play a test save for Many More Monsters 5.0, Owlbear Cub Evolved 3.0 and Us Evolved 2.0.1. If you use BG3 Mod Manager, re-import the order before its next Export. Commit and push are up to Teno.
- **Still open from the check:** Flame Tongue's possible update (mod.io 2.0.0.1, not confirmed); VoidHerald's missing requirement (the WUJI Way); 14 suggested patches.
- **Toolsmith backlog (not briefed):** `bg3lib` can't read `VFX_Library_SHV.pak` (the loot builder skips it; not a loot source); make `-UseCache` fully offline; the PS 5.1 stderr notice.

### 2026-10-31 · Claude · Lead (Toolsmith brief done)
- **Done:** Toolsmith finished `docs/briefs/2026-10-31-toolsmith-sandbox-tests.md`. That covers:
  - `Test-ModCheck.ps1` and `tests/`: 44 sandbox tests. Lead re-ran them: all OK, and live files unchanged.
  - Five report fixes in `build.py` and `addons.py`.
  - The README now has a Tests section, and its `-UseCache` line is corrected.
- **Committed and pushed** on 31 Oct (Teno: "Commit and push"):
  - `68ad2c6`: the tool tests and fixes;
  - `8b69129`: the team docs, with a `.gitignore` exception for `docs/team-status.html`.
- **Preview server** "toolsmith-preview" added to `.claude/launch.json` (Teno: "yes add this"). The browser check passed.
- **A networked mod check ran at 01:24** on 31 Oct (`Reports/BG3_Mod_Check_2026-10-31.html`). Who ran it isn't recorded. It shows 3 updates: AutomaticMagicalSecretsExtender, B52's Finesse Weaponry, Skynet.
- **Waiting on Teno:** whether to install those 3 updates (that's the Gatekeeper's first job).
- **Toolsmith backlog (not briefed):**
  - make `-UseCache` fully offline;
  - in PowerShell 5.1, the tests' "[INFO] Path overrides" stderr line shows as a red NativeCommandError, though the run passes.

### 2026-10-31 · Claude · Lead
- **Done:**
  - Team set up with the `session-roles` skill: Lead, Toolsmith, Gatekeeper, and Forge (reserved).
  - Docs written: `docs/SESSION-ROLES.md`, `PROJECT-LAYOUT.md`, `LIVE-LOG.md` (with the 29–30 Oct live changes back-filled), this handoff doc and `team-status.html`.
  - Root `CLAUDE.md` and `AGENTS.md` added.
  - LSLib Divine, Script Extender and BG3ModHelper added to the toolchain inventory.
- **State of the live game:**
  - All mods are current, except the 4 that are no longer hosted.
  - The load order (404 entries) is verified in-game, and the Script Extender runtime log is clean up to the main menu.
- **In flight:** the Toolsmith's first brief (`docs/briefs/2026-10-31-toolsmith-sandbox-tests.md`).
- **Next (Toolsmith backlog):** the audit fixes listed in that brief.
- **Waiting on Teno:**
  - Commit the new docs when wanted (nothing is committed yet).
  - Check the next gameplay session's Script Extender log.

## Reports

Role reports land here when Lead is in the other tool or a role runs in Codex. Format: see SESSION-ROLES.md → Reporting to Lead.

_(none yet)_
