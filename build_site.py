"""Rebuild the static bilingual homepage after editing content.json. Python 3, no dependencies."""
import json
import re
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent
c = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
display_name = c['name'] + (' (' + c['chinese_name'] + ')' if c.get('chinese_name') else '')
name_markup = e(c['name']) + (' <span class="chinese-name" lang="zh-CN">(' + e(c['chinese_name']) + ')</span>' if c.get('chinese_name') else '')

def t(en, zh=None):
    if isinstance(en, dict):
        en, zh = en['en'], en['zh']
    return f'<span class="lang-en" lang="en">{e(en)}</span><span class="lang-zh" lang="zh-CN">{e(zh)}</span>'

def link(url, label):
    return f'<a href="{e(url, quote=True)}" target="_blank" rel="noopener noreferrer">{label} <span aria-hidden="true">↗</span></a>'

scholar_link = link(c['scholar'], 'Google Scholar') if c.get('scholar') else ''

labels = {'Paper': ('Paper', '论文'), 'Code': ('Code', '代码'), 'Project': ('Project page', '项目主页')}
status = {'accepted': ('Accepted', '已录用'), 'published': ('Published', '已发表'), 'review': ('Under review', '投稿中'), 'submitted': ('Submitted', '已投稿')}
papers = []
review_count = sum(p['status'] in ('review', 'submitted') for p in c['publications'])
def publication_sort_key(paper):
    # Peer-reviewed work precedes active submissions; newest year comes first.
    priority = {'accepted': 0, 'published': 1, 'review': 2, 'submitted': 3}
    state = paper['status']
    year = re.search(r'\b(?:19|20)\d{2}\b', paper['venue'])
    group = 0 if state in ('accepted', 'published') else 1
    return group, -int(year.group()) if year else 0, priority[state]

for p in sorted(c['publications'], key=publication_sort_key):
    authors = []
    for name in p['authors']:
        author = e(name)
        if name == c['name']:
            author = '<strong>' + author + '</strong>'
        if name in p['equal']:
            author += '<sup>*</sup>'
        profile = p.get('author_profiles', {}).get(name)
        if profile:
            author = f'<a href="{e(profile, quote=True)}" target="_blank" rel="noopener noreferrer">{author}</a>'
        authors.append(author)
    author_line = '<p class="authors">' + ', '.join(authors) + '</p>' if authors else ''
    links = ''.join(link(x['url'], t(*labels[x['label']])) for x in p['links'])
    image = p.get('figure', 'assets/papers/' + p['id'] + '.webp')
    figure_alt = p.get('figure_label', {}).get('en', 'Figure') + ' from ' + p['title']
    figure_caption = '<figcaption class="figure-caption">' + t(p['figure_label']) + '</figcaption>' if p.get('figure_label') else ''
    group = 'review' if p['status'] in ('review', 'submitted') else 'published'
    ranking = f'<span class="paper-ranking">{e(p["ranking"])}</span>' if p.get('ranking') else ''
    contribution = '<span class="status contribution">' + t(p['contribution']) + '</span>' if p.get('contribution') else ''
    papers.append(f'''<li class="publication" id="{p['id']}" data-status="{group}">
      <div class="paper-copy"><div class="paper-meta"><span class="venue">{e(p['venue'])}</span>{ranking}<span class="status {p['status']}">{t(*status[p['status']])}</span>{contribution}</div>
      <h3>{e(p['title'])}</h3>{author_line}<p class="paper-summary">{t(p['summary'])}</p><div class="paper-links">{links}</div></div>
      <figure class="paper-figure"><a class="figure-link" href="{image}" data-figure data-title="{e(p['title'], quote=True)}" aria-label="Enlarge figure: {e(p['title'], quote=True)}"><img src="{image}" alt="{e(figure_alt, quote=True)}" loading="lazy" decoding="async"><span class="enlarge" aria-hidden="true">↗</span></a>{figure_caption}</figure></li>''')

projects = []
for p in c['projects']:
    tags = ''.join(f'<span>{e(tag)}</span>' for tag in p['tags'])
    projects.append(f'''<article class="project"><div class="project-meta"><h3>{t(p['organization'])}</h3><p>{t(p['dates'])}</p></div><div class="project-copy"><p class="project-role">{t(p['role'])}</p><h4>{t(p['title'])}</h4><p>{t(p['description'])}</p><div class="project-tags">{tags}</div></div></article>''')
education_rows = []
for p in c['education']:
    advisor = '<p class="education-advisor">' + t(p['advisor']) + '</p>' if p.get('advisor') else ''
    education_rows.append(f'<li><span class="timeline-date">{t(p["dates"], p["dates_zh"])}</span><div><h3>{t(p["school"])}</h3><p>{t(p["degree"])}</p>{advisor}</div></li>')
education = ''.join(education_rows)
awards = ''.join('<li><span class="award-mark" aria-hidden="true">◇</span>' + t(a) + '</li>' for a in c['awards'])
interests = ''.join('<span>' + t(a) + '</span>' for a in c['interests'])
schema = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': c['name'], 'alternateName': c.get('chinese_name', c['name']), 'url': 'https://jianglifan-zju.github.io/', 'email': c['email'], 'jobTitle': 'Ph.D. Student', 'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'Zhejiang University'}, 'sameAs': [c['github']] + ([c['scholar']] if c.get('scholar') else [])}, ensure_ascii=False).replace('</', '<\\/')

