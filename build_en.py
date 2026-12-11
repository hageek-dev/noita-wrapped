"""index.html 을 고친 뒤 실행하면 영문판 en/index.html 을 다시 만든다.  python build_en.py"""
import os

here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
pairs = [
    ('<html lang="ko">', '<html lang="en">'),
    ('content="노이타 세이브 폴더를 연결하면 올해의 런을 정산해 주는 비공식 팬메이드 페이지"',
     'content="Connect your Noita save folder and get a Wrapped-style recap of your year: deaths, causes, god runs. Unofficial fan project, runs entirely in your browser."'),
]
for old, new in pairs:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
os.makedirs(os.path.join(here, 'en'), exist_ok=True)
open(os.path.join(here, 'en', 'index.html'), 'w', encoding='utf-8', newline='\n').write(s)
print('en/index.html written')
