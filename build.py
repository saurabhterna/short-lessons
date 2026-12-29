"""Generate GitHub Pages and per-lesson GitHub notes. Run with Python 3.9+."""
from html import escape as esc
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
items = json.loads((root/'lessons.json').read_text())
repo = 'https://github.com/saurabhterna/short-lessons'
site = 'https://saurabhterna.github.io/short-lessons/'
icons = {
 'bookmark':'<path d="M6 3h12a1 1 0 0 1 1 1v17l-7-5-7 5V4a1 1 0 0 1 1-1Z"/>',
 'time':'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
 'search':'<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16 16 5 5"/>',
 'play':'<path fill="currentColor" stroke="none" d="M5 4q0-2.4 2-1l14 8q1.5 1 0 2L7 21q-2 1.4-2-1Z"/>',
 'right':'<path d="M4 12h16m-7-7 7 7-7 7"/>',
 'back':'<path d="M20 12H4m7-7-7 7 7 7"/>',
 'down':'<path d="m6 9 6 6 6-6"/>',
 'outside':'<path d="M5 19 19 5M6 5h13v13"/>',
 'filter':'<path d="M3 7h6m4 0h8M3 17h10m4 0h4"/><circle cx="11" cy="7" r="2"/><circle cx="15" cy="17" r="2"/>',
 'book':'<path d="M3 5q5-2 9 1 4-3 9-1v15q-5-2-9 1-4-3-9-1ZM12 6v15"/>',
 'grid':'<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z"/>',
 'copy':'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 5V3H4v13h1"/>',
 'github':'<path fill="currentColor" stroke="none" d="M12 1a11 11 0 0 0-3.48 21.44c.55.1.75-.24.75-.53v-2.05c-3.06.66-3.7-1.3-3.7-1.3-.5-1.27-1.22-1.6-1.22-1.6-1-.69.08-.67.08-.67 1.1.08 1.68 1.14 1.68 1.14.98 1.68 2.57 1.2 3.2.92.1-.71.39-1.2.7-1.47-2.44-.28-5-1.22-5-5.44 0-1.2.42-2.18 1.13-2.95-.11-.28-.49-1.4.11-2.91 0 0 .92-.3 3.03 1.12a10.5 10.5 0 0 1 5.5 0c2.1-1.42 3.02-1.12 3.02-1.12.6 1.51.22 2.63.11 2.91a4.23 4.23 0 0 1 1.14 2.95c0 4.23-2.57 5.16-5.02 5.43.4.34.75 1.01.75 2.05v2.99c0 .29.2.64.76.53A11 11 0 0 0 12 1Z"/>'
}

words = {
 'en':dict(switch='English version', watch='Watch on YouTube', captions='English captions', chapters='Chapters on YouTube', quiz='Quick check', more='Read more', next='Next lesson'),
 'mr':dict(switch='मराठीमध्ये पाहा', watch='YouTube वर पाहा', captions='मराठी कॅप्शन्स', chapters='YouTube वरील भाग', quiz='एक प्रश्न', more='अधिक माहिती', next='पुढचा धडा'),
 'hi':dict(switch='हिंदी में देखें', watch='YouTube पर देखें', captions='हिंदी कैप्शन', chapters='YouTube पर अलग-अलग हिस्से', quiz='एक सवाल', more='और जानकारी', next='अगला पाठ'),
}

def icon(name):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" class="i {name}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'

def lang(row):
    return row.get('lang','en')

def following(n):
    """The next lesson in the same language, but never the same story again."""
    d=items[n]
    rest=[i for i in items[n+1:]+items[:n] if i['id']!=d.get('other')]
    return next((i for i in rest if lang(i)==lang(d)), rest[0])

def clock(seconds):
    return f'{seconds//60}:{seconds%60:02}'

def youtube(row, start=0):
    url = 'https://www.youtube.com/watch?v=' + row['youtube']
    return url + (f'&t={start}s' if start else '')

def save(row):
    return f'<button class="save" type="button" data-save="{row["id"]}" aria-label="Save lesson" aria-pressed="false" title="Save lesson">{icon("bookmark")}</button>'

