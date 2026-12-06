"""Build a compact discovery index from maintainer-curated opportunity records."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
records = root / 'sources' / 'opportunities'
entries = []
seen = set()
for path in sorted(records.glob('*.json')):
    record = json.loads(path.read_text(encoding='utf-8'))
    identifier = record.get('id')
    if not isinstance(identifier, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', identifier):
        raise ValueError(f'{path}: id must be a lowercase hyphenated slug')
    if path.stem != identifier or identifier in seen:
        raise ValueError(f'{path}: file name must match a unique id')
    seen.add(identifier)
    entries.append({
        'id': identifier,
        'path': f'opportunities/{path.name}',
        'name': record.get('name', ''),
        'organization': record.get('organization', ''),
        'kind': record.get('kind', 'other'),
        'disciplines': record.get('disciplines', []),
        'work_types': record.get('work_types', []),
        'research_needs': record.get('research_needs', []),
        'stages': record.get('stages', []),
        'status': record.get('status', 'unknown'),
    })
index = {'version': 1, 'opportunities': entries}
(root / 'sources' / 'index.json').write_text(json.dumps(index, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'Indexed {len(entries)} opportunities')
