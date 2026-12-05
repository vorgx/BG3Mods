"""Mods taken down on Nexus (5 Dec 2026: Oath of the Watchers 18306, Skynet 19315). The API still returns the mod with
status "removed" and available false, but refuses its file list (403), so the cache entry has no "files" key.
Such a mod shows as "No longer hosted" (status gone) unless mod.io still hosts it, no step crashes, and update.py never
plans a download for it."""
import json, os, re, shutil, subprocess, unittest
import sandbox as S

NODE = shutil.which("node")
U = {k: f"{i:08x}-0000-4000-a000-{i:012x}" for i, k in enumerate(["sky", "oath", "hosted", "nolist", "normal", "lost", "hidden"], start=1)}
MTIME = "2026-10-31T12:00:00+00:00"  # every pak "installed" on 31 Oct
T_MTIME = 1793448000


def removed(mid, updated, version="1"):
    """A cache entry shaped like the real ones for 18306 and 19315."""
    return {"mod_status": 200, "files_status": 403,
            "mod": {"mod_id": mid, "status": "removed", "available": False, "version": version, "author": "Someone",
                    "updated_timestamp": updated, "description": "", "domain_name": "baldursgate3"}}


def row(pak, key, name, nexus_id=None, file_id=None, modio_id=None, version="1.0.0.0"):
    return {"pak": pak, "size": 1, "mtime": MTIME, "name": name, "author": "t", "uuid": U[key], "folder": pak[:-4],
            "version": version, "nexus_id": nexus_id, "nexus_file_id": file_id, "modio_id": modio_id, "enabled": True}


class RemovedFromNexusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sb = cls.sb = S.Sandbox("removed_nexus")
        rows = [row("Skynet.pak", "sky", "Skynet", 19315),
                row("Oath_Watchers.pak", "oath", "Oath of the Watchers Lv20 Expansion", 18306, 123913, 5225429, "2.0.2.1"),
                row("Hosted.pak", "hosted", "Hosted Elsewhere", 500, None, 600, "1.1.0.0"),
                row("NoList.pak", "nolist", "No File List", 700),
                row("Normal.pak", "normal", "Normal Mod", 800, 8001),
                row("Lost.pak", "lost", "Lost Page", 900),  # the page itself answers 404: no "mod" key at all
                row("Hidden.pak", "hidden", "Hidden Page", 1000, 10001)]
        for r in rows:
            sb.add_mod(r["pak"], r["folder"], r["name"], r["uuid"])
        sb.write_modsettings()
        sb.work_json("installed.json", rows)
        sb.work_json("nexus_cache.json", {
            "19315": removed(19315, 1794670476),  # 2026-11-14
            "18306": removed(18306, 1785256925, "2.0.2.1"),  # 2026-07-28
            "500": removed(500, 1785256925),
            # still published, but the file list request failed: not "gone", just not checkable
            "700": {"mod_status": 200, "files_status": 403, "mod": {"name": "No File List", "status": "published", "available": True}},
            "900": {"mod_status": 404, "files_status": 404},
            # hidden for now, but its files are still listed: judged as normal, not gone
            "1000": {"mod_status": 200, "files_status": 200, "mod": {"name": "Hidden Page", "status": "hidden", "available": False},
                     "files": {"files": [{"file_id": 10001, "name": "Hidden Page", "category_name": "MAIN", "version": "1.0",
                                          "uploaded_timestamp": T_MTIME - 10 * 86400, "file_name": "hidden.zip"}], "file_updates": []}},
            "800": {"mod_status": 200, "files_status": 200, "mod": {"name": "Normal Mod", "status": "published", "available": True,
                                                                    "description": "Load this after everything else."},
                    "files": {"files": [{"file_id": 8001, "name": "Normal Mod", "category_name": "MAIN", "version": "1.0",
                                         "uploaded_timestamp": T_MTIME - 10 * 86400, "file_name": "normal.zip"}],
                              "file_updates": []}},
        })
        # mod.io returns only mods it still hosts: 5225429 (Oath) is missing, 600 (Hosted) has a newer file
        sb.work_json("modio_cache.json", {"game_id": 1, "mods": {"600": {
            "id": 600, "name": "Hosted Elsewhere", "status": 1, "visible": 1, "profile_url": "https://mod.io/g/baldursgate3/m/hosted",
            "modfile": {"id": 6001, "version": "1.2", "date_added": T_MTIME + 5 * 86400, "filename": "hosted.zip", "filesize": 1,
                        "download": {"binary_url": "stub://modio/hosted.zip"}}}}})
        cls.first = sb.run("analyze.py")
        sb.run("verify.py")
        cls.second = sb.run("analyze.py")
        cls.report = {m["pak"]: m for m in sb.work_json("report.json")["mods"]}
        sb.run("lo_notes.py")
        generated = sb.work_json("report.json")["generated"]
        sb.analyse(list(cls.report.values()))  # lo_scan + lo_analyze on the same report
        sb.work_json("report.json", {"generated": generated, "mods": list(cls.report.values())})
        graphql = os.path.join(sb.root, "graphql.json")
        sb.write_json(graphql, [])
        cls.addons = sb.run("addons.py", env=sb.env(BG3MC_TEST_GRAPHQL=graphql))
        cls.html = os.path.join(sb.root, "report.html")
        sb.run("build.py", cls.html)

    def test_removed_mod_is_gone_with_note(self):
        m = self.report["Skynet.pak"]
        self.assertEqual(m["status"], "gone")
        self.assertEqual(m["sources"][0]["status"], "gone")
        self.assertEqual(m["sources"][0]["note"], "Removed from Nexus (status: removed, last updated 2026-11-14). Keep your copy.")
        self.assertIsNone(m["manual_note"])  # no hand entry in extra_matches.json needed

    def test_checks_modio_first(self):
        oath = self.report["Oath_Watchers.pak"]
        self.assertEqual(oath["status"], "gone")  # mod.io doesn't host it either
        self.assertIn("last updated 2026-07-28", oath["sources"][0]["note"])
        self.assertIn("It isn't in mod.io's listing either", oath["sources"][0]["note"])
        hosted = self.report["Hosted.pak"]
        self.assertEqual(hosted["status"], "update")  # mod.io still hosts it, so its version counts as normal
        self.assertEqual({s["source"]: s["status"] for s in hosted["sources"]}, {"nexus": "gone", "modio": "update"})

    def test_missing_file_list_on_a_live_page_is_not_gone(self):
        m = self.report["NoList.pak"]
        self.assertEqual(m["status"], "unknown")
        self.assertIn("HTTP 403", m["sources"][0]["note"])

    def test_normal_mod_unaffected(self):
        self.assertEqual(self.report["Normal.pak"]["status"], "current")

    def test_page_with_no_mod_record_is_not_gone(self):
        # a 404 can also be a wrong hand-entered id, so it stays "Not found online"
        self.assertEqual(self.report["Lost.pak"]["status"], "unknown")
        self.assertEqual(self.report["Lost.pak"]["sources"], [])

    def test_hidden_page_with_files_is_checked_as_normal(self):
        m = self.report["Hidden.pak"]
        self.assertEqual(m["status"], "current")
        self.assertIn("(Nexus page status: hidden.)", m["sources"][0]["note"])

    def test_counts_line(self):
        for out in (self.first, self.second):
            self.assertRegex(out, r"'gone': 2")

    @unittest.skipUnless(NODE, "Node.js is needed to run the report's script")
    def test_report_page_counts_them_apart(self):
        def render(*f):
            r = subprocess.run([NODE, os.path.join(S.TESTS, "render_report.js"), self.html, *f], capture_output=True,
                               text=True, encoding="utf-8", timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr)
            return json.loads(r.stdout)
        page = render()
        self.assertRegex(page["stats"], r"<b>2</b><span>No longer hosted, keep</span>")
        self.assertRegex(page["stats"], r"<b>3</b><span>Need attention</span>")  # Hosted (update), NoList and Lost (unknown)
        self.assertNotIn("Skynet", page["list"])
        gone = render("gone")["list"]
        self.assertIn("Skynet", gone)
        self.assertIn("Removed from Nexus (status: removed, last updated 2026-11-14)", gone)

    def test_update_never_plans_a_removed_mod(self):
        out = self.sb.run("update.py")
        self.assertIn("1 downloads", out)  # Hosted, from mod.io
        self.assertIn("[modio: hosted.zip", out)
        self.assertNotRegex(out, r"(?m)^  - .*(Skynet|Oath)")

    def test_update_ignores_a_removed_page_even_if_marked_update(self):
        # a hand verdict of "update" on a mod whose only source was taken down, with a stale file list left in the cache
        sb = S.Sandbox("removed_nexus_update")
        sb.add_mod("Skynet.pak", "Skynet", "Skynet", U["sky"])
        sb.write_modsettings()
        stale = removed(19315, 1794670476)
        stale["files"] = {"files": [{"file_id": 1, "name": "Main", "category_name": "MAIN", "uploaded_timestamp": 1,
                                     "file_name": "skynet.zip", "version": "9", "size_in_bytes": 1}]}
        sb.work_json("nexus_cache.json", {"19315": stale})
        sb.analyse([{"pak": "Skynet.pak", "name": "Skynet", "uuid": U["sky"], "version": "1.0.0.0", "status": "update",
                     "sources": [{"source": "nexus", "id": 19315, "status": "gone", "latest_file": "Main"}]}])
        out = sb.run("update.py")
        self.assertIn("0 downloads", out)
        self.assertIn("[WARN] Skynet.pak: no downloadable file found", out)


if __name__ == "__main__":
    unittest.main()
