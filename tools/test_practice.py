#!/usr/bin/env python3
"""test_practice.py — 실전 연습장 미션 9개를 정답 조작으로 흉내 내 판정이 바뀌는지 확인.  python3 tools/test_practice.py"""
import os
from playwright.sync_api import sync_playwright
root=os.path.abspath('.')
def setv(pg,id,v): pg.evaluate(f"(()=>{{const e=document.getElementById('{id}');e.value='{v}';e.dispatchEvent(new Event('input'))}})()")
def done(pg,sc): return pg.evaluate(f"window.__PR.{sc}.ms.map(m=>!!m.done)")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1280,'height':900});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+root+'/practice/index.html#school');pg.wait_for_timeout(1000)
    print('초기 상태(조작 전) 통과 없음:',done(pg,'school'))
    # 함정: 학생 25명, 12차, 벌점 거의 0
    setv(pg,'sc1-s1',25);setv(pg,'sc1-s3',12);setv(pg,'sc1-s4',-4)
    # 미션1: 작은 n에서 격자 최저 설정으로
    g=pg.evaluate("(()=>{const G=window.__PR.school.grid;const b=G.reduce((a,r)=>r.va<a.va?r:a);return [b.d,Math.round(Math.log10(b.a))]})()");setv(pg,'sc1-s3',g[0]);setv(pg,'sc1-s4',g[1])
    setv(pg,'sc1-s1',160);g=pg.evaluate("(()=>{const G=window.__PR.school.grid;const b=G.reduce((a,r)=>r.va<a.va?r:a);return [b.d,Math.round(Math.log10(b.a))]})()");setv(pg,'sc1-s3',g[0]);setv(pg,'sc1-s4',g[1])
    print('학원',done(pg,'school'))
    pg.click('button[data-t=bakery]');pg.wait_for_timeout(300)
    setv(pg,'sc2-s1',1.5);setv(pg,'sc2-s2',7)   # 무작위 → 함정
    pg.click('#sc2-b2');setv(pg,'sc2-s2',7)       # 시간 순서, 추세 1.5
    setv(pg,'sc2-s1',0);setv(pg,'sc2-s2',14)      # 추세 0
    print('빵집',done(pg,'bakery'),pg.evaluate("[window.__PR.bakery.st.est,window.__PR.bakery.st.real]"))
    pg.click('button[data-t=walk]');pg.wait_for_timeout(300)
    setv(pg,'sc3-s2',3)                            # 기록 단위 k=3 → 함정
    pg.click('#sc3-b2');setv(pg,'sc3-s2',3);k=pg.evaluate("window.__PR.walk.st.bestK");setv(pg,'sc3-s2',k)
    print('걷기',done(pg,'walk'),pg.evaluate("[window.__PR.walk.st.est,window.__PR.walk.st.real,window.__PR.walk.st.bestK]"))
    print('오류',errs);b.close()
