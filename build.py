#!/usr/bin/env python3
# items.json → index.html 을 만든다. 상품을 추가하면 items.json 맨 위에 한 개를 넣고 `python3 build.py`.
import json, html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open('items.json', encoding='utf-8'))
E = lambda s: html.escape(s, quote=True)
# 게시한 편만 보인다. 'no'는 게시 순서 번호이고, 아직 안 올린 편은 'no'를 비워 둔다(2026-12-15).
items = sorted((i for i in D['items'] if i['no']), key=lambda i: int(i['no']), reverse=True)

def card(it):
    return (f'<a class="card" href="{E(it["link"])}" target="_blank" rel="noopener sponsored nofollow">'
            f'<img src="{E(it["img"])}" width="480" height="480" loading="lazy" alt="{E(it["alt"])}">'
            f'<span class="ct">{E(it["no"])}. {E(it["title"])}</span>'
            f'<span class="cp">{E(it["price"])}</span></a>')

def row(it):
    key = f'{int(it["no"])} {it["no"]} {it["title"]} {it["name"]} {it["key"]} {" ".join(it["tags"])}'
    return (f'<li data-key="{E(key)}"><a class="item" href="{E(it["link"])}" target="_blank" rel="noopener sponsored nofollow">'
            f'<img class="thumb" src="{E(it["img"])}" width="88" height="88" loading="lazy" alt="{E(it["alt"])}">'
            f'<div class="body"><span class="num">{E(it["no"])}</span><p class="title">{E(it["name"])}</p>'
            f'<p class="desc">{E(it["desc"])}</p>'
            f'<p class="price">{E(it["price"])} <small>{E(it["price_note"])}</small></p></div>'
            f'<span class="go">보러 가기</span></a></li>')

def shelf(sid, title, its):
    return (f'<section class="shelf" id="s-{sid}"><div class="sh"><h2>{E(title)}</h2>'
            f'<button type="button" class="more" aria-expanded="false" aria-controls="r-{sid}">펼쳐보기</button></div>'
            f'<div class="row" id="r-{sid}">' + ''.join(card(i) for i in its) + '</div></section>')

shelves = shelf('all', '릴스 번호순 (최신이 위)', items)
for s in D['sections']:
    its = [i for i in items if s['tag'] in i['tags']]
    if its: shelves += shelf(s['id'], s['title'], its)

page = open('template.html', encoding='utf-8').read()
page = page.replace('{{SHELVES}}', shelves).replace('{{ROWS}}', ''.join(row(i) for i in items))
page = page.replace('{{OG}}', items[0]['img'])
open('index.html', 'w', encoding='utf-8').write(page)
print('index.html 만듦:', len(items), '개')
