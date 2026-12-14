import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class ReviewContextTest(unittest.TestCase):
    def test_registered_extract_and_cross_version_match(self):
        script = Path(__file__).with_name('review_context.py').resolve()
        self.assertTrue(script.is_file(), 'missing review-context CLI')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / 'source_archive'
            archive.mkdir()
            cache = root / '.work/full-coverage-extracts/a.json'
            cache.parent.mkdir(parents=True)
            url = 'https://example.org/release'
            cache.write_text(json.dumps(dict(url=url, text='x' * 1000 + ' Registration No. extended.', title='Update')))
            reg = archive / 'scanned_urls.json'
            reg.write_text(json.dumps([dict(url=url, status='retry', scope='pending', extract=cache.relative_to(root).as_posix())]))
            catalog = root / 'Business_Central_Updates.json'
            catalog.write_text(json.dumps([dict(feature='Contacts', minorVersion='22.1', description='Show registration no. for contacts')]))
            cmd = [sys.executable, str(script), url, '--root', tmp, '--query', 'Registration No.']
            before = [p.read_bytes() for p in (reg, catalog, cache)]
            def run(args):
                return json.loads(subprocess.check_output(args, text=True))
            packet = run(cmd)
            self.assertIn('Registration No.', packet['evidence']['excerpt'])
            self.assertEqual('22.1', packet['candidates'][0]['minorVersion'])
            self.assertIn('description', str(packet['candidates'][0]['reasons']))
            self.assertEqual(before, [p.read_bytes() for p in (reg, catalog, cache)])
            self.assertEqual([], run(cmd[:-1] + ['absent'])['candidates'])
            cache.unlink()
            self.assertEqual('missing', run(cmd)['evidence']['state'])
            self.assertNotEqual(0, subprocess.run(cmd[:2] + [url+'2'] + cmd[3:], capture_output=True).returncode)
