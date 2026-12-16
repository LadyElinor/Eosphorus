"""Read-only progress report. Run from any directory with Python 3.11+."""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = ['repository', 'revision', 'first', 'last', 'status', 'record']


def load():
    sources = json.loads((ROOT / 'inventory.json').read_text(encoding='utf-8'))
    marked = {}
    for repo, source in sources.items():
        paths = source['paths']
        if not paths or len(paths) != len(set(paths)) or not re.fullmatch('[0-9a-f]{40}([0-9a-f]{24})?', source['revision']):
            raise ValueError(f'Invalid manifest for {repo}')
        marked[repo] = ['open'] * len(paths)
    with (ROOT / 'reviews.tsv').open(encoding='utf-8', newline='') as stream:
        rows = csv.reader(stream, delimiter='\t')
        if next(rows, []) != HEADER:
            raise ValueError('Unexpected review header')
        for line, row in enumerate(rows, 2):
            repo, revision, start, end, status, record = row
            first, last = int(start), int(end)
            note = (ROOT / record).resolve()
            if (repo not in sources or sources[repo]['revision'] != revision
                    or status not in {'read', 'excluded', 'blocked'}
                    or not 1 <= first <= last <= len(marked[repo])
                    or not note.is_relative_to(ROOT / 'notes') or note.suffix != '.md'
                    or not note.is_file() or not note.read_text(encoding='utf-8').strip()):
                raise ValueError(f'Invalid review or missing note on line {line}')
            for i in range(first - 1, last):
                if marked[repo][i] != 'open':
                    raise ValueError(f'Overlapping reviews on line {line}')
                marked[repo][i] = status
    return sources, marked


def main():
    sources, marked = load()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', choices=sources)
    parser.add_argument('--limit', type=int, default=4)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('Choose at least one file')
    counts = [s for marks in marked.values() for s in marks]
    print(len(sources), 'source snapshots,', len(counts), 'paths')
    print(' | '.join(f'{s} {counts.count(s)}' for s in ('read', 'excluded', 'blocked', 'open')))
    for name in ([args.repo] if args.repo else sources):
        marks = marked[name]
        if 'open' not in marks:
            continue
        start = marks.index('open')
        source = sources[name]
        print('Next', name, source['revision'])
        for i in range(start, min(start + args.limit, len(marks))):
            if marks[i] != 'open':
                break
            print(i + 1, source['paths'][i])
        return
    print('No open paths in selection. Check blockers, notes, other sources and revisions separately.')


if __name__ == '__main__':
    main()
