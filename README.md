# 퀀트: 데이터 분석으로 알파를 만드는 트레이딩 가이드

중급 실전 가이드. 목표는 단 하나다. **데이터 분석에서 출발해 실제 알파(시장으로 설명되지 않는 초과수익) 후보를 만들고, 그것이 노이즈가 아님을 정직하게 검증하는 전 과정**을 손에 익히는 것. `personal/network`와 동등한 형제 도메인이며 같은 폴더 컨벤션을 따른다.

세 파트가 알파 리서치의 실제 작업 순서를 그대로 따른다.

- **Part I 통계 기초**: 분포, 검정, 회귀, 시계열. 알파를 측정하고 의심하는 도구.
- **Part II 트레이딩 메커닉**: 데이터 파이프라인, 수익률·드로다운, 성과지표, 백테스트, 과최적화, 사이징. 단일 시계열·단일 전략의 측정과 검증.
- **Part III 알파 생성**: 횡단면 신호 → IC로 예측력 측정 → Grinold 법칙으로 운용 성과 환산 → 멀티팩터 결합 → 비용·캐파시티·소멸. 그리고 전부를 꿴 **캡스톤**.

핵심 가치는 화려한 수익률이 아니라 **정직함**이다. 데이터스누핑·과최적화·생존편향·거래비용·캐파시티·알파 소멸을 매 단계 명시적으로 깎아낸다. 대부분의 단순 신호는 이걸 다 통과하면 알파가 거의 사라진다. 그 사실을 직접 체감하는 것이 이 가이드의 진짜 학습 목표다.

## network과의 의도적 차이

`personal/network`는 이론을 Next.js MDX 사이트로 서빙한다. 이 도메인은 그 골격만 따르고 **Next.js 앱 대신 마크다운 + 주피터 노트북**으로 간다. 퀀트는 "읽기"보다 "코드 돌려 데이터로 확인하기"가 핵심이라 노트북이 1급 시민이다.

## 구조

```
quant/
├── content/                # 이론 (마크다운)
│   ├── statistics/         #   Part I  통계 기초 (01~06)
│   ├── trading/            #   Part II 트레이딩 메커닉 (01~06)
│   └── alpha/              #   Part III 알파 생성 (01~06 + 캡스톤)
├── lab/                    # 실습 (주피터)
│   ├── notebooks/          #   statistics/ + trading/ + alpha/
│   └── shared/             #   data.py(단일종목) · panel.py(횡단면 패널) · requirements.txt
├── _templates/             # 새 노트/노트북 시작 템플릿
├── _workspace/             # 리뷰·생성 산출물 (gitignored)
├── WORKFLOW.md             # 콘텐츠 생성·검증 워크플로 (골격)
└── .claude/                # 도메인 전용 agents/hooks/skills (골격, 스텁)
```

이론 1편(`content/`)과 실습 1편(`lab/notebooks/`)이 같은 슬러그로 짝을 이룬다. 모든 챕터는 **교과서 깊이**(수식 유도·증명 스케치 + 손으로 푸는 수치 예제)로 작성되어 있고, 노트북은 그 손계산을 코드로 재현해 `assert`로 맞춘다.

## 학습 로드맵

번호 순서가 권장 학습 순서다. 앞이 뒤의 도구가 된다. 체크박스는 본인 학습 진도용.

### Part I · 통계 기초 (`statistics/`)
- [ ] `01` 분포: fat tail, 왜도/첨도, 표준정규 $E[Z^4]=3$ 유도, Jarque-Bera, QQ-plot
- [ ] `02` 가설검정: Welch t, p-value의 정확한 의미, 다중검정(Bonferroni/BH)
- [ ] `03` 상관 vs 인과: 스퓨리어스 상관, 상관 t검정, 편상관
- [ ] `04` 시계열 정상성: AR(1) 분산·ACF, 단위근, ADF, 변동성 군집
- [ ] `05` 회귀와 진단: OLS·Gauss-Markov 유도, 이분산·자기상관, HAC, VIF
- [ ] `06` 부트스트랩·몬테카를로: 플러그인, 블록 부트스트랩, MC 신뢰구간

