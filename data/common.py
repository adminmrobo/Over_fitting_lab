# common.py — 시리즈 공통 문구 (사람이 고치는 곳)
SERIES='과적합 연구실'
SERIES_FULL='과적합 연구실 — "제 모델이 최적이에요!"의 함정'
AUTHOR='안상선'
AUTHOR_URL='https://adminmrobo.github.io/who_am_i/who_am_i.html'
AFFIL='(주)M-Robo 대표'
SITE='https://adminmrobo.github.io/Over_fitting_lab/'
SKILL='ai-lab-explainer-plain 1.6'
# 역할: pres = 발표자, eval = 평가단, mentor = 지도·위로
CAST={
 'sia':{'label':'인턴1 시아','grp':'pres','mood':'spark','role':'파트 1 발표자. "훈련 오차가 가장 낮은 12차 곡선이 최적!"'},
 'moa':{'label':'인턴2 모아','grp':'pres','mood':'happy','role':'파트 2 발표자. "시험 점수가 가장 좋은 설정을 골랐어요!"'},
 'haru':{'label':'조수 하루','grp':'pres','mood':'smile','role':'파트 3 발표자. 수식이 나오면 여러분 대신 물어보는 조수'},
 'robo':{'label':'주판봇','grp':'eval','mood':'firm','role':'평가단장. 엄격하지만 가끔 성급하게 확신한다'},
 'x1':{'label':'X1','grp':'eval','mood':'smile','role':'평가위원. "처음 보는 데이터에서도 그런가?"를 확인'},
 'x2':{'label':'X2','grp':'eval','mood':'smile','role':'평가위원. "다르게 나눠도 그런가?" 흔들림을 확인'},
 'x3':{'label':'X3','grp':'eval','mood':'smile','role':'평가위원. "답이 새어 들어간 곳은 없나?" 점검'},
 'doc':{'label':'박사','grp':'mentor','mood':'smile','role':'연구실 책임자이자 선생님. 혼난 인턴을 위로하고 원리를 알려 준다'},
 'fly':{'label':'초파리','grp':'mentor','mood':'point','role':'선배 연구원. 일단 의심하고, 실수한 경험을 나눠 준다'},
}
GRP={'pres':'발표자','eval':'평가단','mentor':'지도·위로'}
PARTS=[
 {'slug':'part1_sia','file':'part1_sia.html','navname':'1 시아의 12차 곡선','chs':'챕터 1~5','who':'sia','oneline':'훈련 데이터에 너무 잘 맞춘 곡선 — 일반화·과소적합·과적합·편향과 분산'},
 {'slug':'part2_moa','file':'part2_moa.html','navname':'2 모아의 시험지 미리 보기','chs':'챕터 6~10','who':'moa','oneline':'시험 데이터로 고르면 생기는 일 — 세 가지 데이터 역할·정규화·학습 곡선'},
 {'slug':'part3_haru','file':'part3_haru.html','navname':'3 하루의 운 좋은 한 번','chs':'챕터 11~16','who':'haru','oneline':'한 번 나눈 결과는 운 — K겹 교차검증·층화·그룹·시간·정보 새기·그리드 탐색'},
]
ABBR={
 'MSE':('평균 제곱오차','Mean Squared Error. 빗나감(잔차)을 제곱해 평균 낸 값. 낮을수록 좋다'),
 'CV':('교차검증','Cross-Validation. 데이터를 여러 번 다르게 나눠 번갈아 검증하는 방법'),
 'K-fold':('K겹 교차검증','데이터를 K묶음으로 나눠, 한 묶음씩 돌아가며 검증에 쓰는 방법'),
 'L1·L2':('라쏘·릿지 벌점','L1은 계수 크기의 절댓값 합, L2는 계수 제곱의 합을 벌점으로 더한다'),
 'SD':('표준편차','Standard Deviation. 값들이 평균에서 평균적으로 얼마나 떨어져 있나'),
 'neg MSE':('음수 평균 제곱오차','negative MSE. scikit-learn이 "클수록 좋음"으로 맞추려고 MSE에 −를 붙인 점수'),
 'GridSearchCV':('격자 탐색 교차검증','정한 후보 설정을 모두 교차검증으로 비교하는 scikit-learn 도구'),
 'Pipeline':('파이프라인','전처리와 모델을 한 줄로 묶어, 겹마다 훈련 데이터로만 다시 맞추게 하는 도구'),
}
REFS={
 'ez':{'id':'eztech2026overfitting','short':'EzTechExplains 「Overfitting, Underfitting & Cross-Validation」','role':'primary',
   'cite':'EzTechExplains, 「Overfitting, Underfitting &amp; Cross-Validation — Machine Learning Study Notes」 (40쪽 학습 노트)','use':'시리즈 전체의 원자료(예제 데이터·코드·문제)',
   'csl':{'type':'webpage','title':'Overfitting, Underfitting & Cross-Validation: Machine Learning Study Notes','author':[{'literal':'EzTechExplains'}]},
   'verified':{'title':True,'author':True,'year':False,'container':False,'pages':False,'doi':False},'checked':'저자가 준 쪽 그림 40장에서 옮김(코드는 직접 다시 실행해 검산)'},
 'islr':{'id':'james2013introduction','short':'James 외 (2013) ISLR','role':'background','cite':'James, G., Witten, D., Hastie, T., &amp; Tibshirani, R. (2013). <i>An Introduction to Statistical Learning</i>. Springer.','use':'과적합·편향과 분산·교차검증 설명 순서',
   'csl':{'type':'book','title':'An Introduction to Statistical Learning','author':[{'family':'James','given':'Gareth'},{'family':'Witten','given':'Daniela'},{'family':'Hastie','given':'Trevor'},{'family':'Tibshirani','given':'Robert'}],'issued':{'date-parts':[[2013]]},'publisher':'Springer'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'esl':{'id':'hastie2009elements','short':'Hastie 외 (2009) ESL','role':'background','cite':'Hastie, T., Tibshirani, R., &amp; Friedman, J. (2009). <i>The Elements of Statistical Learning</i> (2nd ed.). Springer.','use':'편향-분산 분해, 교차검증의 올바른 순서(7장)',
   'csl':{'type':'book','title':'The Elements of Statistical Learning','author':[{'family':'Hastie','given':'Trevor'},{'family':'Tibshirani','given':'Robert'},{'family':'Friedman','given':'Jerome'}],'issued':{'date-parts':[[2009]]},'publisher':'Springer','edition':'2'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'stone':{'id':'stone1974cross','short':'Stone (1974)','role':'background','cite':'Stone, M. (1974). Cross-validatory choice and assessment of statistical predictions. <i>Journal of the Royal Statistical Society: Series B</i>, 36(2), 111–147.','use':'교차검증의 출발점',
   'csl':{'type':'article-journal','title':'Cross-validatory choice and assessment of statistical predictions','author':[{'family':'Stone','given':'M.'}],'issued':{'date-parts':[[1974]]},'container-title':'Journal of the Royal Statistical Society: Series B'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'kohavi':{'id':'kohavi1995study','short':'Kohavi (1995)','role':'background','cite':'Kohavi, R. (1995). A study of cross-validation and bootstrap for accuracy estimation and model selection. <i>IJCAI-95</i>.','use':'K겹·층화 교차검증 비교',
   'csl':{'type':'paper-conference','title':'A study of cross-validation and bootstrap for accuracy estimation and model selection','author':[{'family':'Kohavi','given':'Ron'}],'issued':{'date-parts':[[1995]]},'container-title':'IJCAI-95'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'cawley':{'id':'cawley2010overfitting','short':'Cawley & Talbot (2010)','role':'background','cite':'Cawley, G. C., &amp; Talbot, N. L. C. (2010). On over-fitting in model selection and subsequent selection bias in performance evaluation. <i>Journal of Machine Learning Research</i>, 11, 2079–2107.','use':'고르는 과정의 과적합(모아의 실수)',
   'csl':{'type':'article-journal','title':'On over-fitting in model selection and subsequent selection bias in performance evaluation','author':[{'family':'Cawley','given':'Gavin C.'},{'family':'Talbot','given':'Nicola L. C.'}],'issued':{'date-parts':[[2010]]},'container-title':'Journal of Machine Learning Research'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'kaufman':{'id':'kaufman2012leakage','short':'Kaufman 외 (2012)','role':'background','cite':'Kaufman, S., Rosset, S., Perlich, C., &amp; Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. <i>ACM Transactions on Knowledge Discovery from Data</i>, 6(4).','use':'정보 새기(누수)',
   'csl':{'type':'article-journal','title':'Leakage in data mining: Formulation, detection, and avoidance','author':[{'family':'Kaufman','given':'Shachar'},{'family':'Rosset','given':'Saharon'},{'family':'Perlich','given':'Claudia'},{'family':'Stitelman','given':'Ori'}],'issued':{'date-parts':[[2012]]},'container-title':'ACM Transactions on Knowledge Discovery from Data'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'hoerl':{'id':'hoerl1970ridge','short':'Hoerl & Kennard (1970)','role':'background','cite':'Hoerl, A. E., &amp; Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. <i>Technometrics</i>, 12(1), 55–67.','use':'릿지 회귀',
   'csl':{'type':'article-journal','title':'Ridge regression: Biased estimation for nonorthogonal problems','author':[{'family':'Hoerl','given':'Arthur E.'},{'family':'Kennard','given':'Robert W.'}],'issued':{'date-parts':[[1970]]},'container-title':'Technometrics'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'tibs':{'id':'tibshirani1996lasso','short':'Tibshirani (1996)','role':'background','cite':'Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. <i>Journal of the Royal Statistical Society: Series B</i>, 58(1), 267–288.','use':'라쏘',
   'csl':{'type':'article-journal','title':'Regression shrinkage and selection via the lasso','author':[{'family':'Tibshirani','given':'Robert'}],'issued':{'date-parts':[[1996]]},'container-title':'Journal of the Royal Statistical Society: Series B'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
 'skl':{'id':'pedregosa2011scikit','short':'Pedregosa 외 (2011) scikit-learn','role':'background','cite':'Pedregosa, F. et al. (2011). Scikit-learn: Machine learning in Python. <i>Journal of Machine Learning Research</i>, 12, 2825–2830.','use':'예제 코드(KFold·Pipeline·GridSearchCV)',
   'csl':{'type':'article-journal','title':'Scikit-learn: Machine learning in Python','author':[{'family':'Pedregosa','given':'Fabian'}],'issued':{'date-parts':[[2011]]},'container-title':'Journal of Machine Learning Research'},
   'verified':{'title':True,'author':True,'year':True,'container':True,'pages':False,'doi':False},'checked':'작성자가 알고 있는 서지로 적음(외부 대조 안 함)'},
}
def refs(*keys): return [REFS[k] for k in keys]
def nextprev(prev,nxt):
    a=lambda x,arrow:f'<a href="{x[0]}">{arrow} {x[1]}</a>' if x else '<span></span>'
    return f'<div class="nextprev">{a(prev,"←")}{a(nxt,"→")}</div>'
