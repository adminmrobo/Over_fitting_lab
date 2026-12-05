**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 과적합 연구실 — "제 모델이 최적이에요!"의 함정

머신러닝을 처음 배우는 분을 위한 과적합·교차검증 해설 시리즈입니다. 인턴 시아·모아·하루가 차례로 "최적화했다"고 발표합니다. 평가단(주판봇·X1·X2·X3)은 매번 재검토 판정을 내리고, 박사와 초파리가 혼난 인턴을 위로하며 원리를 알려 줍니다.

- **목차**: `index.html`
- **파트 1 시아의 12차 곡선**: 일반화 · MSE · 과소적합 · 과적합 · 편향과 분산
- **파트 2 모아의 시험지 미리 보기**: 훈련·검증·시험 · 고르는 과정의 과적합 · 릿지 · 라쏘·조기 종료 · 학습 곡선
- **파트 3 하루의 운 좋은 한 번**: 나누기의 흔들림 · K겹 교차검증 · 층화 · 그룹·시간 · 정보 새기·파이프라인 · 그리드 탐색
- **마지막 장 실전 연습장**: `practice/index.html` (과외 학원 · 동네 빵집 · 걷기 앱, 미션 9개 자동 판정)

원자료: EzTechExplains, 「Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes」(40쪽). 원자료의 예제 코드는 모두 다시 실행해 검산했고, 바로잡은 곳은 목차 페이지에 모았습니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# Overfitting Lab — The trap of "My model is the best!"

A commentary series on overfitting and cross-validation for people new to machine learning. Intern Sia, Moa, and Haru each announce in turn that they "optimized" their model. The evaluation panel (AbaBot, X1, X2, X3) issues a re-review verdict each time, while the Doctor and the Fruit Fly Researcher comfort the scolded intern and explain the principles.

- **Index**: `index.html`
- **Part 1 Sia's 12th-degree curve**: Generalization · MSE · Underfitting · Overfitting · Bias and variance
- **Part 2 Moa's practice-exam preview**: Training, validation, and test · Overfitting in the selection process · Ridge · Lasso and early stopping · Learning curves
- **Part 3 Haru's Lucky Once**: Split variability · K-fold cross-validation · Stratification · Group and time splits · Information leakage and pipelines · Grid search
- **Final chapter Practice Lab**: `practice/index.html` (private tutoring academy · neighborhood bakery · walking app, 9 missions judged automatically)

Source material: EzTechExplains, "Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes" (40 pages). All example code in the source was re-run and verified; the corrected points are collected on the index page.

## Language

This series is available in the Korean original and in six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated URL directly, it opens as is.
- Add `?lang=en` to the end of the URL to open it in that language directly.
- Language edition files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Build
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
The text is in `data/*.py`; the experiment behavior is in `assets/part*.js` and `practice/*.js`.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 过拟合研究室 — "我的模型最优！"的陷阱

这是为初学机器学习的人准备的过拟合与交叉验证讲解系列。实习生西娅、茉雅、Haru 依次宣布"已经优化好了"。评审团（算盘宝、X1、X2、X3）每次都给出重新审核的判定，博士和果蝇研究员则一边安慰挨批的实习生，一边讲解其中的原理。

- **目录**：`index.html`
- **第 1 部分 西娅的 12 次曲线**：泛化 · MSE · 欠拟合 · 过拟合 · 偏差与方差
- **第 2 部分 茉雅的试卷预览**：训练、验证、测试 · 选择过程中的过拟合 · 岭回归 · Lasso、早停 · 学习曲线
- **第 3 部分 Haru 的幸运一次**：划分带来的波动 · K 折交叉验证 · 分层 · 分组与时间 · 信息泄漏与流水线 · 网格搜索
- **最后一章 实战练习场**：`practice/index.html`（家教补习班 · 社区面包店 · 步行应用，9 项任务自动判定）

原始材料：EzTechExplains，「Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes」（40 页）。原材料中的示例代码已全部重新运行核对，修正之处汇总在目录页。

## 语言

