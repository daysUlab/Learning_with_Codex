"""公開計画と生成物検査の回帰試験（外部通信なし）。"""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import publish_textbooks as p
import render_textbook_portal as portal

class PublicationTests(unittest.TestCase):
    def test_plan(self):
        key="a"*64
        self.assertEqual(p.choose(key,{"key":key}),"artifact")
        self.assertEqual(p.choose(key,{"key":"b"*64}),"build")
        self.assertEqual(p.choose(key,{"key":key},True),"build")
        self.assertEqual(p.choose(key,None),"build")

    def fixture(self,base,book):
        for _,sub,pdf in p.BOOKS[book][2]:
            folder=base/sub
            folder.mkdir(parents=True,exist_ok=True)
            (folder/"index.html").write_text("<html>test</html>")
            (folder/pdf).write_bytes(b"%PDF-1.7\n")
        return base

    def test_required_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            for book in p.BOOKS:
                site=self.fixture(base/book,book)
                p.validate_site(book,site)
                _,sub,pdf=p.BOOKS[book][2][0]
                (site/sub/pdf).write_bytes(b"invalid")
                with self.assertRaises(ValueError):
                    p.validate_site(book,site)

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
        with patch.object(p,"api",side_effect=fake_api), patch.object(p,"trusted_run",return_value=True), patch.object(p,"fingerprint",return_value=key):
            plan=p.make_plan(sha)
        self.assertEqual(plan["neutrino"]["mode"],"artifact")
        self.assertEqual(plan["neutrino"]["artifact"]["run"],"123")
        self.assertEqual(plan["logic"]["mode"],"build")

    def test_missing_old_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan={"qft":dict(mode="build",key="a"*64,artifact=None,fallback_artifact=None)}
            with self.assertRaises(RuntimeError):
                p.assemble(plan,{"qft":"failure"},"a"*40,"run",True,Path(tmp)/"site")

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
            plan={b:dict(mode="build",key=key,artifact=None,
                         fallback_artifact=dict(run="old",sha="c"*40,key=old))
                  for b in p.BOOKS}
            results={b:"success" for b in p.BOOKS}
            results["logic"]="failure"
            def fake_download(book,run,directory):
                return self.fixture(directory,book)
            with patch.object(p,"download_run",side_effect=fake_download), patch.object(p,"fingerprint",side_effect=lambda b,s: old if s=="c"*40 else key):
                versions=p.assemble(plan,results,sha,"run",True,base/"site")
            self.assertEqual(versions["logic"]["status"],"fallback")
            self.assertEqual(versions["logic"]["fingerprint"],old)
            self.assertEqual(versions["neutrino"]["status"],"current")
            self.assertEqual(versions["neutrino"]["fingerprint"],key)
            self.assertTrue((base/"site/qft/index.html").is_file())
            self.assertTrue((base/"site/qft.pdf").is_file())
            portal.render(base/"site")
            page=(base/"site/index.html").read_text(encoding="utf-8")
            self.assertIn("教科書ライブラリ",page)
            self.assertIn('href="qft/"',page)
            self.assertIn("旧版保持中",page)
            self.assertEqual((base/"site/qft/index.html").read_text(),"<html>test</html>")
            (base/"site/qft/qft.pdf").unlink()
            with self.assertRaises(ValueError):
                portal.render(base/"site")
            self.assertTrue((base/"site/logic/index.html").is_file())
            self.assertTrue((base/"site/neutrino/index.html").is_file())
            self.assertEqual(json.loads((base/"site/textbook-versions.json").read_text())["requested_commit"],sha)

if __name__=="__main__":
    unittest.main()
