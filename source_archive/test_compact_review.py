import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CompactReviewTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'source_archive').mkdir()
        self.register = self.root / 'source_archive/scanned_urls.json'
        self.register.write_text(json.dumps([
            {'url': f'https://example.org/{i}', 'status': 'retry', 'scanDate': None,
             'lastAttemptDate': None, 'scope': 'pending'} for i in range(25)]))
        self.script = Path(__file__).with_name('pending_urls.py')

    def run_queue(self, *args):
        return subprocess.run([sys.executable, str(self.script), '--root', str(self.root), *args],
                              capture_output=True, text=True)

    def test_listing_is_bounded_and_full_listing_is_explicit(self):
        self.assertEqual(20, len(self.run_queue('unopened').stdout.splitlines()))
        self.assertEqual(3, len(self.run_queue('unopened', '--limit', '3').stdout.splitlines()))
        self.assertEqual(25, len(self.run_queue('unopened', '--all').stdout.splitlines()))
        self.assertIn('unopened: 25', self.run_queue('--counts').stdout)

    def test_review_requires_scope_and_preserves_record(self):
        args = ('--record-review', '--url', 'https://example.org/1', '--date', '2026-12-16')
        self.assertNotEqual(0, self.run_queue(*args).returncode)
        self.assertEqual('retry', json.loads(self.register.read_text())[1]['status'])
        self.assertNotEqual(0, self.run_queue(*args, '--scope', 'Compared content.').returncode)
        self.assertEqual(0, self.run_queue('--record-access', 'success', '--url', 'https://example.org/1',
                                           '--date', '2026-12-16', '--http-status', '200').returncode)
        self.assertEqual(0, self.run_queue(*args, '--scope', 'Compared content with catalog; no change.').returncode)
        row = json.loads(self.register.read_text())[1]
        self.assertEqual(('processed', '2026-12-16'), (row['status'], row['scanDate']))
        self.assertNotEqual(0, self.run_queue(*args, '--scope', 'again').returncode)
        self.assertIn('unopened: 24', self.run_queue('--counts').stdout)

    def test_sections_cover_all_text_and_output_is_bounded(self):
        text = 'abcde' * 2000
        source = self.root / 'page.txt'
        source.write_text(text)
        script = Path(__file__).with_name('page_sections.py')
        base = [sys.executable, str(script), str(source), '--size', '1000']
        index = subprocess.check_output(base + ['--limit', '2'], text=True)
        self.assertIn('sections=10', index)
        self.assertNotIn('\n3:', index)
        rebuilt = ''.join(subprocess.check_output(base + ['--section', str(i)], text=True)
                          for i in range(1, 11))
        self.assertEqual(text, rebuilt)


if __name__ == '__main__':
    unittest.main()
