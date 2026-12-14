"""Validate the skills pack: structure, front matter, licence, and a privacy scan.

Run: python3 -m unittest discover -s tests -v
Standard library only. Python 3.9+.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["life-commands", "client-session", "bot-design-v2", "crosscheck", "visual-story"]
MAX_SKILL_BYTES = 8000

# Each pattern has its first character in a bracket so this file never matches itself.
DENY_WORDS = [
    r"[M]cWilliam",
    r"[m]cw\.gg",
    r"[N]EXUS",
    r"[L]YNX",
    r"[F]orge",
    r"[e]ggbot",
    r"[p]stack",
    r"[b]oteto",
    r"[I]nboxer",
    r"[H]erald",
    r"[C]ompass",
    r"[H]indsight",
    r"[r]ootlaw",
    r"[P]ROBE",
    r"[H]oncho",
    r"[S]oma",
    r"[P]rincess",
    r"[L]jme",
    r"[c]yf\.cx",
    r"[c]yberfreedom\.org",
    r"[E]dgeBot",
    r"[S]kyward",
    r"[L]achlan",
    r"[/]workspace",
    r"[/]home/",
    r"[a]gent-data",
    r"[s]witchboard probe",
    r"[C]reateAgent",
    r"[S]endToAgent",
]
DENY_SHAPES = {
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "ipv4": r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])",
    "uuid": r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    "hex32": r"\b[0-9a-f]{32}\b",
    "key": r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16})",
    "private-key": r"BEGIN [A-Z ]*PRIVATE KEY",
    "other-owner-name": r"\bLachie(?!FREEDOM)",
    "bot-footer": r"\bT-\d{3,}\b",
}
URL = re.compile(r"https?://[^\s)\]>`'\"]+")
ALLOWED_URL_PREFIXES = ("https://github.com/LachieFREEDOM/",)


def tracked_files():
    skip = {".git", "__pycache__"}
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & skip):
            yield p


def front_matter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else None


class SkillStructure(unittest.TestCase):
    def test_every_skill_has_a_folder_and_skill_md(self):
        for name in SKILLS:
            self.assertTrue((ROOT / name / "SKILL.md").is_file(), name)

    def test_no_unlisted_skill_folders(self):
        found = sorted(p.parent.name for p in ROOT.glob("*/SKILL.md"))
        self.assertEqual(found, sorted(SKILLS))

    def test_front_matter(self):
        for name in SKILLS:
            text = (ROOT / name / "SKILL.md").read_text(encoding="utf-8")
            fm = front_matter(text)
            self.assertIsNotNone(fm, f"{name}: no front matter")
            self.assertRegex(fm, rf"(?m)^name: {re.escape(name)}$", name)
            m = re.search(r"description: >-\n((?:  .*\n?)+)", fm)
            self.assertIsNotNone(m, f"{name}: description must be a folded block")
            desc = " ".join(line.strip() for line in m.group(1).splitlines())
            self.assertGreater(len(desc), 60, name)
            self.assertLess(len(desc), 600, name)
            self.assertTrue(desc.startswith("Use when"), f"{name}: description should start with 'Use when'")

    def test_size_and_headings(self):
        for name in SKILLS:
            path = ROOT / name / "SKILL.md"
            data = path.read_bytes()
            self.assertLess(len(data), MAX_SKILL_BYTES, name)
            body = data.decode("utf-8").split("\n---\n", 1)[1]
            self.assertRegex(body, r"(?m)^# ", f"{name}: needs a title heading")
            self.assertRegex(body, r"(?m)^## ", f"{name}: needs sections")

    def test_readme_lists_every_skill(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for name in SKILLS:
            self.assertIn(f"{name}/SKILL.md", readme, name)

    def test_readme_opening_and_licence(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Grok Bot", readme.split("\n\n", 3)[1] + readme.split("\n\n", 3)[2])
        self.assertIn("any agent harness", readme)
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertTrue(lic.startswith("MIT License"))
        self.assertIn("Copyright (c) 2026 LachieFREEDOM", lic)


class Privacy(unittest.TestCase):
    def test_no_denied_words(self):
        for p in tracked_files():
            text = p.read_text(encoding="utf-8", errors="ignore")
            for pat in DENY_WORDS:
                self.assertIsNone(re.search(pat, text), f"{p.relative_to(ROOT)} matches {pat}")

    def test_visual_story_has_no_private_attribution(self):
        text = (ROOT / "visual-story" / "SKILL.md").read_text(encoding="utf-8")
        private_terms = r"\b(?:[N]EXUS|[H]erald|[L]achie|[C]yberFreedom|[G]rok|fleet|owner|[M]cWilliam)\b"
        self.assertIsNone(re.search(private_terms, text, re.IGNORECASE))

    def test_no_denied_shapes(self):
        for p in tracked_files():
            text = p.read_text(encoding="utf-8", errors="ignore")
            for label, pat in DENY_SHAPES.items():
                self.assertIsNone(re.search(pat, text), f"{p.relative_to(ROOT)} has {label}")

    def test_urls_are_allowlisted(self):
        for p in tracked_files():
            text = p.read_text(encoding="utf-8", errors="ignore")
            for url in URL.findall(text):
                self.assertTrue(url.startswith(ALLOWED_URL_PREFIXES), f"{p.relative_to(ROOT)}: {url}")

    def test_no_binary_or_odd_files(self):
        allowed = {".md", ".py", ".yml", ""}
        for p in tracked_files():
            self.assertIn(p.suffix, allowed, str(p.relative_to(ROOT)))


if __name__ == "__main__":
    unittest.main()
