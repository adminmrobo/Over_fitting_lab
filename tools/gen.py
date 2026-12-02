#!/usr/bin/env python3
"""gen.py — 시리즈의 모든 교육용 숫자를 만든다.  python3 tools/gen.py
원자료(EzTechExplains 「Overfitting, Underfitting & Cross-Validation」)와 같은 합성 데이터:
120개, NumPy seed 17, y = 3 + 2x − 0.7x² + 잡음(표준편차 1.6).
결과는 assets/data.js(브라우저용)와 tools/ds.json(검산용)에 쓴다."""
import json, warnings
import numpy as np
from sklearn.model_selection import train_test_split, KFold, StratifiedKFold, GroupKFold, TimeSeriesSplit, cross_val_score, GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.metrics import mean_squared_error as mse
warnings.filterwarnings('ignore')
R = lambda v, k=3: float(round(float(v), k))
L = lambda a, k=3: [R(v, k) for v in a]

def truth(x): return 3 + 2 * x - 0.7 * x ** 2
rng = np.random.default_rng(17)
X = np.linspace(-3, 3, 120).reshape(-1, 1)
y = truth(X[:, 0]) + rng.normal(0, 1.6, len(X))
tr, te = train_test_split(np.arange(120), test_size=.25, random_state=17)
GX = np.linspace(-3.2, 3.2, 129).reshape(-1, 1)          # 곡선을 그릴 점

def poly(d, alpha=None):
    """d차 다항식. alpha가 없으면 정규화 없음. 12차까지 계산이 흔들리지 않게 크기를 맞춘다(StandardScaler)."""
    est = LinearRegression() if alpha is None else Ridge(alpha=alpha)
    return make_pipeline(PolynomialFeatures(d, include_bias=False), StandardScaler(), est)

out = {}
# ── 공부 시간 표(원자료 2쪽) ──
out['study'] = {'x': list(range(1, 11)), 'y': [45, 50, 58, 65, 72, 78, 85, 91, 95, 98]}
s = np.array(out['study']['y']); h = np.arange(1, 11)
b1 = ((h - h.mean()) * (s - s.mean())).sum() / ((h - h.mean()) ** 2).sum(); b0 = s.mean() - b1 * h.mean()
out['study_fit'] = {'b0': R(b0, 4), 'b1': R(b1, 4), 'pred5': R(b0 + 5 * b1, 2), 'mse': R(((s - (b0 + b1 * h)) ** 2).mean(), 3)}
# 새로 온 학생 4명(교육용 예시 값): 표의 흐름을 따르되 조금씩 빗나가게 정함
out['study_new'] = {'x': [2.5, 5.5, 8.5, 10.5], 'y': [55, 74, 92, 99]}

# ── 합성 데이터 ──
out['syn'] = {'x': L(X[:, 0], 5), 'y': L(y, 5), 'tr': [int(i) for i in tr], 'te': [int(i) for i in te], 'gx': L(GX[:, 0], 4), 'truth': L(truth(GX[:, 0]), 4)}

# ── 차수 1~12: 훈련/처음 보는 데이터 오차 + 곡선 ──
deg = []
for d in range(1, 13):
    m = poly(d).fit(X[tr], y[tr])
    deg.append({'d': d, 'tr': R(mse(y[tr], m.predict(X[tr]))), 'te': R(mse(y[te], m.predict(X[te]))), 'curve': L(m.predict(GX), 3)})
out['deg'] = deg
# 원자료 9쪽 표의 계산법 그대로(크기 맞춤 없음)도 기록 — 12차에서만 값이 흔들린다
raw = {}
for d in [1, 2, 5, 12]:
    m = make_pipeline(PolynomialFeatures(d, include_bias=False), LinearRegression()).fit(X[tr], y[tr])
    raw[d] = (R(mse(y[tr], m.predict(X[tr]))), R(mse(y[te], m.predict(X[te]))))
out['deg_raw'] = raw
# 평균만 맞히는 모델(기준선)
out['base'] = {'tr': R(((y[tr] - y[tr].mean()) ** 2).mean()), 'te': R(((y[te] - y[tr].mean()) ** 2).mean()), 'mean': R(y[tr].mean())}

