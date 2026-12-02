#!/usr/bin/env python3
"""verify_numbers.py — 페이지에 적은 숫자를 tools/ds.json(=scikit-learn 계산)과 원자료 값에 대조한다.  python3 tools/verify_numbers.py"""
import json, re, glob
d = json.load(open('tools/ds.json'))
ok = 0; bad = []
def chk(name, got, want, tol=0.0015):
    global ok
    if abs(got - want) <= tol: ok += 1
    else: bad.append((name, got, want))
# 원자료 손계산
chk('평균 737/10', sum(d['study']['y']) / 10, 73.7)
chk('MSE 3.75', (4 + 1 + 9 + 1) / 4, 3.75)
chk('5시간 예측 70.6', d['study_fit']['pred5'], 70.6)
chk('기울기 6.2', d['study_fit']['b1'], 6.2); chk('최소 MSE 2.88', d['study_fit']['mse'], 2.88)
chk('세 오차 MSE', (1 + 4 + 9) / 3, 4.667, 0.001); chk('편향-분산 9', 4 + 3 + 2, 9)
chk('150의 20%', 150 * 0.2, 30); chk('120/5', 120 / 5, 24); chk('80/4', 80 / 4, 20); chk('neg MSE 평균', -(-2 - 3 - 4) / 3, 3)
chk('4×5', 4 * 5, 20); chk('그리드 75', d['grid']['fits'], 75)
# 원자료 9·25쪽 표(크기 맞춤 넣으면 같음)
src9 = {1: (6.506, 6.024), 2: (2.915, 2.653), 5: (2.787, 2.725), 12: (2.615, 2.937)}
for k, (a, b) in src9.items():
    r = d['deg'][k - 1]; chk(f'{k}차 훈련', r['tr'], a); chk(f'{k}차 처음 보는', r['te'], b)
chk('3차 처음 보는 2.604', d['deg'][2]['te'], 2.604)
chk('원자료 25쪽 코드 그대로 12차', d['deg_raw']['12'][1], 2.840)
chk('기준선 훈련', d['base']['tr'], 21.146); chk('기준선 처음', d['base']['te'], 17.648)
# 원자료 26쪽 표
for k, (m, s) in {1: (6.595, 1.992), 2: (2.984, 1.025), 5: (3.014, 0.981)}.items():
    chk(f'CV {k} 평균', d['cv'][str(k)]['mean'], m); chk(f'CV {k} SD', d['cv'][str(k)]['sd'], s)
# 편향·분산
for k, (b2, v) in {'1': (4.19, 0.40), '2': (0.0, 0.28), '12': (0.20, 1.39)}.items():
    chk(f'편향² {k}', d['bv']['by'][k]['bias2'], b2, 0.006); chk(f'분산 {k}', d['bv']['by'][k]['var'], v, 0.006)
# 모아
M = d['moa']
for k, (t, f) in {1: (2.712, 2.755), 20: (2.604, 2.692), 60: (2.458, 2.578)}.items():
    c = min(M[:k], key=lambda r: r['test']); chk(f'모아 {k}번 보고', c['test'], t); chk(f'모아 {k}번 실제', c['fresh'], f)
chk('잡음 바닥 아래 후보 1개', sum(r['test'] < 2.56 for r in M), 1)
# 릿지
for a, (tr, va) in {0.01: (2.833, 5.994), 1.0: (3.140, 2.119), 100.0: (7.282, 4.722)}.items():
    r = next(r for r in d['ridge'] if abs(r['a'] - a) < 1e-9); chk(f'릿지 {a} 훈련', r['tr'], tr); chk(f'릿지 {a} 검증', r['va'], va)
chk('릿지 최적 α', d['ridge_best']['a'], 3.162278, 1e-5); chk('릿지 최적 검증', d['ridge_best']['va'], 2.054); chk('릿지 시험 한 번', d['ridge_best']['te'], 3.091)
# 라쏘
for a, (nz, va) in {0.001: (8, 6.466), 0.177828: (4, 2.002), 1.0: (2, 5.209), 3.162278: (1, 21.701)}.items():
    r = next(r for r in d['lasso'] if abs(r['a'] - a) < 1e-5); chk(f'라쏘 {a} 개수', r['nz'], nz); chk(f'라쏘 {a} 검증', r['va'], va)
# 학습 곡선
L2 = {r['n']: r for r in d['lc']['2']}; L12 = {r['n']: r for r in d['lc']['12']}
chk('LC2 n8 훈련', L2[8]['tr'], 1.988); chk('LC2 n8 검증', L2[8]['va'], 3.198); chk('LC2 n60', L2[60]['tr'], 3.380); chk('LC2 n60 검증', L2[60]['va'], 2.005)
chk('LC12 n8 훈련', L12[8]['tr'], 0.004); chk('LC12 n8 검증', L12[8]['va'], 8333.663, 0.01); chk('LC12 n60 검증', L12[60]['va'], 23.788)
# 나누기 50가지
l2 = [r['2'] for r in d['luck']]
chk('흔들림 최저', min(l2), 1.273); chk('흔들림 최고', max(l2), 5.410); chk('흔들림 평균', sum(l2) / 50, 2.931, 0.001)
chk('흔들림 SD', (sum((v - sum(l2) / 50) ** 2 for v in l2) / 50) ** 0.5, 0.723, 0.001)
chk('5차 승 17', sum(r['5'] < r['2'] for r in d['luck']), 17); chk('12차 승 7', sum(r['12'] < r['2'] for r in d['luck']), 7)
chk('씨앗 13 = 1.273', d['luck'][13]['2'], 1.273); chk('씨앗 17 = 원자료', d['luck'][17]['2'], 2.653)
# 층화·그룹
assert d['strat']['plain'] == [0, 0, 0, 0, 10] and d['strat']['shuf'] == [3, 2, 2, 2, 1] and d['strat']['strat'] == [2] * 5 and d['strat']['small'] == [1, 1]; ok += 4
assert d['group']['kfold_both'] == [6, 9, 7, 7] and d['group']['gkf_both'] == [0] * 4; ok += 2
# 새기
chk('새기 10개', d['leak']['10']['leak_mean'], 0.432); chk('올바른 10개', d['leak']['10']['ok_mean'], 1.566); chk('기준선', d['leak_base'], 0.930)
chk('새기 5개', d['leak']['5']['leak_mean'], 0.732); chk('올바른 5개', d['leak']['5']['ok_mean'], 1.591); chk('새기 20개', d['leak']['20']['leak_mean'], 0.467); chk('올바른 20개', d['leak']['20']['ok_mean'], 1.718)
chk('크기 맞춤 안', d['scale_leak']['inside'], 3.003); chk('크기 맞춤 밖', d['scale_leak']['outside'], 3.006)
# 그리드
chk('그리드 최적', -d['grid']['best']['neg'], 3.113); chk('그리드 시험', d['grid']['test'], 2.613)
assert d['grid']['best']['d'] == 2 and d['grid']['best']['a'] == 1; ok += 1
print(f'통과 {ok}개, 실패 {len(bad)}개')
for b in bad: print('  실패:', b)
