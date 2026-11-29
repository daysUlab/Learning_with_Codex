"""公開計画と安全なスナップショットの回帰試験（外部通信なし）。"""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import publish_textbooks as p

class PublicationTests(unittest.TestCase):
    def test_plan(self):
        key="a"*64
        other="b"*64
        self.assertEqual(p.choose(key,[f"bundle-{key}.zip"]),"snapshot")
        self.assertEqual(p.choose(key,[],key,True),"seed")
        self.assertEqual(p.choose(key,[],other,True),"build")
        self.assertEqual(p.choose(key,[f"bundle-{key}.zip"],key,True,True),"build")
        self.assertEqual(p.choose(key,[],key,False),"build")

    def fixture(self,base,book):
        for _,sub,pdf in p.BOOKS[book][2]:
            folder=base/sub
            folder.mkdir(parents=True,exist_ok=True)
            (folder/"index.html").write_text("<html>test</html>")
            (folder/pdf).write_bytes(b"%PDF-1.7\n")
        return base

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            source="a"*40
            key="b"*64
            for book in p.BOOKS:
                site=self.fixture(base/book,book)
                archive=base/f"{book}.zip"
                p.pack(book,site,archive,source,key)
                with patch.object(p,"fingerprint",return_value=key):
                    dest,m=p.unpack(book,archive,base/f"out-{book}",key)
                p.validate_site(book,dest)
                self.assertEqual(m["source_sha"],source)
                with patch.object(p,"fingerprint",return_value="c"*64):
                    with self.assertRaises(ValueError):
                        p.unpack(book,archive,base/f"bad-{book}",key)

    def test_recover_failed_run(self):
        sha="a"*40
        key="b"*64
        record=dict(id=123,status="completed",head_branch="main",event="push",
                    path=".github/workflows/build_qft_book.yml",head_sha=sha,conclusion="failure")
        def fake_api(path,missing_ok=False):
            if "workflows/" in path:
                return {"workflow_runs":[record]}
            if path.endswith("/jobs?filter=latest&per_page=100"):
                return {"jobs":[{"name":"neutrino / build","conclusion":"success"},
                                {"name":"logic / build","conclusion":"failure"}]}
            if "/artifacts?" in path:
                return {"artifacts":[{"name":"neutrino-matter-book","expired":False},
                                     {"name":"logic-book","expired":False}]}
            return None
        with patch.object(p,"api",side_effect=fake_api), patch.object(p,"trusted_run",return_value=True), patch.object(p,"fingerprint",return_value=key), patch.object(p,"assets",return_value=[]):
            plan=p.make_plan(sha)
        self.assertEqual(plan["neutrino"]["mode"],"artifact")
        self.assertEqual(plan["neutrino"]["artifact"]["run"],"123")
        self.assertEqual(plan["logic"]["mode"],"build")

    def test_invalid_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            archive=base/"bad.zip"
            with zipfile.ZipFile(archive,"w") as z:
                z.writestr("site/../../bad","bad")
            with self.assertRaises(ValueError):
                p.unpack("qft",archive,base/"out","a"*64)

    def test_root_collision(self):
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"logic").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_partial_assembly(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            key="b"*64
            old="c"*64
            sha="a"*40
            plan={b:dict(mode="build",key=key,fallback=[],artifact=None,
                         fallback_artifact=dict(run="old",sha=sha,key=old))
                  for b in p.BOOKS}
            results={b:"success" for b in p.BOOKS}
            results["logic"]="failure"
            def fake_download(book,run,directory):
                return self.fixture(directory,book)
            with patch.object(p,"download_run",side_effect=fake_download), patch.object(p,"save_snapshot",side_effect=RuntimeError("403")) as save:
                versions=p.assemble(plan,results,sha,"run",True,base/"site",base/"bundles")
                save.assert_not_called()
            self.assertTrue((base/"bundles"/"neutrino"/f"bundle-{key}.zip").is_file())
            self.assertEqual(versions["logic"]["status"],"fallback")
            self.assertEqual(versions["logic"]["fingerprint"],old)
            self.assertEqual(versions["neutrino"]["status"],"current")
            self.assertEqual(versions["neutrino"]["fingerprint"],key)
            self.assertTrue((base/"site/logic/index.html").is_file())
            self.assertTrue((base/"site/neutrino/index.html").is_file())
            self.assertEqual(json.loads((base/"site/textbook-versions.json").read_text())["requested_commit"],sha)

if __name__=="__main__":
    unittest.main()