def page(content, row=None):
    base = '../../' if row else './'
    title = esc(row['title']+' | ') if row else ''
    desc = esc(row['summary']) if row else 'Learn cloud and AI security with Dr. Saurabh Patil. Short videos, real-life examples and practical questions.'
    image = site+'lessons/'+(row or items[0])['id']+'/poster.jpg'
    language = lang(row or {})
    return f'''<!doctype html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}Short Lessons by Dr. Saurabh Patil</title>
<meta name="description" content="{desc}"><meta property="og:image" content="{image}">
<meta name="theme-color" content="#104844"><link rel="icon" href="{base}assets/mark.svg">
<link rel="stylesheet" href="{base}assets/site.css?v=4"><script defer src="{base}assets/site.js?v=4"></script></head>
<body data-lessons="{' '.join(i['id'] for i in items)}"><a class="skip" href="#content">Skip to content</a>
<header><div class="wrap nav"><a class="brand" href="{base}"><img src="{base}assets/mark.svg" width="42" height="42" alt="">Short Lessons</a>
<span class="author">by Dr. Saurabh Patil</span>
<nav aria-label="Main"><a id="all" href="{base}">{icon('grid')}Library</a>
<a id="saved" href="{base if row else ''}#saved">{icon('bookmark')}Saved<span id="count" hidden></span></a>
<a class="github-link" href="{repo}" aria-label="GitHub repository">{icon('github')}<span>GitHub</span>{icon('outside')}</a></nav>
</div></header><main class="wrap" id="content">{content}</main>
<footer class="wrap"><span>© Dr. Saurabh Patil</span><a href="{repo}">View on GitHub {icon('outside')}</a></footer>
<div role="status" id="toast"></div></body></html>
'''

def card(d):
    uid=d['id']
    art=d.get('art',uid)
    tag = f' lang="{lang(d)}"' if lang(d) != 'en' else ''
    return f'''<article class="card" data-id="{uid}" data-topic="{esc(d['topic'])}" data-search="{esc(d['hook']+' '+d['summary']+' '+d.get('keywords',''))}">
<a href="lessons/{uid}/"><div class="art"><img src="assets/{art}.svg" alt=""><span class="duration">{icon('play')}{clock(d['seconds'])}</span></div>
<div class="copy"{tag}><span class="label">{esc(d['product'])}</span><h3>{esc(d['title'])}</h3><p>{esc(d['summary'])}</p></div></a>{save(d)}</article>'''

def library():
    d=items[0]
    topics=''.join(f'<option>{esc(t)}</option>' for t in sorted(set(i['topic'] for i in items)))
    return page(f'''
<section class="hero">
<div class="hero-text"><div class="label">Featured lesson</div>
<h1>{d.get('headline',esc(d['title']))}</h1>
<p>{esc(d['summary'])}</p>
<div class="watch"><a class="primary" href="lessons/{d['id']}/">{icon('book')}Open lesson</a><span>{icon('time')}{clock(d['seconds'])}</span></div></div>
<img alt="" src="assets/{d.get('feature',d['id'])}.svg"></section>
<section aria-labelledby="listTitle"><div class="tools"><h2 id="listTitle">All lessons</h2><span id="total" aria-live="polite">{len(items)}</span>
<div class="filters"><label class="search">{icon('search')}<input id="q" type="search" aria-label="Search lessons" placeholder="Search lessons…"></label>
<label class="topic">{icon('filter')}<select id="topic" aria-label="Filter by topic"><option value="">All topics</option>{topics}</select>{icon('down')}</label></div></div>
<div class="grid">{''.join(card(i) for i in items[1:]+items[:1])}</div>
<div id="none" hidden><p></p><button class="secondary">Show all lessons</button></div></section>''')