# ── 편향과 분산: 같은 규칙으로 훈련 데이터 30개를 30번 새로 뽑아 맞춘다 ──
rb = np.random.default_rng(5); bv = {}
xs = np.linspace(-3, 3, 30).reshape(-1, 1); x0 = np.array([[2.5]])
GB = np.linspace(-3, 3, 61).reshape(-1, 1)
for d in [1, 2, 12]:
    curves, p0 = [], []
    for k in range(30):
        yy = truth(xs[:, 0]) + rb.normal(0, 1.6, 30)
        m = poly(d, 1e-6 if d == 12 else None).fit(xs, yy)
        curves.append(L(m.predict(GB), 2)); p0.append(m.predict(x0)[0])
    p0 = np.array(p0)
    bias2 = (p0.mean() - truth(2.5)) ** 2; var = p0.var()
    # 구간 전체 평균
    C = np.array(curves); bias2_all = ((C.mean(0) - truth(GB[:, 0])) ** 2).mean(); var_all = C.var(0).mean()
    bv[d] = {'curves': curves, 'bias2': R(bias2, 2), 'var': R(var, 2), 'bias2_all': R(bias2_all, 2), 'var_all': R(var_all, 2), 'p0': L(p0, 2)}
rb2 = np.random.default_rng(5)  # 같은 씨앗 → 같은 표본 (가로축용)
out['bv'] = {'gx': L(GB[:, 0], 3), 'truth': L(truth(GB[:, 0]), 3), 'x0': 2.5, 't0': R(truth(2.5), 3), 'noise': R(1.6 ** 2, 2), 'by': bv}

# ── 모아: 시험 데이터(30개)로 설정을 고르면 ──
fresh_x = np.random.default_rng(99).uniform(-3, 3, 20000).reshape(-1, 1)
fresh_y = truth(fresh_x[:, 0]) + np.random.default_rng(100).normal(0, 1.6, 20000)
cands = []
for d in range(1, 13):
    for a in [1e-4, 1e-2, 1, 10, 100]:
        m = poly(d, a).fit(X[tr], y[tr])
        cands.append({'d': d, 'a': a, 'test': R(mse(y[te], m.predict(X[te]))), 'fresh': R(mse(fresh_y, m.predict(fresh_x)))})
order = np.random.default_rng(3).permutation(len(cands))
out['moa'] = [cands[i] for i in order]
out['noise_var'] = 2.56

# ── 검증 곡선: 훈련 90개를 60(훈련) / 30(검증)으로. 12차 + 릿지 세기 ──
tr2, va2 = train_test_split(tr, test_size=30, random_state=4)
out['tv'] = {'tr': [int(i) for i in tr2], 'va': [int(i) for i in va2]}
alphas = [float(v) for v in np.round(10 ** np.arange(-4, 3.01, 0.25), 6)]
rv = []
for a in alphas:
    m = poly(12, a).fit(X[tr2], y[tr2])
    w = m[-1].coef_
    rv.append({'a': a, 'tr': R(mse(y[tr2], m.predict(X[tr2]))), 'va': R(mse(y[va2], m.predict(X[va2]))), 'te': R(mse(y[te], m.predict(X[te]))),
               'curve': L(m.predict(GX), 3), 'wmax': R(np.abs(w).max(), 2)})
out['ridge'] = rv
best = min(rv, key=lambda r: r['va'])
out['ridge_best'] = {'a': best['a'], 'va': best['va'], 'te': best['te']}
out['ridge3'] = [next(r for r in rv if abs(r['a'] - a) < 1e-9) for a in [0.01, 1.0, 100.0]]

# ── 라쏘: 12차, 남는 계수 개수 ──
la = []
for a in [float(v) for v in np.round(10 ** np.arange(-3, 0.51, 0.25), 6)]:
    m = make_pipeline(PolynomialFeatures(12, include_bias=False), StandardScaler(), Lasso(alpha=a, max_iter=200000, tol=1e-7)).fit(X[tr2], y[tr2])
    w = m[-1].coef_
    la.append({'a': a, 'nz': int((np.abs(w) > 1e-8).sum()), 'w': L(w, 3), 'tr': R(mse(y[tr2], m.predict(X[tr2]))), 'va': R(mse(y[va2], m.predict(X[va2]))), 'curve': L(m.predict(GX), 3)})
out['lasso'] = la

