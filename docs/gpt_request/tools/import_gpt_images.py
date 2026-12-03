#!/usr/bin/env python3
"""import_gpt_images.py — GPT로 받은 그림을 저장소 규격으로 넣는다.
python3 docs/gpt_request/tools/import_gpt_images.py <받은그림폴더>   (저장소 맨 위에서 실행)
- cover_*      → assets/img/cover_*.webp 1600×900(220KB 이하) + .png 800×450 + og_*.webp 1200×630 + thumb_*.webp 960×420
- scene_*/judge_*/comfort_* → assets/img/scenes/*.webp 1200×800(180KB 이하)
- journey_*/three_* → assets/img/scenes/*.webp 1600×900(220KB 이하)
- anim_*       → 3열×2행 시트를 프레임 6장으로 잘라 assets/img/anim/<이름>_f1~6.webp(496×279, 확대 없음) + <이름>.webp(움직이는 WebP, 0.7초, 반복)
"""
import sys, os, glob
from PIL import Image
SRC = sys.argv[1] if len(sys.argv) > 1 else 'gpt_in'
IMG = 'assets/img'; os.makedirs(f'{IMG}/scenes', exist_ok=True); os.makedirs(f'{IMG}/anim', exist_ok=True)
def fit(im, W, H):
    """가운데를 기준으로 비율을 맞춰 자르고 LANCZOS로 줄임(픽셀아트지만 고해상도로 받았으므로 LANCZOS)"""
    w, h = im.size; r = W / H
    if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((W, H), Image.LANCZOS)
def save_small(im, path, kb):
    for q in range(86, 40, -4):
        im.save(path, 'WEBP', quality=q, method=6)
        if os.path.getsize(path) <= kb * 1024: return q
    return q
def trim_border(f):
    """프레임 가장자리의 흰 테두리를 조금 깎음"""
    w, h = f.size; m = max(2, int(min(w, h) * 0.02)); return f.crop((m, m, w - m, h - m))
done = []
for p in sorted(glob.glob(os.path.join(SRC, '*'))):
    name, ext = os.path.splitext(os.path.basename(p))
    if ext.lower() not in ('.png', '.jpg', '.jpeg', '.webp'): continue
    im = Image.open(p).convert('RGB')
    if name.startswith('cover_'):
        k = name[6:]; big = fit(im, 1600, 900); q = save_small(big, f'{IMG}/cover_{k}.webp', 220)
        big.resize((800, 450), Image.LANCZOS).save(f'{IMG}/cover_{k}.png', optimize=True)
        fit(big, 1200, 630).save(f'{IMG}/og_{k}.webp', 'WEBP', quality=80)
        big.crop((0, 180, 1600, 880)).resize((960, 420), Image.LANCZOS).save(f'{IMG}/thumb_{k}.webp', 'WEBP', quality=80)
    elif name.startswith(('scene_', 'judge_', 'comfort_')):
        q = save_small(fit(im, 1200, 800), f'{IMG}/scenes/{name}.webp', 180)
    elif name.startswith(('journey_', 'three_')):
        q = save_small(fit(im, 1600, 900), f'{IMG}/scenes/{name}.webp', 220)
    elif name.startswith('anim_'):
        w, h = im.size; fw, fh = w // 3, h // 2; frames = []
        for r in range(2):
            for c in range(3):
                f = trim_border(im.crop((c * fw, r * fh, (c + 1) * fw, (r + 1) * fh)))
                f = fit(f, 496, 279); frames.append(f); f.save(f'{IMG}/anim/{name}_f{len(frames)}.webp', 'WEBP', quality=86)  # 받은 크기 그대로(확대하지 않음)
        frames[0].save(f'{IMG}/anim/{name}.webp', 'WEBP', save_all=True, append_images=frames[1:], duration=[700] * 5 + [1400], loop=0, quality=82, method=6)
        q = 'anim'
    else:
        print('이름 규칙 밖, 건너뜀:', name); continue
    done.append(name); print('넣음', name, q)
print(f'{len(done)}장 처리. 다음: Claude에게 "받은 그림 넣어 줘" → 페이지 배치와 대체 글 작성')
