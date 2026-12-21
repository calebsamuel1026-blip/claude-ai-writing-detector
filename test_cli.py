import pathlib, subprocess, sys, unittest, tempfile, shutil
root = pathlib.Path(__file__).resolve().parent
script = root / "gate" / "ai_lint.py"

class LintTest(unittest.TestCase):
    def check_cli(self, code, *args, text="", path=script):
        run = subprocess.run([sys.executable, "-I", path, *args], input=text,
                             capture_output=True, encoding="utf8")
        self.assertEqual(run.returncode, code, run.stderr + run.stdout)
        return run.stdout

    def test_clean(self):
        self.check_cli(0, text="I sent the revised model on Friday.")

    def test_corpus(self):
        output = self.check_cli(1, "-", text="As an AI language model I cannot attend.")
        self.assertIn("AI phrase list", output)

    def test_missing_file(self):
        self.check_cli(2, root / "missing-input.fixture")

    def test_missing_corpus(self):
        with tempfile.TemporaryDirectory() as d:
            self.check_cli(2, path=shutil.copy(script, d))

    def test_batch(self):
        with tempfile.TemporaryDirectory() as d:
            files = [pathlib.Path(d) / f"draft {i}.md" for i in range(2)]
            for file, draft in zip(files, ["We spoke on Friday.", "Thanks!"]):
                file.write_text(draft, encoding="utf8")
            self.assertIn("1 of 2 failed", self.check_cli(1, *files))

    def test_help(self):
        self.assertIn("Usage", self.check_cli(0, "--help"))

if __name__ == "__main__":
    unittest.main()
