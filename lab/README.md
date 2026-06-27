# 퀀트 핸즈온 랩

`content/`에서 글로 읽은 통계·트레이딩 개념을 **직접 데이터에 돌려보고 결과로 확인**하는 실습 환경.

`personal/network`의 `lab/`은 Docker 네트워크 시나리오지만, 이 도메인의 "돌려보기"는 가격 데이터 분석이라 **주피터 노트북**이 실행 단위다.

## 빠른 시작

```bash
cd lab
python -m venv .venv && source .venv/bin/activate
pip install -r shared/requirements.txt
jupyter lab        # notebooks/ 안의 .ipynb 열기
```

## 구조

```
lab/
├── notebooks/
│   ├── statistics/   # Part I  통계 실습 (01~06)
│   ├── trading/      # Part II 트레이딩 실습 (01~06)
│   └── alpha/        # Part III 알파 생성 실습 (01~06 + 캡스톤 07)
└── shared/
    ├── data.py       # load_prices(): 단일 종목 OHLCV + parquet 캐시
    ├── panel.py      # load_panel(): 다종목 횡단면 패널 (Part III 토대)
    ├── requirements.txt
    └── _cache/       # 다운로드 캐시 (gitignored)
```

## 노트북 ↔ 이론 매핑

각 노트북은 같은 슬러그의 `content/<part>/<slug>.md`와 짝이다. 노트의 손계산을 노트북이 코드로 재현해 `assert`로 맞춘다. 전체 로드맵은 루트 `README.md` 참고.

| 파트 | 무엇을 보는가 |
|---|---|
| `statistics/` | 분포·검정·상관·시계열·회귀·부트스트랩 (측정과 의심의 도구) |
| `trading/` | 데이터·수익률·성과지표·백테스트·과최적화·사이징 |
| `alpha/` | 횡단면 신호·IC·Grinold IR·멀티팩터·비용/캐파시티 + 캡스톤 |

## 헬퍼

- `shared/data.py` `load_prices(ticker, start, end)`: 단일 종목 OHLCV. 노트북 첫 셀에서 `lab/shared`를 `sys.path`에 추가 후 `from data import load_prices`.
- `shared/panel.py` `load_panel(tickers=None, start, field)`: 다종목 date × ticker 패널(Part III). `field='volume'`로 거래량도. 네트워크 없으면 시드 고정 합성 패널로 폴백(라벨 출력). `UNIVERSE`(섹터 분산 30종목), `SECTOR` 제공.

## 원칙

- 노트북은 위에서 아래로 한 번에 실행되도록 유지 (Run All). 셀 순서 의존 금지.
- 시드 고정 (`np.random.default_rng(42)`)으로 재현성 확보.
- 마지막 셀은 항상 함정 점검 체크리스트 (룩어헤드/과최적화/거래비용).