本系列提供韩语原版及 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为受支持语言，则会切换到该语言版本。若直接通过译文网址访问，则保持原样打开。
- 在网址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件的命名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 制作
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
文案位于 `data/*.py`，实验逻辑位于 `assets/part*.js`·`practice/*.js`。

撰文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="ja"></a>

# 過学習研究室 — 「私のモデルが最適です！」の落とし穴

機械学習を初めて学ぶ方のための、過学習・交差検証の解説シリーズです。インターンのシア・モア・ハルが次々と「最適化した」と発表します。評価団（アバボット・X1・X2・X3）は毎回再検討の判定を下し、博士とショウジョウバエが叱られたインターンを慰めながら原理を教えます。

- **目次**: `index.html`
- **パート1 シアの12次曲線**: 汎化 · MSE · 過小適合 · 過学習 · バイアスとバリアンス
- **パート2 モアの試験問題の先取り**: 訓練・検証・試験 · 選ぶ過程の過学習 · リッジ · ラッソ・早期終了 · 学習曲線
- **パート3 ハルのまぐれの一回**: 分けることのゆらぎ · K分割交差検証 · 層化 · グループ・時間 · 情報の漏れ・パイプライン · グリッド探索
- **最終章 実戦練習場**: `practice/index.html`（家庭教師塾 · 町のパン屋 · 歩数アプリ、ミッション9つを自動判定）

原典: EzTechExplains、「Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes」（40ページ）。原典の例のコードはすべて再実行して検算し、直した箇所は目次ページにまとめています。

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語ならその言語版に移ります。翻訳版のアドレスで入れば、そのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
文言は `data/*.py`、実験の動作は `assets/part*.js`・`practice/*.js` にあります。

