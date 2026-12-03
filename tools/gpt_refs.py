#!/usr/bin/env python3
"""gpt_refs.py — GPT 이미지 요청용 참고 그림을 만든다(구도·데이터 모양 참고, 그림체는 따라 하지 않음).
python3 tools/gpt_refs.py  → docs/gpt_request/ref/"""
import json, os, warnings
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error as mse
warnings.filterwarnings('ignore')
OUT = 'docs/gpt_request/ref'; os.makedirs(OUT, exist_ok=True)
d = json.load(open('tools/ds.json')); S = d['syn']
X = np.array(S['x']); Y = np.array(S['y']); tr = S['tr']; te = S['te']
BLUE, RED, YEL, PUR, GRN = '#3d7bd9', '#e0533d', '#e8b730', '#7b4fd6', '#22a45d'
def save(fig, name):
    fig.savefig(f'{OUT}/{name}.png', dpi=110, bbox_inches='tight', facecolor='white'); plt.close(fig); print(name)
# 1. 데이터 나누기
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(X[tr], Y[tr], c=BLUE, s=22, label='TRAIN 90'); ax.scatter(X[te], Y[te], c=RED, marker='^', s=30, label='TEST 30 (sealed)')
ax.plot(S['gx'], S['truth'], '--', c=GRN, label='true rule'); ax.legend(); ax.set_title('120 points, seed 17: train 90 / test 30'); save(fig, 'data_split')
# 2. 2차 대 12차
fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, k, c in [(axs[0], 1, 'degree 2: train 2.915 / test 2.653'), (axs[1], 11, 'degree 12: train 2.615 / test 2.937')]:
    ax.scatter(X[tr], Y[tr], c=BLUE, s=14); ax.scatter(X[te], Y[te], c=RED, marker='^', s=20); ax.plot(S['gx'], d['deg'][k]['curve'], c=PUR, lw=3); ax.set_title(c); ax.set_ylim(-15, 10)
save(fig, 'deg2_vs_deg12')
# 3. 차수에 따른 두 오차(U자)
fig, ax = plt.subplots(figsize=(7, 4)); ds = [r['d'] for r in d['deg']]
ax.plot(ds, [r['tr'] for r in d['deg']], 'o-', c=BLUE, label='train MSE'); ax.plot(ds, [r['te'] for r in d['deg']], 's--', c=RED, label='unseen MSE'); ax.axhline(2.56, c=GRN, ls=':', label='noise floor 2.56')
ax.set_xlabel('polynomial degree'); ax.legend(); save(fig, 'error_vs_degree')
# 4. 5겹
fig, ax = plt.subplots(figsize=(8, 3.5)); ax.axis('off')
for k in range(5):
    for j in range(5): ax.add_patch(plt.Rectangle((j * 1.05, 4 - k), 1, 0.8, fc=('#fff4d6' if j == k else '#dbe7fb'), ec='#333'))
    ax.text(5.4, 4 - k + 0.3, f"fold MSE {d['cv']['2']['folds'][k]:.2f}", fontsize=10)
ax.set_xlim(0, 7.2); ax.set_ylim(-0.2, 5); ax.set_title('5-fold CV: yellow = validation block, mean 2.984 +/- 1.025'); save(fig, 'kfold_strip')
# 5. 3D: 단서 두 개(숙제 시간 x, 수업 시간 z) → 점수 y, 매끈한 면 대 주름진 면
r = np.random.default_rng(7); n = 60
x1 = r.uniform(-3, 3, n); x2 = r.uniform(-3, 3, n); f = lambda a, b: 3 + 1.5 * a - 0.5 * a ** 2 + 0.8 * b; yy = f(x1, x2) + r.normal(0, 1.6, n)
va = r.uniform(-3, 3, (25, 2)); yv = f(va[:, 0], va[:, 1]) + r.normal(0, 1.6, 25)
g = np.linspace(-3, 3, 40); GA, GB = np.meshgrid(g, g); P = np.c_[x1, x2]
def fit(deg, a):
    m = make_pipeline(PolynomialFeatures(deg), StandardScaler(), Ridge(alpha=a)).fit(P, yy); return m.predict(np.c_[GA.ravel(), GB.ravel()]).reshape(GA.shape), m