### Part II · 트레이딩 메커닉 (`trading/`)
- [ ] `01` 데이터 파이프라인: 수정주가 불변성, 리샘플링, 룩어헤드 형식화($\mathcal{F}_{t-1}$)
- [ ] `02` 수익률·드로다운: 로그/단순 누적, 기하 vs 산술, MDD
- [ ] `03` 성과지표: 연율화 $\sqrt{252}$ 유도, Sharpe/Sortino/Calmar, Lo의 SE
- [ ] `04` 벡터화 백테스트: position.shift, 거래비용·회전율
- [ ] `05` 과최적화: in/out-of-sample, walk-forward, max-of-N Sharpe 팽창, deflated Sharpe
- [ ] `06` 포지션 사이징: Kelly $f^*=\mu/\sigma^2$, 변동성 타게팅

### Part III · 알파 생성 (`alpha/`) — 이 가이드의 핵심
- [ ] `01` 알파란 무엇인가: 횡단면 베팅, 리서처 자유도 → 거짓발견, 생존편향, 사전등록
- [ ] `02` 횡단면 시그널과 중립화: z-score/rank, OLS 잔차로 베타·섹터 중립화
- [ ] `03` IC와 분위 포트폴리오: Information Coefficient, $t_{IC}$, 분위 단조성, IC decay
- [ ] `04` Grinold 펀더멘털 법칙: $\mathrm{IR}=\mathrm{IC}\cdot\sqrt{\mathrm{BR}}$, transfer coefficient, Kelly 연결
- [ ] `05` 멀티팩터 결합·직교화: $w^*\propto\Omega^{-1}\mathrm{ic}$, 증분 IC, 정보 가산성
- [ ] `06` 비용·캐파시티·알파 소멸: 회전율, $\sqrt{\cdot}$ 시장충격, 캐파시티 $\mathrm{AUM}^*$, 반감기, kill 규칙
- [ ] **캡스톤** `07` 실데이터로 알파 한 개를 끝까지: 가설 → 신호 → IC → IR → 결합 → 비용/캐파시티 → walk-forward → 정직한 통과/탈락 판정

> **여기서 시작하세요**: 처음이면 Part I부터 순서대로. 통계·트레이딩 기초가 있으면 Part III로 바로 가되, 막히는 개념은 각 챕터의 `builds_on`을 따라 Part I/II로 내려가세요. 전체 흐름을 한 번에 보고 싶으면 캡스톤(`alpha/07`)을 먼저 훑으면 좋습니다.

> **범위**: 이 가이드는 횡단면 주식 팩터 알파에 집중한다. 구조적 리스크 모델(Barra류 팩터 공분산), 거래비용을 목적함수에 내재화한 포트폴리오 최적화, 대안 데이터·머신러닝 신호는 자연스러운 다음 단계이지만 이 가이드의 범위 밖이다.

## 공용 인프라

- `lab/shared/data.py` — `load_prices(ticker)`: 단일 종목 OHLCV(수정종가) + parquet 캐시.
- `lab/shared/panel.py` — `load_panel(tickers, field)`: 다종목 **date × ticker 횡단면 패널**. Part III의 토대. 네트워크/yfinance가 없으면 시드 고정 합성 패널로 폴백한다(강한 알파를 심지 않아 "단순 신호는 노이즈"라는 결론이 오프라인에서도 성립). `UNIVERSE`(섹터 분산 대형주 30종목), `SECTOR` 제공.

## 환경 세팅

```bash
cd lab
python -m venv .venv && source .venv/bin/activate
pip install -r shared/requirements.txt
jupyter lab
```

## 원칙

- **재현 가능성**: 노트북은 위에서 아래로 한 번에 실행(Run All). 시드 고정(`np.random.default_rng(42)`).
- **실전 검증**: 모든 기법은 실제 가격 데이터(`data.py`/`panel.py`)에 적용한다. 오프라인이면 합성 폴백으로 절차를 익힌다.
- **정직함 우선**: "어떻게"보다 "왜 틀리는가". 모든 챕터에 함정 섹션, Part III는 데이터스누핑·캐파시티·소멸을 매 단계 정량적으로 깎아낸다.
- **하우스 스타일**: 산문 내 ` — `(에-대시) 금지. 콜론, 쉼표, 줄바꿈으로 대체.
