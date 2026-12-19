import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from integration import progress


class Checkpoint(unittest.TestCase):
    def test_inventory(self):
        sources, marks = progress.load()
        self.assertEqual(set(sources), set(marks))

    def test_ranges(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(progress, 'ROOT', Path(temp) / 'notes' / '..'):
            # Exercise paths with an unresolved component, like Windows temp aliases.
            root = Path(temp)
            (root / 'notes').mkdir()
            (root / 'notes/test.md').write_text('Test record')
            revision = '1' * 64
            (root / 'inventory.json').write_text(json.dumps({
                'trial': {'revision': revision, 'paths': ['a', 'b', 'c']}}))
            header = '\t'.join(progress.HEADER) + '\n'
            row = f'trial\t{revision}\t1\t2\tread\tnotes/test.md\n'
            log = root / 'reviews.tsv'
            log.write_text(header + row)
            self.assertEqual(progress.load()[1]['trial'], ['read', 'read', 'open'])
            for bad in [row + row, row.replace(revision, '2' * 64), row.replace('test.md', 'absent.md'),
                        row.replace('1\t2\tread', '1\t4\tread'), row.replace('read', 'done')]:
                log.write_text(header + bad)
                with self.assertRaises(ValueError):
                    progress.load()

    def test_batch_prefers_related_paths_and_skips_decided_ranges(self):
        sources = {'trial': {'paths': ['intro', 'case', 'CASE2', 'off', 'x', 'end']}}
        marks = {'trial': ['open', 'read', 'open', 'excluded', 'blocked', 'open']}
        self.assertEqual(progress.batch(sources, marks, 'trial', 2, ['case', 'end']),
                         [(3, 'CASE2'), (6, 'end')])
        self.assertEqual(progress.batch(sources, marks, 'trial', 5, ['case']),
                         [(3, 'CASE2'), (1, 'intro'), (6, 'end')])
        self.assertEqual(progress.batch(sources, marks, 'trial', 1, []), [(1, 'intro')])
