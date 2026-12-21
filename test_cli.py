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

    def test_financial_nouns(self):
        for text in ("Net leverage fell to 2x.", "The fund reduced leverage.",
                     "Gross leverage was flat.", "Leverage stood at 5x.",
                     "The issuer had leverage of 12.5x.", "Our leverage ratios changed.",
                     "We use robust standard errors."):
            with self.subTest(text=text):
                self.check_cli(0, text=text)

    def test_financial_terms_do_not_hide_sales_language(self):
        for text in ("Leverage our network.", "We leverage assets.",
                     "Our firm leverages data.", "Leveraging these insights works.",
                     "We leverage rational thinking.", "We offer robust solutions.",
                     "Net leverage fell. We leverage automation.",
                     "Robust standard errors support our robust tools."):
            with self.subTest(text=text):
                self.check_cli(1, text=text)

    def test_help(self):
        self.assertIn("Usage", self.check_cli(0, "--help"))

if __name__ == "__main__":
    unittest.main()