html = f'''<!doctype html>
<html lang="en" data-title-en="{e(display_name, quote=True)} | Zhejiang University" data-title-zh="{e(display_name, quote=True)} | 浙江大学"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(display_name)} | Zhejiang University</title><meta name="description" content="Lifan Jiang (姜利范), Ph.D. student at Zhejiang University. Research in diffusion models, world models, and controllable image and video generation.">
<meta name="theme-color" content="#ffffff"><link rel="canonical" href="https://jianglifan-zju.github.io/">
<meta property="og:title" content="{e(display_name, quote=True)} | Zhejiang University"><meta property="og:type" content="website"><meta property="og:url" content="https://jianglifan-zju.github.io/"><meta property="og:image" content="https://jianglifan-zju.github.io/assets/portrait.jpg"><meta property="og:description" content="Diffusion models, world models, and controllable image & video generation.">
<link rel="icon" href="assets/zju-emblem.png?v=1" type="image/png"><link rel="apple-touch-icon" href="assets/zju-emblem.png"><link rel="stylesheet" href="styles.css"><script src="main.js" defer></script><script type="application/ld+json">{schema}</script></head>
<body><a class="skip-link" href="#main">{t('Skip to content', '跳到正文')}</a>
<header class="site-header"><div class="container header-inner"><a class="brand" href="#about"><img class="brand-emblem" src="assets/zju-emblem.png" width="38" height="38" alt="Zhejiang University"><span>{name_markup}</span></a><div class="header-controls"><nav aria-label="Main navigation"><a href="#about">{t('About', '简介')}</a><a href="#publications">{t('Publications', '论文')}</a><a href="#projects">{t('Projects', '项目')}</a><a href="#education">{t('Education', '教育')}</a><a href="#honors">{t('Honors', '荣誉')}</a></nav><div class="language-switch" aria-label="Language"><button type="button" data-language="en" aria-pressed="true">EN</button><span aria-hidden="true">/</span><button type="button" data-language="zh" aria-pressed="false">中文</button></div></div></div></header>
<main id="main" class="container"><section class="hero" id="about" aria-labelledby="name-heading"><div class="hero-copy"><p class="eyebrow">{t('Research in generative visual intelligence', '生成式视觉智能研究')}</p><h1 id="name-heading">{name_markup}</h1><a class="hero-email" href="mailto:{e(c['email'])}">{e(c['email'])}</a><div class="university-affiliation"><a href="https://www.zju.edu.cn/" target="_blank" rel="noopener noreferrer" aria-label="Zhejiang University"><img class="affiliation-emblem" src="assets/zju-emblem.png" width="60" height="60" alt="Zhejiang University"></a><div><p class="position">{t(c['role'])}</p><p class="affiliation">{t(c['affiliation'])}</p></div></div><p class="biography">{t(c['bio'])}</p><p class="biography">{t(c['research'])}</p><div class="interests">{interests}</div><div class="hero-links">{scholar_link}{link(c['github'], 'GitHub')}<a href="mailto:{e(c['email'])}">{t('Get in touch', '邮件联系')} <span aria-hidden="true">↗</span></a></div></div><figure class="portrait-panel"><img class="portrait" src="{e(c['portrait'])}" alt="Portrait of Lifan Jiang" fetchpriority="high" decoding="async"><figcaption>{t('Hangzhou, China', '中国 · 杭州')}</figcaption></figure></section>
<section class="section" id="publications" aria-labelledby="publications-heading"><div class="section-heading"><h2 id="publications-heading">{t('Publications', '论文')}</h2><span class="section-note">{t('Selected research', '代表性研究')}</span></div><div class="paper-toolbar"><div class="paper-filters" role="group" aria-label="Publication status"><button type="button" data-filter="all" aria-pressed="true">{t('All', '全部')} <span>{len(papers)}</span></button><button type="button" data-filter="published" aria-pressed="false">{t('Published / Accepted', '已发表 / 已录用')} <span>{len(papers) - review_count}</span></button><button type="button" data-filter="review" aria-pressed="false">{t('Under review', '投稿中')} <span>{review_count}</span></button></div><label class="paper-search"><span aria-hidden="true">⌕</span><input type="search" id="paper-search" placeholder="Search papers" aria-label="Search papers"></label></div><p class="author-note">{t('* Equal contribution', '* 表示共同第一作者')}</p><ol class="publication-list">{''.join(papers)}</ol><p class="empty-state" hidden role="status">{t('No papers match your search.', '没有匹配的论文。')}</p></section>
<section class="section" id="projects" aria-labelledby="projects-heading"><div class="section-heading"><h2 id="projects-heading">{t('Projects & Experience', '项目与经历')}</h2><span class="section-note">{t('From research to systems', '从研究到系统实现')}</span></div>{''.join(projects)}</section>
<section class="section" id="education" aria-labelledby="education-heading"><div class="section-heading"><h2 id="education-heading">{t('Education', '教育经历')}</h2></div><ul class="timeline">{education}</ul></section>
<section class="section honors-section" id="honors" aria-labelledby="honors-heading"><div class="section-heading"><h2 id="honors-heading">{t('Honors & Awards', '荣誉与奖励')}</h2></div><ul class="awards">{awards}</ul></section>
</main><footer class="site-footer container"><div><span>© 2026 {e(display_name)}</span><span>{t('Zhejiang University', '浙江大学')}</span></div><div><span>{t('Updated ' + c['updated']['en'], '更新于 ' + c['updated']['zh'])}</span><a href="#about">{t('Back to top ↑', '返回顶部 ↑')}</a></div></footer>
<dialog class="figure-dialog" aria-labelledby="figure-title"><div class="dialog-header"><p id="figure-title"></p><button type="button" class="close-dialog" aria-label="Close figure">×</button></div><img alt=""><p class="dialog-note">{t('Figure from the original paper', '截图来自论文原图')}</p></dialog>
</body></html>'''
(ROOT / 'index.html').write_text(html, encoding='utf-8')
print('Built index.html with', len(papers), 'papers.')