# ── 학습 곡선: 훈련 개수를 늘리며(20번 뽑아 평균), 검증 30개로 잰다 ──
lc = {}
rl = np.random.default_rng(11)
sizes = [8, 12, 16, 20, 30, 40, 50, 60]
for d in [2, 12]:
    rows = []
    for n in sizes:
        a_tr, a_va = [], []
        for k in range(50):
            sub = rl.choice(tr2, n, replace=False)
            m = poly(d, 1e-6).fit(X[sub], y[sub])
            a_tr.append(mse(y[sub], m.predict(X[sub]))); a_va.append(min(mse(y[va2], m.predict(X[va2])), 1e4))
        rows.append({'n': n, 'tr': R(np.median(a_tr)), 'va': R(np.median(a_va))})
    lc[d] = rows
out['lc'] = lc

# ── 하루: 한 번 나눈 결과는 운 — 나누는 방법 50가지 ──
luck = []
for sd in range(50):
    a, b = train_test_split(np.arange(120), test_size=.25, random_state=sd)
    row = {'s': sd}
    for d in [1, 2, 5, 12]:
        m = poly(d).fit(X[a], y[a]); row[str(d)] = R(mse(y[b], m.predict(X[b])))
    luck.append(row)
out['luck'] = luck

# ── K겹 교차검증 (원자료 26쪽과 같은 설정: 크기 맞춤 없이 Ridge(alpha=1)) ──
kf = KFold(5, shuffle=True, random_state=17)
folds = [[int(i) for i in v] for _, v in kf.split(X)]
out['folds'] = folds
cv = {}
for d in [1, 2, 5]:
    m = make_pipeline(PolynomialFeatures(d, include_bias=False), Ridge(alpha=1))
    sc = -cross_val_score(m, X, y, cv=kf, scoring='neg_mean_squared_error')
    cv[d] = {'folds': L(sc), 'mean': R(sc.mean()), 'sd': R(sc.std())}
out['cv'] = cv

# ── 층화: 50개 중 양성 10개(파일 끝에 몰려 있음), 5겹 ──
yc = np.array([0] * 40 + [1] * 10)
plain = [int(yc[v].sum()) for _, v in KFold(5).split(yc)]
shuf = [int(yc[v].sum()) for _, v in KFold(5, shuffle=True, random_state=1).split(yc)]
strat = [int(yc[v].sum()) for _, v in StratifiedKFold(5).split(np.zeros(50), yc)]
small = [int(np.array([0] * 8 + [1] * 2)[v].sum()) for _, v in StratifiedKFold(2).split(np.zeros(10), [0] * 8 + [1] * 2)]
def assign(spl):
    a = [0] * 50
    for k, (_, v) in enumerate(spl):
        for i in v: a[int(i)] = k
    return a
out['strat'] = {'plain': plain, 'shuf': shuf, 'strat': strat, 'small': small,
                'a_plain': assign(KFold(5).split(yc)), 'a_shuf': assign(KFold(5, shuffle=True, random_state=1).split(yc)), 'a_strat': assign(StratifiedKFold(5).split(np.zeros(50), yc))}

# ── 그룹: 학생 12명 × 기록 3개 / 시간: 24개월 ──
groups = np.repeat(np.arange(12), 3)
kfg = KFold(4, shuffle=True, random_state=2)
both = []
for a, b in kfg.split(groups):
    both.append(len(set(groups[a]) & set(groups[b])))
gk = [[int(i) for i in v] for _, v in GroupKFold(4).split(groups, groups=groups)]
gboth = [len(set(groups[np.setdiff1d(np.arange(36), v)]) & set(groups[v])) for v in gk]
kfold_va = [[int(i) for i in v] for _, v in kfg.split(groups)]
ts = [{'tr': [int(a[0]), int(a[-1])], 'va': [int(b[0]), int(b[-1])]} for a, b in TimeSeriesSplit(4).split(np.arange(24))]
out['group'] = {'kfold_both': both, 'kfold_va': kfold_va, 'gkf_va': gk, 'gkf_both': gboth, 'ts': ts}

# ── 정보 새기: 아무 관계 없는 단서 500개 중 10개를 "미리" 고르면 ──
rn = np.random.default_rng(2026)
Xn = rn.normal(size=(50, 500)); yn = rn.normal(size=50)
leak = {}
for k in [5, 10, 20]:
    sel = SelectKBest(f_regression, k=k).fit(Xn, yn)   # 전체 50행의 정답을 보고 고름(새는 방법)
    kfn = KFold(5, shuffle=True, random_state=0)
    s_leak = -cross_val_score(LinearRegression(), sel.transform(Xn), yn, cv=kfn, scoring='neg_mean_squared_error')
    s_ok = -cross_val_score(make_pipeline(SelectKBest(f_regression, k=k), LinearRegression()), Xn, yn, cv=kfn, scoring='neg_mean_squared_error')
    leak[k] = {'leak': L(s_leak), 'ok': L(s_ok), 'leak_mean': R(s_leak.mean()), 'ok_mean': R(s_ok.mean())}
