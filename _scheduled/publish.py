"""Publish one scheduled blog post onto main.

Run from the root of a checkout of main, with origin/scheduled-posts fetched:
    python3 publish.py <slug>
It copies blog/<slug>/ from the scheduled-posts branch, adds the post card at the top of
blog/index.html and adds the URL to sitemap.xml. It changes nothing if the post is already live.
"""
import subprocess, sys, os, re

slug = sys.argv[1]
branch = 'origin/scheduled-posts'

def show(path):
    return subprocess.run(['git', 'show', f'{branch}:{path}'], check=True, capture_output=True, text=True).stdout

if os.path.exists(f'blog/{slug}/index.html'):
    print(f'ALREADY LIVE: blog/{slug}/ exists on main, nothing to do')
    sys.exit(0)

os.makedirs(f'blog/{slug}', exist_ok=True)
with open(f'blog/{slug}/index.html', 'w') as f:
    f.write(show(f'blog/{slug}/index.html'))

card = show(f'_scheduled/{slug}.card.html')
date = show(f'_scheduled/{slug}.date').strip()

marker = '<!-- New posts go at the top of this list. -->\n'
idx = open('blog/index.html').read()
assert marker in idx, 'card marker missing in blog/index.html'
idx = idx.replace(marker, marker + card, 1)
open('blog/index.html', 'w').write(idx)

sm = open('sitemap.xml').read()
url = f'https://stageplotapp.com/blog/{slug}/'
if url not in sm:
    sm = sm.replace('</urlset>', f'  <url><loc>{url}</loc><lastmod>{date}</lastmod></url>\n</urlset>')
sm = re.sub(r'(<loc>https://stageplotapp.com/blog/</loc><lastmod>)[^<]*', r'\g<1>' + date, sm)
open('sitemap.xml', 'w').write(sm)
print(f'PUBLISHED {slug} ({date})')
