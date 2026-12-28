import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import update_releases

README = (ROOT / 'readme.md').read_text(encoding='utf-8')


class ProfileTests(unittest.TestCase):
    def test_every_picture_exists_and_every_asset_is_used(self):
        used = set(re.findall(r'huntermacias/huntermacias/main/assets/([\w.-]+)', README))
        self.assertEqual(used, {p.name for p in (ROOT / 'assets').iterdir()})

    def test_header_parses_and_loads_nothing(self):
        for svg in (ROOT / 'assets').glob('*.svg'):
            text = svg.read_text(encoding='utf-8')
            self.assertEqual(ET.fromstring(text).tag, '{http://www.w3.org/2000/svg}svg')
            self.assertNotRegex(text, r'<script|href=|@import|<image')

    def test_header_has_a_dot_for_every_request(self):
        requests = (ROOT / 'scripts/data/run.bin').stat().st_size // 5
        for theme in ('dark', 'light'):
            still = (ROOT / f'assets/requests-{theme}-still.svg').read_text(encoding='utf-8')
            self.assertEqual(sum(d.count('h') for d in re.findall(r' d="(M0 0m[^"]+)"', still)), requests)
        self.assertIn(f'all {requests:,} of them', README)

    def test_every_moving_picture_has_a_still_one(self):
        self.assertEqual(README.count('<picture>'), README.count('</picture>'))
        for picture in re.findall(r'<picture>.*?</picture>', README, re.S):
            self.assertIn('prefers-reduced-motion: reduce', picture)
            self.assertRegex(picture, r'alt="[^"]{40,}"')

    def test_releases_newest_first_without_drafts_in_pacific_time(self):
        rows = update_releases.table([
            ('Tessalore', {'tag_name': 'v0.14.0', 'published_at': '2026-12-28T00:18:32Z', 'draft': False}),
            ('Spikeproof', {'tag_name': 'v9.9.9', 'published_at': None, 'draft': True}),
            ('Spikeproof', {'tag_name': 'v0.2.0-beta.3', 'published_at': '2026-12-28T23:19:50Z', 'draft': False}),
        ]).splitlines()[2:]
        self.assertEqual(len(rows), 2)
        self.assertTrue(rows[0].startswith('| December 28, 2026 | Spikeproof | [0.2.0-beta.3]'))
        self.assertTrue(rows[1].startswith('| December 27, 2026 | Tessalore | [0.14.0]'))

    def test_writing_releases_changes_only_their_place(self):
        once = update_releases.write(README, 'x\n')
        self.assertEqual(once.split('<!-- releases:start -->')[0], README.split('<!-- releases:start -->')[0])
        self.assertEqual(once.split('<!-- releases:end -->')[1], README.split('<!-- releases:end -->')[1])


if __name__ == '__main__':
    unittest.main()