for name, deg, a, ttl in [('3d_smooth', 2, 1.0, 'degree 2 surface (smooth)'), ('3d_overfit', 7, 0.1, 'degree 7 surface (wrinkled, overfit)')]:
    Z, m = fit(deg, a); Z = np.clip(Z, -14, 18)
    trm = mse(yy, m.predict(P)); vam = mse(yv, m.predict(va))
    fig = plt.figure(figsize=(7, 5.5)); ax = fig.add_subplot(projection='3d')
    ax.plot_surface(GA, GB, Z, cmap='Purples', alpha=0.55, linewidth=0); ax.scatter(x1, x2, yy, c=BLUE, s=16, depthshade=False); ax.scatter(va[:, 0], va[:, 1], yv, c=YEL, edgecolors='k', s=26, depthshade=False)
    ax.set_xlabel('homework x'); ax.set_ylabel('class z'); ax.set_zlabel('score y'); ax.set_zlim(-14, 18); ax.set_title(f'{ttl}\ntrain MSE {trm:.2f} / validation {vam:.2f}'); ax.view_init(24, -58)
    save(fig, name)
# 6. 3D 검증 지형: 차수 × 릿지 세기 → 검증 MSE
trv, vav = d['tv']['tr'], d['tv']['va']; degs = np.arange(1, 13); las = np.arange(-4, 2.01, 0.5); Zl = np.zeros((len(las), len(degs)))
for i, la in enumerate(las):
    for j, dg in enumerate(degs):
        m = make_pipeline(PolynomialFeatures(int(dg), include_bias=False), StandardScaler(), Ridge(alpha=10 ** la)).fit(X[trv].reshape(-1, 1), Y[trv])
        Zl[i, j] = min(mse(Y[vav], m.predict(X[vav].reshape(-1, 1))), 12)
fig = plt.figure(figsize=(7.5, 5.5)); ax = fig.add_subplot(projection='3d'); DG, LA = np.meshgrid(degs, las)
ax.plot_surface(DG, LA, Zl, cmap='viridis_r', alpha=0.85); bi = np.unravel_index(Zl.argmin(), Zl.shape)
ax.scatter([degs[bi[1]]], [las[bi[0]]], [Zl[bi]], c='red', s=60); ax.set_xlabel('degree'); ax.set_ylabel('log10 alpha'); ax.set_zlabel('validation MSE (cap 12)')
ax.set_title(f'validation landscape: lowest at degree {degs[bi[1]]}, log10 alpha {las[bi[0]]:.1f} -> {Zl[bi]:.2f}'); ax.view_init(30, -130); save(fig, 'val_landscape_3d')
# 7. 편향과 분산: 다시 맞춘 곡선 30개를 깊이 방향으로
fig = plt.figure(figsize=(9, 4.5))
for i, k in enumerate(['1', '12']):
    ax = fig.add_subplot(1, 2, i + 1, projection='3d'); gx = np.array(d['bv']['gx'])
    for j, c in enumerate(d['bv']['by'][k]['curves']): ax.plot(gx, [j] * len(gx), np.clip(c, -15, 10), c=PUR, alpha=0.5, lw=1)
    ax.plot(gx, [31] * len(gx), d['bv']['truth'], c=GRN, lw=3); ax.set_zlim(-15, 10); ax.set_ylabel('refit #'); ax.set_title(f"degree {k if k != '1' else '1 (line)'}: 30 refits"); ax.view_init(20, -70)
save(fig, 'bias_variance_ribbons_3d')
# 8. 학습 곡선(이름표 바로잡은 판)
fig, ax = plt.subplots(figsize=(7, 4)); L = d['lc']['2']
ax.plot([q['n'] for q in L], [q['tr'] for q in L], 'o-', c=BLUE, label='train (starts LOW, rises)'); ax.plot([q['n'] for q in L], [q['va'] for q in L], 's--', c=RED, label='validation (starts HIGH, falls)')
ax.axhline(2.56, c=GRN, ls=':'); ax.set_xlabel('training size n'); ax.legend(); ax.set_title('learning curve, degree 2'); save(fig, 'learning_curve')
# 9. 캐릭터 기준 그림(150px → 600px, 계단 유지) + 지금 쓰는 임시 표지
for nm in ['doc_smile', 'fly_point', 'robo_firm', 'sia_spark', 'moa_spark', 'haru_spark', 'x1_smile', 'x2_smile', 'x3_smile', 'sia_sad', 'moa_sad', 'haru_sad']:
    Image.open(f'assets/chars/{nm}.webp').convert('RGBA').resize((600, 600), Image.NEAREST).save(f'{OUT}/char_{nm}.png')
for nm in ['index', 'part1', 'part2', 'part3', 'practice']:
    Image.open(f'assets/img/cover_{nm}.png').save(f'{OUT}/layout_draft_{nm}.png')
print('done')