base_n = -cross_val_score(make_pipeline(SelectKBest(f_regression, k=1), LinearRegression()), Xn[:, :0 + 1], yn, cv=KFold(5, shuffle=True, random_state=0), scoring='neg_mean_squared_error')
# 기준선: 평균만 맞히기(각 겹의 훈련 평균)
bn = []
for a, b in KFold(5, shuffle=True, random_state=0).split(Xn):
    bn.append(((yn[b] - yn[a].mean()) ** 2).mean())
out['leak'] = leak; out['leak_base'] = R(np.mean(bn)); out['leak_base_folds'] = L(bn)
# 크기 맞추기를 나누기 전에 한 경우(원자료 18쪽) — 이 데이터에서는 차이가 작다
m_in = make_pipeline(PolynomialFeatures(12, include_bias=False), StandardScaler(), Ridge(alpha=0.1))
s_in = -cross_val_score(m_in, X, y, cv=kf, scoring='neg_mean_squared_error')
Xs = StandardScaler().fit_transform(PolynomialFeatures(12, include_bias=False).fit_transform(X))
s_out = -cross_val_score(Ridge(alpha=0.1), Xs, y, cv=kf, scoring='neg_mean_squared_error')
out['scale_leak'] = {'inside': R(s_in.mean()), 'outside': R(s_out.mean())}

# ── 그리드 탐색: 차수 {2,5,12} × 릿지 세기 {0.01,0.1,1,10,100}, 훈련 90개로 5겹 ──
gs = GridSearchCV(make_pipeline(PolynomialFeatures(include_bias=False), StandardScaler(), Ridge()),
                  {'polynomialfeatures__degree': [2, 5, 12], 'ridge__alpha': [0.01, 0.1, 1, 10, 100]},
                  cv=KFold(5, shuffle=True, random_state=17), scoring='neg_mean_squared_error').fit(X[tr], y[tr])
cr = gs.cv_results_
out['grid'] = {'rows': [{'d': int(p['polynomialfeatures__degree']), 'a': p['ridge__alpha'], 'neg': R(s)} for p, s in zip(cr['params'], cr['mean_test_score'])],
               'best': {'d': int(gs.best_params_['polynomialfeatures__degree']), 'a': gs.best_params_['ridge__alpha'], 'neg': R(gs.best_score_)},
               'test': R(mse(y[te], gs.predict(X[te]))), 'fits': len(cr['params']) * 5}

json.dump(out, open('tools/ds.json', 'w'), ensure_ascii=False)
open('assets/data.js', 'w').write('/* data.js — tools/gen.py가 만든 교육용 숫자 (고치지 말고 gen.py를 다시 실행) */\nwindow.DS=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
# ── 요약 출력 ──
print('study', out['study_fit'])
print('deg', [(r['d'], r['tr'], r['te']) for r in deg])
print('deg_raw', raw); print('base', out['base'])
print('bv', {d: (v['bias2'], v['var'], v['bias2_all'], v['var_all']) for d, v in bv.items()})
bestm = min(out['moa'], key=lambda c: c['test']); print('moa best', bestm, 'min fresh', min(c['fresh'] for c in out['moa']))
print('ridge best', out['ridge_best'], [(r['a'], r['tr'], r['va']) for r in out['ridge3']])
print('lasso', [(r['a'], r['nz'], r['va']) for r in la])
print('lc', lc)
l2 = [r['2'] for r in luck]; print('luck2 min/max', min(l2), max(l2), 'deg5 beats deg2', sum(r['5'] < r['2'] for r in luck), 'deg12 beats 2', sum(r['12'] < r['2'] for r in luck))
print('cv', cv); print('strat', out['strat']); print('group', both, gboth, ts)
print('leak', {k: (v['leak_mean'], v['ok_mean']) for k, v in leak.items()}, 'base', out['leak_base'], out['scale_leak'])
print('grid best', out['grid']['best'], out['grid']['test'], out['grid']['fits'])
print('size', len(open('assets/data.js').read()))
