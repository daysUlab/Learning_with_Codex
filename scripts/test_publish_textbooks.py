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
            (folder/"index.html").write_text("<html><body><main>test</main></body></html>", encoding="utf-8")
            (folder/"chapters").mkdir(exist_ok=True)
            (folder/"chapters/01.html").write_text("<html><main>chapter</main></html>", encoding="utf-8")
            (folder/"redirect.html").write_text("<html><head></head></html>", encoding="utf-8")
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
        with patch.object(p,"published_records",return_value={}), patch.object(p,"api",side_effect=fake_api), patch.object(p,"trusted_run",return_value=True), patch.object(p,"fingerprint",return_value=key):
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
            site = base/"site"
            for sub in ("qft", "logic", "cosmic", "cosmic-physics", "neutrino", "decision", "database-theory", "culture", "conversation", "lean-formal-mathematics", "interior-design"):
                entry = (site/sub/"index.html").read_text(encoding="utf-8")
                chapter = (site/sub/"chapters/01.html").read_text(encoding="utf-8")
                self.assertIn('data-textbook-portal="back" href="../index.html"', entry)
                self.assertIn('data-textbook-portal="back" href="../../index.html"', chapter)
                self.assertIn("教科書ライブラリへ戻る", entry)
                self.assertIn("<main>", entry)
                self.assertNotIn("data-textbook-portal", (site/sub/"redirect.html").read_text())
            legacy = (site/"chapters/01.html").read_text(encoding="utf-8")
            self.assertIn('data-textbook-portal="back" href="../index.html"', legacy)
            self.assertNotIn('data-textbook-portal="back"', page)
            portal.render(site)
            self.assertEqual((site/"qft/index.html").read_text(encoding="utf-8").count('data-textbook-portal="back"'), 1)
            (base/"site/qft/qft.pdf").unlink()
            with self.assertRaises(ValueError):
                portal.render(base/"site")
            self.assertTrue((base/"site/logic/index.html").is_file())
            self.assertTrue((base/"site/neutrino/index.html").is_file())
            self.assertEqual(json.loads((base/"site/textbook-versions.json").read_text())["requested_commit"],sha)

    def test_candidate_provenance(self):
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="workflow_dispatch",
                 head_branch="work-qft",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/qft-book.yml",head_sha=sha)
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True):
            self.assertTrue(p.trusted_candidate(run,"qft",sha))
            for field,value in (("event","pull_request"),("head_branch","main"),
                                ("conclusion","failure"),("head_repository",{"full_name":"other/repo"}),
                                ("path",".github/workflows/build_logic_book.yml")):
                self.assertFalse(p.trusted_candidate(dict(run,**{field:value}),"qft",sha))
            with patch.object(p,"fingerprint",return_value="key"), patch.object(p,"api",side_effect=[
                {"jobs":[{"name":"build","conclusion":"success"}]},
                {"artifacts":[{"name":"qft-book","expired":False}]}]):
                self.assertEqual(p.candidate_artifact(run,"qft",sha,"key")["origin"],"candidate")
            with patch.object(p,"fingerprint",return_value="other"):
                self.assertIsNone(p.candidate_artifact(run,"qft",sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,"qft",sha))

    def test_published_candidate_fallback(self):
        run=dict(id=7,head_sha="a"*40)
        record=dict(status="current",source_sha="a"*40,artifact_run="7",fingerprint="key")
        with patch.object(p,"trusted_candidate",return_value=True), patch.object(p,"fingerprint",return_value="key"), patch.object(p,"candidate_artifact",return_value=dict(run="7",sha="a"*40,key="key",origin="candidate")):
            selected=p.published_candidate(run,"qft","b"*40,record)
            self.assertEqual(selected["origin"],"published_candidate")
            self.assertIsNone(p.published_candidate(run,"qft","b"*40,dict(record,fingerprint="wrong")))
            self.assertIsNone(p.published_candidate(run,"qft","b"*40,dict(record,source_sha="wrong")))
        with patch.object(p,"fingerprint",return_value="new"), patch.object(p,"verified_artifact_sources",
                return_value={b:[dict(run="7",sha="a"*40,key="key",origin="published_candidate")] for b in p.BOOKS}):
            plan=p.make_plan("b"*40)
        self.assertTrue(all(x["mode"]=="build" and x["fallback_artifact"]["run"]=="7" for x in plan.values()))

    def test_fingerprint_ignores_only_management_files(self):
        folder=p.BOOKS["cosmic"][0]
        workflow=".github/workflows/"+p.BOOKS["cosmic"][1]
        def fake_command(*args, capture=False):
            if args[1]=="show":
                return "旧workflow"
            if args[-1]==workflow:
                return "100644 blob workflow\t"+workflow+"\n"
            revision=args[3]
            return "100644 blob "+("changed" if revision=="chapter" else "original")+"\t"+folder+"/chapters/01.qmd\n"+"100644 blob "+revision+"\t"+folder+"/PROGRESS.md\n"
        with patch.object(p,"command",side_effect=fake_command):
            self.assertEqual(p.fingerprint("cosmic","one"),p.fingerprint("cosmic","two"))
            self.assertNotEqual(p.fingerprint("cosmic","one"),p.fingerprint("cosmic","chapter"))

    def test_ready_pr_candidate(self):
        repo="daysUlab/Learning_with_Codex"
        sha="a"*40
        record=dict(id=8,status="completed",conclusion="success",event="pull_request",
                    head_branch="work-qft",head_repository={"full_name":repo},
                    repository={"full_name":repo},path=".github/workflows/qft-book.yml",
                    head_sha=sha,pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-qft"}}])
        artifacts={"artifacts":[{"name":"qft-book","expired":False}]}
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(record,"qft",sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(record,"qft",sha,"key"))
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[{"name":p.CANDIDATE_STEP,"conclusion":"skipped"}])]}):
                self.assertIsNone(p.candidate_artifact(record,"qft",sha,"key"))
            with patch.object(p,"api",side_effect=[{"jobs":[job]},{"artifacts":[{"name":"qft-book","expired":True}]}]):
                self.assertIsNone(p.candidate_artifact(record,"qft",sha,"key"))
            self.assertFalse(p.trusted_candidate(dict(record,pull_requests=[]),"qft",sha))
            self.assertFalse(p.trusted_candidate(dict(record,head_repository={"full_name":"fork/repo"}),"qft",sha))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(record,"qft",sha))
            self.assertIsNone(p.candidate_artifact(record,"qft",sha,"different"))

    def test_trigger_only_fingerprint_compatibility(self):
        folder, workflow, _=p.BOOKS["qft"]
        original="name: test\non:\n  workflow_call:\n  workflow_dispatch:\njobs:\n  build:\n    runs-on: ubuntu-24.04\n    steps:\n      - uses: actions/checkout@v4\n      - run: quarto render\n"
        modified=original.replace("  workflow_dispatch:\n","  workflow_dispatch:\n"+p.candidate_trigger_block(folder,workflow)).replace("  build:\n","  build:\n"+p.CANDIDATE_GUARD).replace("      - uses: actions/checkout@v4\n",p.CANDIDATE_CHECKOUT)
        self.assertEqual(p.canonical_workflow(modified,folder,workflow),original)
        self.assertNotEqual(p.canonical_workflow(modified.replace("quarto render","quarto render --to html"),folder,workflow),original)
        self.assertEqual(p.canonical_workflow(modified.replace("CANDIDATE_SHA:", "OTHER_SHA:"),folder,workflow),modified.replace("CANDIDATE_SHA:", "OTHER_SHA:"))
        data=original.encode()
        blob=p.subprocess.run(["git","hash-object","--stdin"], input=data, stdout=p.subprocess.PIPE, check=True).stdout.decode().strip()
        path=".github/workflows/"+workflow
        line="100644 blob "+("a"*40)+"\t"+path+"\n"
        with patch.object(p,"command",return_value=modified):
            self.assertEqual(p.workflow_fingerprint_line("sha",path,folder,workflow,line),"100644 blob "+blob+"\t"+path+"\n")

    def test_candidate_not_fallback(self):
        with patch.object(p,"fingerprint",return_value="key"), patch.object(p,"verified_artifact_sources",
                return_value={b:[dict(run="7",sha="a"*40,key="key",origin="candidate")] for b in p.BOOKS}):
            plan=p.make_plan("a"*40)
        self.assertTrue(all(x["mode"]=="artifact" and x["fallback_artifact"] is None for x in plan.values()))

    def test_decision_registration(self):
        book="decision"
        self.assertEqual(p.BOOKS[book], ("math_tower/everyday_decision_optimization",
            "everyday-decision-book.yml", (("everyday-decision-book", "decision", "everyday-decision.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"decision / build")
        self.assertIn("decision",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="workflow_dispatch",
                 head_branch="work-everyday-decision",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/everyday-decision-book.yml",head_sha=sha)
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True):
            with patch.object(p,"fingerprint",return_value="key"), patch.object(p,"api",side_effect=[
                {"jobs":[{"name":"build","conclusion":"success"}]},
                {"artifacts":[{"name":"everyday-decision-book","expired":False}]}]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"decision").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_database_registration(self):
        book="database"
        self.assertEqual(p.BOOKS[book], ("db_tower/05_database_theory",
            "database-theory-book.yml", (("database-theory-book", "database-theory", "database-theory.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"database / build")
        self.assertIn("database-theory",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="pull_request",
                 head_branch="work-db-textbook",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/database-theory-book.yml",head_sha=sha,
                 pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-db-textbook"}}])
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        artifacts={"artifacts":[{"name":"database-theory-book","expired":False}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(run,book,sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"database-theory").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_culture_registration(self):
        book="culture"
        self.assertEqual(p.BOOKS[book], ("humanities_tower/cultural_literacy_and_aesthetics",
            "cultural-literacy-book.yml", (("cultural-literacy-book", "culture", "cultural-literacy.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"culture / build")
        self.assertIn("culture",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="pull_request",
                 head_branch="work-cultural-literacy",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/cultural-literacy-book.yml",head_sha=sha,
                 pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-cultural-literacy"}}])
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        artifacts={"artifacts":[{"name":"cultural-literacy-book","expired":False}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(run,book,sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"culture").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_conversation_registration(self):
        book="conversation"
        self.assertEqual(p.BOOKS[book], ("humanities_tower/conversation_and_small_talk",
            "conversation-book.yml", (("conversation-book", "conversation", "conversation-and-small-talk.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"conversation / build")
        self.assertIn("conversation",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="pull_request",
                 head_branch="work-conversation-restored-20261206",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/conversation-book.yml",head_sha=sha,
                 pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-conversation-restored-20261206"}}])
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        artifacts={"artifacts":[{"name":"conversation-book","expired":False}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(run,book,sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"conversation").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_lean_formal_registration(self):
        book="lean_formal"
        self.assertEqual(p.BOOKS[book], ("logic_tower/07_lean_and_formal_mathematics",
            "lean-formal-mathematics-book.yml", (("lean-formal-mathematics-book", "lean-formal-mathematics", "lean-formal-mathematics.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"lean_formal / build")
        self.assertIn("lean-formal-mathematics",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="pull_request",
                 head_branch="work-lean-formal-mathematics",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/lean-formal-mathematics-book.yml",head_sha=sha,
                 pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-lean-formal-mathematics"}}])
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        artifacts={"artifacts":[{"name":"lean-formal-mathematics-book","expired":False}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(run,book,sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"lean-formal-mathematics").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

    def test_interior_registration(self):
        book="interior"
        self.assertEqual(p.BOOKS[book], ("humanities_tower/interior_design",
            "interior-design-book.yml", (("interior-design-book", "interior-design", "interior-design.pdf"),)))
        self.assertEqual(p.JOB_NAMES[book],"interior / build")
        self.assertIn("interior-design",p.RESERVED)
        sha="a"*40
        repo="daysUlab/Learning_with_Codex"
        run=dict(id=7,status="completed",conclusion="success",event="pull_request",
                 head_branch="work-interior-design",head_repository={"full_name":repo},
                 repository={"full_name":repo},path=".github/workflows/interior-design-book.yml",head_sha=sha,
                 pull_requests=[{"base":{"ref":"main"},"head":{"ref":"work-interior-design"}}])
        job={"name":"build","conclusion":"success","steps":[{"name":p.CANDIDATE_STEP,"conclusion":"success"}]}
        artifacts={"artifacts":[{"name":"interior-design-book","expired":False}]}
        with patch.dict(p.os.environ,{"GITHUB_REPOSITORY":repo}), patch.object(p,"ancestor",return_value=True), patch.object(p,"fingerprint",return_value="key"):
            with patch.object(p,"api",side_effect=[{"jobs":[job]},artifacts]):
                self.assertEqual(p.candidate_artifact(run,book,sha,"key")["origin"],"candidate")
            with patch.object(p,"api",return_value={"jobs":[dict(job,steps=[])]}):
                self.assertIsNone(p.candidate_artifact(run,book,sha,"key"))
            with patch.object(p,"ancestor",return_value=False):
                self.assertFalse(p.trusted_candidate(run,book,sha))
        with tempfile.TemporaryDirectory() as tmp:
            site=self.fixture(Path(tmp),"qft")
            (site/"interior-design").mkdir()
            with self.assertRaises(ValueError):
                p.validate_site("qft",site)

if __name__=="__main__":
    unittest.main()