def detail(d,after):
    wide=' wide' if d.get('wide') else ''
    steps=''.join(f'<li><div><h3>{esc(k)}</h3><p>{esc(v)}</p></div></li>' for k,v in d['steps'])
    refs=''.join(f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(title)} {icon("outside")}</a>' for title,url in d['refs'])
    chapters=''.join(f'<a href="{esc(youtube(d,s))}" target="_blank" rel="noopener"><span>{clock(s)}</span>{esc(label)} {icon("outside")}</a>' for s,label in d['chapters'])
    answers=''.join(f'<button type="button" data-choice="{n}">{esc(a)}</button>' for n,a in enumerate(d['answers']))
    watch=esc(youtube(d))
    say=words[lang(d)]
    other=d.get('other')
    switch=''
    if other:
        pair=next(i for i in items if i['id']==other and i.get('other')==d['id'])
        switch=f'<a class="language" href="../{other}/" hreflang="{lang(pair)}">{words[lang(pair)]["switch"]}</a>'
    return page(f'''
<div class="subnav"><a href="../../">{icon('back')} All lessons</a><button id="share">{icon('copy')} Copy link</button>{save(d)}</div>
<article class="detail{wide}">
<div class="intro"><span class="label">{esc(d['product'])} &nbsp; · &nbsp; {clock(d['seconds'])}</span>{switch}<h1>{esc(d['title'])}</h1><p>{esc(d['hook'])}</p></div>
<aside><a class="watch-cover" href="{watch}" target="_blank" rel="noopener" aria-label="Watch {esc(d['title'])} on YouTube">
<img src="poster.jpg" alt=""><span>{icon('play')} {say['watch']} {icon('outside')}</span></a>
<details open><summary>{say['chapters']}</summary>{chapters}</details>
<div class="media-links"><a download="{d['id']}.vtt" href="captions.vtt">{say['captions']}</a></div></aside>
<div class="notes"><ol>{steps}</ol>
<section class="quiz" data-answer="{d['correct']}"><span class="label">{icon('book')}{say['quiz']}</span><h2>{esc(d['question'])}</h2>{answers}<div aria-live="polite"><p hidden><strong></strong> {esc(d['why'])}</p></div></section>
<section class="refs"><h2>{say['more']}</h2>{refs}</section>
<a class="next" href="../{after['id']}/"><div><span class="label">{say['next']}</span><h3>{esc(after['title'])}</h3></div>{icon('right')}</a></div></article>''',d)

def markdown(d):
    notes='\n'.join(f'{n}. **{k}** — {v}' for n,(k,v) in enumerate(d['steps'],1))
    refs=' · '.join(f'[{k}]({v})' for k,v in d['refs'])
    return f"""# {d['title']}
{d['product']} · [Watch on YouTube · {clock(d['seconds'])}]({youtube(d)}) · [Lesson and chapters]({site}lessons/{d['id']}/) · [Captions](captions.vtt)

> {d['hook']}

{notes}

### Quick check
{d['question']}

<details><summary>Show answer</summary>

{d['answers'][d['correct']]}. {d['why']}

</details>

### Read more
{refs}

[All lessons](../../README.md)
"""

for path in root.rglob('*'):
    if path.suffix.lower() in {'.mp4', '.mov', '.webm'} and path.is_file():
        raise ValueError(f'Keep video files outside this repository and use YouTube instead: {path}')
assert len(items)==len(set(d['youtube'] for d in items))
assert len(items)==len(set(d['id'] for d in items))
for i,d in enumerate(items):
    assert re.fullmatch('[a-z0-9-]+',d['id'])
    folder=root/'lessons'/d['id']
    if not re.fullmatch('[a-zA-Z0-9_-]{11}', d.get('youtube','')):
        raise ValueError(f"Missing or invalid YouTube ID for {d['id']}")
    for asset in ['captions.vtt','poster.jpg']:
        assert (folder/asset).is_file(), (folder,asset)
    assert (root/'assets'/(d.get('art',d['id'])+'.svg')).is_file()
    times=[t for t,_ in d['chapters']]
    assert times == sorted(set(times)) and times[0]==0 and times[-1]<d['seconds']
    (folder/'index.html').write_text(detail(d,following(i)))
    (folder/'README.md').write_text(markdown(d))
(root/'index.html').write_text(library())
table='\n'.join(f"| [{d['product']}]({site}lessons/{d['id']}/) | {d['title']} | [{clock(d['seconds'])}]({youtube(d)}) | [Notes](lessons/{d['id']}/README.md) |" for d in items)
(root/'README.md').write_text(f"""# Short Lessons · Dr. Saurabh Patil

[**Open the video library →**]({site})

Cloud and AI security through everyday situations. Watch on YouTube, jump to a chapter or test your understanding.

| Lesson | Question | YouTube | Read |
|---|---|---|---|
{table}

[How to add a lesson](CONTRIBUTING.md)
""")
