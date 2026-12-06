import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from build_site import run as check_build
from guide_content import ARTICLES
from specimens import run as check_specimens


class Links(HTMLParser):
 def __init__(self,path):
  super().__init__()
  self.path=path

 def handle_starttag(self,tag,attrs):
  for key,value in attrs:
   assert key!='style' and not key.startswith('on'),f'Inline {key} in {self.path} is blocked by the CSP'
   if key not in ('href','src','poster') or not value: continue
   parsed=urlsplit(value)
   if parsed.scheme or parsed.netloc or not parsed.path: continue
   path=Path('site')/parsed.path.lstrip('/') if parsed.path.startswith('/') else self.path.parent/parsed.path
   assert path.exists(),f'Missing asset in {self.path}: {value}'


def check_legacy_redirects():
 rules = {}
 for raw in Path('site/_redirects').read_text().splitlines():
  line = raw.partition('#')[0].strip()
  if not line: continue
  source, target, status = line.split()
  assert source not in rules, f'Duplicate redirect: {source}'
  rules[source] = (target, status)
 for lang in ('zh-Hans', 'zh-Hant'):
  source = '/' + lang.replace('-', '_') + '/*'
  target, status = rules[source]
  assert (target, status) == (f'/{lang}/:splat', '301'), source
  for page in ('support.html', 'privacy.html'):
   destination = Path('site') / target.lstrip('/').replace(':splat', page)
   assert destination.is_file(), f'Missing redirect destination: {destination}'


check_legacy_redirects()
check_build(check=True)
check_specimens(check=True)
needed=json.loads(Path('scripts/font_glyphs.json').read_text())
covered=json.loads(Path('scripts/font_coverage.json').read_text())
for key,chars in needed.items():
 assert Path(f'site/assets/fonts/{key}.woff2').exists(),key
 pool=set(covered[key])|(set(covered['serif-sc']) if key=='serif-tc' else set())
 missing=''.join(sorted(set(chars)-pool))
 assert not missing,f'{key} subset lacks {missing}; run scripts/fonts.py'
assert 'SIL OPEN FONT LICENSE Version 1.1' in Path('site/assets/fonts/OFL.txt').read_text()
for path in Path('site').rglob('*.html'):
 text=path.read_text(); Links(path).feed(text)
 assert '<title>' in text and 'name="viewport"' in text,path
 assert not re.search(r'<script(?![^>]*\ssrc=)[^>]*>',text),f'Inline script in {path} is blocked by the CSP'
for lang in ['en','zh-Hans','zh-Hant','ja']:
 text=Path(f'site/{lang}/privacy.html').read_text()
 assert 'RevenueCat' in text and 'Slack' in text
for lang in ['en','zh-Hans','zh-Hant','ja']:
 text=Path(f'site/{lang}/index.html').read_text()
 film_lang = "en" if lang == "ja" else lang
 video = f'/assets/motion/openccman-2.4-{lang}'
 assert f'src="{video}.mp4"' in text and f'poster="{video}.jpg"' in text,lang
 assert 'preload="none"' in text and 'autoplay' not in text,lang
 assert Path(f'site{video}.mp4').stat().st_size<25*1024*1024,lang
 assert len(re.findall(r'href="https://youtu\.be/[\w-]{11}"',text))==1 and '<iframe' not in text,lang
 assert 'data-proof' in text and '/assets/specimens.js' in text,lang
 changelog=Path(f'site/{lang}/changelog.html').read_text()
 release24=changelog.split('aria-labelledby="version-24"',1)[1].split('</section>',1)[0]
 assert f'src="{video}.mp4"' in release24 and f'poster="{video}.jpg"' in release24,lang
 assert 'preload="none"' in release24 and '<iframe' not in release24,lang
 assert 'aria-describedby="version-24-film-note"' in release24 and 'id="version-24-film-note"' in release24,lang
 assert re.findall(r'href="https://youtu\.be/[\w-]{11}"',release24)==re.findall(r'href="https://youtu\.be/[\w-]{11}"',text),lang
 assert f'/assets/motion/openccman-2.2-{film_lang}.mp4' in changelog and 'autoplay' not in changelog,lang
 assert Path(f'site/assets/motion/openccman-2.2-{film_lang}.mp4').stat().st_size<25*1024*1024,lang
 assert '2.0' in changelog and '2.1' in changelog and 'https://github.com/gewill/OpenCCman/blob/' in changelog,lang
 assert f'/{lang}/changelog.html' in text,lang
 assert f'/{lang}/guides/' in text,lang
 for slug in ARTICLES:
  guide=Path(f'site/{lang}/guides/{slug}.html').read_text()
  assert len(re.findall(r'<h1[ >]',guide))==1 and 'rel="canonical"' in guide,slug
  assert all(f'hreflang="{other}"' in guide for other in ['en','zh-Hans','zh-Hant','ja']),slug
sitemap=ElementTree.parse('site/sitemap.xml').getroot()
urls={entry.text for entry in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
assert len(urls)==4*(6+len(ARTICLES)),len(urls)
for lang in ['en','zh-Hans','zh-Hant','ja']:
 assert f'https://openccman.gewill.org/{lang}/guides/' in urls
 for slug in ARTICLES:
  assert f'https://openccman.gewill.org/{lang}/guides/{slug}' in urls
assert all(not url.endswith('.html') for url in urls),urls
# Vertical card tool (#17): page, script and the unicode-range font slices it links.
manifest=json.loads(Path('scripts/vertical_fonts.json').read_text())
for lang in ['en','zh-Hans','zh-Hant','ja']:
 text=Path(f'site/{lang}/vertical-card.html').read_text()
 assert 'data-vertical' in text and '/assets/vertical.js' in text,lang
 assert f'https://openccman.gewill.org/{lang}/vertical-card' in urls,lang
 assert f'/{lang}/vertical-card.html' in Path(f'site/{lang}/index.html').read_text(),lang
for key,face in manifest.items():
 css=Path(f'site/assets/vertical/{key}.css').read_text()
 files=re.findall(r'url\("([^"]+)"\)',css)
 assert len(files)==face['slices']==len(list(Path(f'site/assets/vertical/{key}').glob('*.woff2'))),key
 assert all(Path(f'site/assets/vertical/{name}').exists() for name in files),key
 assert css.count(f'font-family:"{face["family"]}"')==face['slices'],key
 assert all(name in Path('site/assets/vertical.js').read_text() for name in (key,face['family'])),key
print('PASS: generated pages, CSP-safe markup, local links, font coverage, four-language guides, privacy, changelogs, preview videos and the vertical card tool')
