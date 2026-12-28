"""Rebuild docs/index.html after editing README.md.
Run with uv run build_portfolio.py. The output is a static site.
"""
# /// script
# dependencies = ["markdown-it-py==4.4.0", "beautifulsoup4==4.15.0"]
# ///
from pathlib import Path
import re
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

source = Path('README.md').read_text()
render = MarkdownIt('commonmark', {'html': True}).enable('table').render
def slug(s):
    return re.sub('[^a-z0-9 -]', '', s.lower()).replace(' ', '-')

def cards(content, tag='h3'):
    sections = re.split(f'(?=<{tag}>)', content)
    return sections[0] + '<div class="cards">' + ''.join(
        '<article>'+s+'</article>' for s in sections[1:])+'</div>'

intro, *sections = source.split('\n## ')
intro = BeautifulSoup(render(intro), 'html.parser')
intro.h1.string = intro.h1.get_text().replace(' 👋', '')
paragraphs = intro.find_all('p')
top = '<header><div>' + str(intro.h1) + str(paragraphs[0]) + '<div class="actions"><a href="https://umairmoinuddin.github.io/applied-ai-evaluation-platform/">Try the routing lab ↗</a><a href="https://github.com/umairmoinuddin/applied-ai-evaluation-platform">Evaluation framework ↗</a></div></div><div>'  + ''.join(map(str, paragraphs[1:4])) + '</div></header>'
out = []
for idx, section in enumerate(sections):
    title, body = section.split('\n', 1)
    content = render(body)
    if idx in (0, 5):
        content = cards(content)
    if idx == 1:
        part, rest = content.split('<h3>How I make decisions visible</h3>')
        content = cards(part, 'p') + '<h3>How I make decisions visible</h3>' + rest
    if idx in (3, 4, 6):
        soup = BeautifulSoup(content, 'html.parser')
        for table in list(soup.find_all('table')):
            if not table.find('img'):
                continue
            grid = soup.new_tag('div')
            grid['class'] = 'cards'
            if idx == 4:
                for td in table.find_all('td'):
                    td.name = 'article'
                    td.attrs = {}
                    grid.append(td.extract())
            else:
                rows = [tr.find_all(['th','td']) for tr in table.find_all('tr')]
                for column in zip(*rows):
                    item = soup.new_tag('article')
                    for j, cell in enumerate(column):
                        cell.name = 'h3' if j == 0 else 'p'
                        item.append(cell.extract())
                    grid.append(item)
            table.replace_with(grid)
        if idx == 6:
            soup.find_all('div')[0].insert(0, BeautifulSoup('<article><h3>Feature steering</h3>'+str(soup.p.extract())+'</article>', 'html.parser'))
        content = str(soup)
    out.append(f'<section id="{slug(title)}"><h2>{title}</h2>{content}</section>')
assert len(sections) == 7
labels = ['Enterprise AI','Leadership','Access controls','Demos','Healthcare','Engineering','Research']
navigation = ''.join(f'<a href="#{slug(sec.splitlines()[0])}">{label}</a>' for label,sec in zip(labels,sections))
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Umair Moinuddin · Applied AI Architecture</title><link rel="stylesheet" href="portfolio.css?v=dark1"></head>
<body><nav><a href="https://github.com/umairmoinuddin">UM / GitHub</a>{navigation}<a href="https://www.linkedin.com/in/moinuddinumair/">LinkedIn ↗</a></nav>
{top}<main>{''.join(out)}</main><footer><a href="https://github.com/umairmoinuddin">GitHub profile</a> · <a href="#top">Back to top ↑</a></footer></body></html>"""
page = page.replace('<body>', '<body id="top">')
assert page.count('<img ') == 21
Path('docs/index.html').write_text(page)
