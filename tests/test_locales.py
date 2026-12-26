import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "start.html").read_text(encoding="utf8")
MESSAGES = json.loads(HTML.split('id="messages">',1)[1].split('</script>',1)[0])


class Locales(unittest.TestCase):
    def test_same_keys(self):
        self.assertEqual(set(MESSAGES), {"en", "zh-Hant"})
        self.assertEqual(set(MESSAGES["en"]),set(MESSAGES["zh-Hant"]))

    def test_translated_strings(self):
        for key, value in MESSAGES["en"].items():
            with self.subTest(key=key):
                self.assertTrue(value.strip())
                self.assertNotRegex(value, "[一-鿿]")
                self.assertRegex(MESSAGES["zh-Hant"][key], "[一-鿿]")

    def test_static_labels(self):
        labels = set(re.findall('data-t="([^"]+)"',HTML))
        self.assertIn("page",labels)
        for locale in MESSAGES.values():
            self.assertFalse(labels-set(locale))

    def test_skill_guides(self):
        skill = ROOT / "skills/vibecoding-for-beginner"
        for directory in ["references","assets/templates"]:
            folder = skill / directory
            for page in folder.glob("*.md"):
                self.assertTrue((folder/"en"/page.name).read_text(encoding="utf8").strip())
                self.assertRegex(page.read_text(encoding="utf8"),"[一-鿿]")