文 · アン・サンソン (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Haddan tashqari moslashish laboratoriyasi — «Mening modelim eng yaxshi!» tuzogʻi

Mashinali oʻqitishni endi boshlagan kishilar uchun haddan tashqari moslashish va kesishgan tekshiruv boʻyicha izohlar seriyasi. Stajyorlar Sia, Moa va Haru navbatma-navbat «optimallashtirdim» deb eʼlon qilishadi. Ekspert kengash (AbaBot, X1, X2, X3) har safar qayta koʻrib chiqish hukmini beradi, doktor va meva pashshasi xatolar qilgan stajyorga tasalli berib, tamoyilni tushuntiradi.

- **Mundarija**: `index.html`
- **1-qism Sianing 12-darajali egri chizigʻi**: Umumlashtirish · MSE · Kam moslashish · Haddan tashqari moslashish · Siljish va tarqalish
- **2-qism Moaning imtihon varaqasini oldindan koʻrish**: Oʻqitish, tekshirish va sinov · Tanlash jarayonidagi haddan tashqari moslashish · Tizma · Lasso va erta toʻxtatish · Oʻrganish egri chizigʻi
- **3-qism Harunning omadli bir marta**: Boʻlishning tebranishi · K boʻlakli kesishgan tekshiruv · Qatlamlash · Guruh va vaqt · Maʼlumot oqishi va quvur · Panjara qidiruvi
- **Soʻngi bob amaliy poligon**: `practice/index.html` (repetitorlik markazi · mahalla nonvoyxonasi · yurish ilovasi, 9 ta vazifa avtomatik baholanadi)

Manba: EzTechExplains, «Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes» (40 bet). Manbadagi barcha namuna kodlar qayta ishga tushirilib tekshirildi, tuzatilgan joylar mundarija sahifasida jamlangan.

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tildagi tarjimada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganingizda, brauzeringiz tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida boʻladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Yaratish
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
Matnlar `data/*.py` da, tajriba xatti-harakatlari `assets/part*.js` · `practice/*.js` da joylashgan.

Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Лаборатория переобучения — ловушка «моя модель оптимальна!»

Серия пояснений о переобучении и кросс-валидации для тех, кто впервые изучает машинное обучение. Стажёрки Сия, Моа и Хару по очереди объявляют, что «оптимизировали» модель. Комиссия (АбаБот, X1, X2, X3) каждый раз выносит вердикт о пересмотре, а Доктор и Дрозофила утешают незадачливую стажёрку и объясняют принцип.

- **Оглавление**: `index.html`
- **Часть 1 Двенадцатиградусная кривая Сии**: обобщение · MSE · недообучение · переобучение · смещение и дисперсия
- **Часть 2 Предварительный экзамен Моа**: обучение, проверка и тест · переобучение при выборе · гребень · лассо и ранняя остановка · кривая обучения
- **Часть 3 Счастливый раз Хару**: колебания при делении · K-блочная кросс-валидация · стратификация · группы и время · утечка данных и конвейеры · поиск по сетке
- **Финальная глава — учебный полигон**: `practice/index.html` (частная школа · районная пекарня · приложение для ходьбы, 9 заданий с автоматическим судейством)

Первоисточник: EzTechExplains, «Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes» (40 стр.). Все примеры кода первоисточника заново запущены и проверены, исправленные места собраны на странице оглавления.

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Выбор: в меню в верхней части экрана или в плашке 🌐 в правом нижнем углу выберите язык. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если вы зашли по адресу перевода, она открывается как есть.
- Можно добавить к адресу `?lang=en`, например, чтобы сразу открыть нужный язык.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Сборка
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
Тексты находятся в `data/*.py`, поведение экспериментов — в `assets/part*.js` и `practice/*.js`.

Автор · Ан Сансон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Phòng thí nghiệm Quá khớp — Cạm bẫy của "mô hình của tôi là tối ưu nhất!"

Đây là loạt giải thích về quá khớp và kiểm định chéo dành cho người mới học học máy. Trợ lý Sia, Moa và Haru lần lượt công bố "đã tối ưu hóa". Hội đồng đánh giá (AbaBot, X1, X2, X3) mỗi lần đưa ra phán quyết tái xem xét, còn Tiến sĩ và Ruồi giấm an ủi trợ lý bị khiển trách và giải thích nguyên lý.

- **Mục lục**: `index.html`
- **Phần 1 Đường cong bậc 12 của Sia**: Khái quát hóa · MSE · Thiếu khớp · Quá khớp · Độ lệch và phương sai
- **Phần 2 Xem trước đề thi của Moa**: Huấn luyện·kiểm định·kiểm tra · Quá khớp trong quá trình chọn · Ridge · Lasso·Dừng sớm · Đường cong học tập
- **Phần 3 Lần may mắn của Haru**: Dao động khi chia · Kiểm định chéo K-fold · Phân tầng · Nhóm·thời gian · Rò rỉ thông tin·pipeline · Tìm kiếm lưới
- **Phòng thực hành chương cuối**: `practice/index.html` (Lớp học thêm · Tiệm bánh khu phố · Ứng dụng đi bộ, chấm tự động 9 nhiệm vụ)

Nguyên tác: EzTechExplains, 「Overfitting, Underfitting & Cross-Validation — Machine Learning Study Notes」(40 trang). Mọi đoạn mã ví dụ trong nguyên tác đã được chạy lại để kiểm tra, các chỗ đã sửa được tập hợp ở trang mục lục.

## Ngôn ngữ

Loạt bài này có thể xem bằng bản tiếng Hàn gốc và 6 bản ngoại ngữ.

- Cách chọn: Chọn từ hộp 🌐 Chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trên trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Over_fitting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cách làm
```
python3 tools/gen.py           # 교육용 숫자 (assets/data.js, tools/ds.json)
# python3 tools/make_covers.py  # (쓰지 않음) 예전 임시 표지 — 지금 표지는 GPT로 받은 그림
python3 build.py               # HTML 페이지
python3 tools/verify_numbers.py  # 숫자 검산 (94개)
python3 tools/test_practice.py   # 실전 연습장 미션 판정 점검
python3 tools/check.py           # 390·1280px 넘침·콘솔 오류·빈 그림 점검
```
Nội dung văn bản nằm trong `data/*.py`, cách vận hành thí nghiệm nằm trong `assets/part*.js` và `practice/*.js`.

Biên soạn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
