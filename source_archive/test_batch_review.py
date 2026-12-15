import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class BatchReviewTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'source_archive').mkdir()
        self.urls = ['https://example.org/a', 'https://example.org/b']
        (self.root / 'source_archive/scanned_urls.json').write_text(json.dumps([
            {'url': self.urls[0], 'status': 'retry', 'scope': 'pending'},
            {'url': self.urls[1], 'status': 'retry', 'scope': 'pending', 'extract': '.work/full-coverage-extracts/missing.json'},
        ]))
        (self.root / 'Business_Central_Updates.json').write_text(json.dumps([
            {'feature': 'Sales invoice', 'description': 'Sales invoice preview', 'minorVersion': '24.0', 'primarySource': self.urls[0]},
            {'feature': 'Purchases', 'description': 'Purchases for vendors', 'minorVersion': '25.0', 'primarySource': self.urls[1]},
        ]))
        self.review = Path(__file__).with_name('review_context.py').resolve()
        self.save = Path(__file__).with_name('save_evidence.py').resolve()
        self.shared = self.root / 'shared-extracts'

    def run_review(self, *args, check=True):
        return subprocess.run([sys.executable, str(self.review), *map(str, args), '--root', str(self.root)],
                              capture_output=True, text=True, check=check)

    def test_batch_matches_single_preserves_data_and_rejects_unknown(self):
        urls_file = self.root / 'urls.txt'
        urls_file.write_text('\n'.join(self.urls + [self.urls[0]]) + '\n')
        paths = [self.root / 'source_archive/scanned_urls.json', self.root / 'Business_Central_Updates.json']
        before = [p.read_bytes() for p in paths]
        batch = json.loads(self.run_review('--urls-file', urls_file).stdout)
        self.assertEqual(2, len(batch))
        for url, result in zip(self.urls, batch):
            self.assertEqual(json.loads(self.run_review(url).stdout), result)
            self.assertEqual(url, result['register']['url'])
        self.assertEqual('missing', batch[1]['evidence']['state'])
        self.assertEqual(before, [p.read_bytes() for p in paths])
        urls_file.write_text(self.urls[0] + '\nhttps://example.org/unknown\n')
        failed = self.run_review('--urls-file', urls_file, check=False)
        self.assertNotEqual(0, failed.returncode)
        self.assertEqual('', failed.stdout)

    def test_shared_evidence_can_be_reused_and_partial_stays_partial(self):
        text = self.root / 'text.txt'
        text.write_text('Incomplete source material about sales invoice.')
        cmd = [sys.executable, str(self.save), '--root', str(self.root), '--url', self.urls[0],
               '--text-file', str(text), '--extract-root', str(self.shared),
               '--completeness', 'partial', '--retrieved-at', '2026-12-15']
        stored = subprocess.run(cmd, capture_output=True, text=True, check=True)
        meta = json.loads(stored.stdout)
        self.assertFalse(meta['complete'])
        duplicate = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(0, duplicate.returncode)
        review = json.loads(self.run_review(self.urls[0], '--extract-root', self.shared).stdout)
        self.assertEqual('saved', review['evidence']['state'])
        self.assertFalse(review['evidence']['complete'])
        self.assertIn('Incomplete source', review['evidence']['excerpt'])
        review_without_shared = json.loads(self.run_review(self.urls[0]).stdout)
        self.assertEqual('not recorded', review_without_shared['evidence']['state'])

    def test_legacy_missing_extract_falls_back_to_shared_and_detects_changes(self):
        text = self.root / 'text.txt'
        text.write_text('Source for purchases')
        cmd = [sys.executable, str(self.save), '--root', str(self.root), '--url', self.urls[1],
               '--text-file', str(text), '--extract-root', str(self.shared),
               '--completeness', 'unknown', '--retrieved-at', '2026-12-15']
        saved = json.loads(subprocess.check_output(cmd, text=True))
        result = json.loads(self.run_review(self.urls[1], '--extract-root', self.shared).stdout)
        self.assertEqual('saved', result['evidence']['state'])
        self.assertIsNone(result['evidence']['complete'])
        evidence_file = Path(saved['path'])
        data = json.loads(evidence_file.read_text())
        data['text'] = 'Changed without updating digest'
        evidence_file.write_text(json.dumps(data))
        result = json.loads(self.run_review(self.urls[1], '--extract-root', self.shared).stdout)
        self.assertEqual('digest mismatch', result['evidence']['state'])

    def test_symlink_cannot_escape_shared_extract_root(self):
        import hashlib
        self.shared.mkdir()
        outside = self.root / 'outside.json'
        outside.write_text(json.dumps({'url': self.urls[0], 'text': 'not permitted'}))
        key = hashlib.sha256(self.urls[0].encode()).hexdigest()
        (self.shared / (key + '.json')).symlink_to(outside)
        result = json.loads(self.run_review(self.urls[0], '--extract-root', self.shared).stdout)
        self.assertEqual('unsupported extract path', result['evidence']['state'])


if __name__ == '__main__':
    unittest.main()
