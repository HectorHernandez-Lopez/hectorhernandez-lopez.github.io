"""Check local portfolio links, fragments, metadata, and project coverage."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json

ROOT = Path(__file__).resolve().parents[1]
errors = []
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set(); self.links = []; self.h1 = 0; self.has_title = False; self.description = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids: errors.append(f'Duplicate id: {a["id"]}')
            self.ids.add(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'title': self.has_title = True
        if tag == 'meta' and a.get('name') == 'description': self.description = bool(a.get('content'))
        for key in ['href', 'src']:
            if a.get(key): self.links.append(a[key])

pages = {}
for file in ROOT.rglob('*.html'):
    page = Page(); page.feed(file.read_text(encoding='utf-8')); pages[file.resolve()] = page
    if page.h1 != 1: errors.append(f'{file.name}: expected one h1, got {page.h1}')
    if not page.has_title or not page.description: errors.append(f'{file.name}: missing title or description')
for file, page in pages.items():
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc: continue
        target = (file.parent / unquote(url.path)).resolve() if url.path else file
        if not target.is_relative_to(ROOT.resolve()): errors.append(f'Escaping link: {link}'); continue
        if not target.exists(): errors.append(f'{file.name}: missing {link}'); continue
        if url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f'{file.name}: missing fragment {link}')
projects = json.loads((ROOT/'content/projects.json').read_text(encoding='utf-8'))
if len(projects) != 9: errors.append('Expected 9 project summaries')
for item in projects:
    for suffix in ['html', 'md']:
        if not (ROOT/'projects'/f"{item['slug']}.{suffix}").is_file(): errors.append('Missing project '+item['slug'])
pdf = ROOT/'resume/Hector_Hernandez-Lopez_Resume.pdf'
if not pdf.exists() or pdf.read_bytes()[:5] != b'%PDF-': errors.append('Resume PDF missing or invalid')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages; all local files and fragments resolve; {len(projects)} project pairs; PDF present.')
