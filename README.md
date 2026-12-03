# 과적합 연구실 — "제 모델이 최적이에요!"의 함정

머신러닝을 처음 배우는 분을 위한 과적합·교차검증 해설 시리즈입니다. 인턴 시아·모아·하루가 차례로 "최적화했다"고 발표합니다. 평가단(주판봇·X1·X2·X3)은 매번 재검토 판정을 내리고, 박사와 초파리가 혼난 인턴을 위로하며 원리를 알려 줍니다.

- **목차**: `index.html`
- **파트 1 시아의 12차 곡선**: 일반화 · MSE · 과소적합 · 과적합 · 편향과 분산
- **파트 2 모아의 시험지 미리 보기**: 훈련·검증·시험 · 고르는 과정의 과적합 · 릿지 · 라쏘·조기 종료 · 학습 곡선
- **파트 3 하루의 운 좋은 한 번**: 나누기의 흔들림 · K겹 교차검증 · 층화 · 그룹·시간 · 정보 새기·파이프라인 · 그리드 탐색
- **마지막 장 실전 연습장**: `practice/index.html` (과외 학원 · 동네 빵집 · 걷기 앱, 미션 9개 자동 판정)

원자료: EzTechExplains, 「Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes」(40쪽). 원자료의 예제 코드는 모두 다시 실행해 검산했고, 바로잡은 곳은 목차 페이지에 모았습니다.

## 만들기
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
문구는 `data/*.py`, 실험 동작은 `assets/part*.js`·`practice/*.js`에 있습니다.

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표
