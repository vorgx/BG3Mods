# Brief: Gatekeeper · install 31 mod updates (5 Dec 2026)

**Role:** Gatekeeper ([SESSION-ROLES.md](../SESSION-ROLES.md)). **Lead:** `local_dbd0f178-3091-47a9-b414-beef0c7dba1c`. **Loop:** Apply.

**Teno's approval, word for word:** "Yes, all 31" (5 Dec 2026), answered to Lead's question "Commit the tool fix and install all 31 updates (257 MB)?". Lead had shown them the full list first. That answer is also the download approval for exactly the 31 files in [2026-12-05-update-plan.txt](2026-12-05-update-plan.txt) (file names, sources and sizes are in it).

Teno's game works well right now and they are wary of load-order changes. Change only what's listed here.

Read first: `CLAUDE.md`, `docs/SESSION-ROLES.md` (your card), `docs/PROJECT-LAYOUT.md`, `Scripts/ModUpdateCheck/README.md`. Run commands from `Scripts/ModUpdateCheck`.

## What's in the plan

31 updates, 257 MB, 18 from Nexus and 13 from mod.io. The full list is in `2026-12-05-update-plan.txt`. Ones to watch:

- **Ancient Mega Pack Plus** 1.14.2.65 → 1.15.1.76: the loot merge patch must be rebuilt afterwards (step 3).
- **Major version jumps:** Many More Monsters 4.4.5 → 5.0, Owlbear Cub Evolved 2.1.2 → 3.0, Us Evolved 1.4 → 2.0.1. Note anything the logs say about them.
- **Odd version strings** that are still upgrades: Necromancy Reanimated 1.44.2.0 → "1.44.05", Valkrana's Spellbook 3.1.9.0 → "3.01.11", featsextra 1.0.72.0 → "1.74", Better Races 0.0.0.1 → "2.1d". If the updater refuses any of these as a downgrade, stop and report rather than forcing it.
- Not in the plan, leave alone: Flame Tongue (a possible update, unconfirmed), and the six mods no longer hosted (Oath of the Watchers, Skynet, Doom Hunter, Shadow Cursed, Enhanced AI, Leila Head Preset).

## Steps

1. **Preconditions:**
   - BG3 is not running.
   - `git -C C:\Projects\BG3Mods status --short Scripts/ModUpdateCheck` is empty (the tool fix is committed as `5a250e8`).
   - Re-run the plan: `. .\_env.ps1; Invoke-Py 'update.py' @()`. It must list the same 31 mods, versions and files as `2026-12-05-update-plan.txt`. A newer version of a mod already in the list, or a new mod in the list, counts as different. **If anything differs, stop and report to Lead.**
2. **Install:** `.\Update-Mods.ps1 -Yes -SkipLoadOrderFix`. It downloads each file, moves each old pak to `Backups\ModCheck\<time>_update\paks`, installs the new pak, updates its version in `modsettings.lsx`, and re-runs the check (read-only network calls). Note the backup folder name. Any refusal (downgrade, changed UUID, name clash) or failed download: let the rest finish, then list it in the report. Don't retry by hand.
3. **Rebuild the loot merge patch** (AMP Plus changed). Teno confirmed: "Rebuild it", and asked that the loot tables don't break. The builder reads the tables straight from the installed paks, so it picks up AMP Plus's new pools by itself. Two things can still go wrong, so check them:
   - **Pak file names.** `config/loot_merge.json` names `AMP_Plus_fcf1d25f-1309-a9f7-ff14-974e39880e42.pak`, `AMPFEDMIX.pak`, `REL_Full_Ancient_c6c0d2bd-6198-de9e-30ad-e8cda1793025.pak` and `Witcher Class.pak`. Check that all four are still in Mods under those names after the install. If the new AMP Plus pak has a different name, **don't build**: report to Lead, because `config/` belongs to the Toolsmith.
   - **The build itself.** First run `.\work\venv\Scripts\python.exe build_lootpatch.py` without `--install`, and read what it prints. The 30 Oct patch merged 29 AMP Plus pools plus `SCL_DarkShamblingMound`. A similar count is fine. Far fewer pools, zero pools, or any error: don't install it, and report.
   - If both are fine: `.\work\venv\Scripts\python.exe build_lootpatch.py --install`. Note its backup folder and the pool count in your report.
4. **Load order:** `.\Fix-LoadOrder.ps1`, the preview only.
   - Nothing to change, or only version updates: move on.
   - It would **move, add or remove any mod**: don't apply. Report the list to Lead; Teno decides that separately.
5. **Test launch:** `.\Test-GameLoad.ps1`. Teno's approval covers this launch to the main menu. It must report that the game kept every entry (404 before this change). If the game resets the order, restore with `.\Restore-ModCheck.ps1 <the update backup folder>` (and the loot patch backup), keep the logs, and report. Don't diagnose further yourself.
6. **Logs:** read the newest Script Extender runtime log from that launch (`%LOCALAPPDATA%\Larian Studios\Baldur's Gate 3\Script Extender Logs\Extender Runtime <UTC>.log`) and the game's own log. Note errors and warnings, especially for the updated mods and the four major-version ones.
7. **Live log:** append one line to `docs/LIVE-LOG.md`: the time; "31 mod updates (list in docs/briefs/2026-12-05-update-plan.txt), loot patch rebuilt"; the commands; the backup folders; the result with the test-launch entry count and any refused mods; the approval quoted as "Yes, all 31". Don't commit.
8. **Report to Lead** in the SESSION-ROLES format. Include the reminder for Teno: if they use BG3 Mod Manager, re-import the order (File → Import Order from File) before its next Export.

## Never

- Touch tool code or `config/`.
- Apply a load-order change that moves mods.
- Delete anything.
- Launch the game other than via `Test-GameLoad.ps1`.
- Download anything not in the plan file.
- Commit or push.
