from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
template = (ROOT / 'template.html').read_text(encoding='utf-8')
data_text = (ROOT / 'data' / 'entries.json').read_text(encoding='utf-8')
# validate JSON
json.loads(data_text)
html = template.replace('__DATA_JSON__', data_text)
(ROOT / 'index.html').write_text(html, encoding='utf-8')
print('built', ROOT / 'index.html', len(html), 'chars')
