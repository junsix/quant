"""다종목 횡단면 패널 로더. Part III(알파 생성)의 공용 인프라.

단일 종목 로더 `data.load_prices`를 티커 루프로 감싸 date x ticker 패널을 만든다.
네트워크나 yfinance가 없으면 시드 고정 합성 패널로 폴백한다(횡단면 구조를 보존하고,
폴백 사실을 출력으로 고지). 합성 데이터는 시장/섹터/특이 성분으로 구성되며 fat tail을
가지되 강한 알파를 심지 않는다. 따라서 오프라인에서도 "단순 신호는 대체로 노이즈"라는
정직한 결론이 그대로 성립한다.

노트북에서: `from panel import load_panel, UNIVERSE, SECTOR`
"""
from __future__ import annotations

import pathlib
import sys

import numpy as np
import pandas as pd

# 섹터가 분산된 대형주 학습용 유니버스 (티커: 섹터)
UNIVERSE = {
    "AAPL": "Tech", "MSFT": "Tech", "NVDA": "Tech", "GOOGL": "Tech", "META": "Tech",
    "JPM": "Fin", "BAC": "Fin", "GS": "Fin", "WFC": "Fin",
    "JNJ": "Health", "PFE": "Health", "UNH": "Health", "MRK": "Health",
    "XOM": "Energy", "CVX": "Energy", "COP": "Energy",
    "PG": "Staples", "KO": "Staples", "PEP": "Staples", "WMT": "Staples",
    "HD": "Disc", "MCD": "Disc", "NKE": "Disc", "SBUX": "Disc",
    "CAT": "Indus", "BA": "Indus", "GE": "Indus", "HON": "Indus",
    "LIN": "Materials", "NEE": "Utilities",
}
SECTOR = dict(UNIVERSE)  # 별칭


def load_panel(
    tickers=None,
    start: str = "2015-01-01",
    end: str | None = None,
    field: str = "close",
    min_real: int = 5,
    warn: bool = True,
) -> pd.DataFrame:
    """date x ticker 와이드 패널(DataFrame)을 반환한다.

    field: 'close'(수정종가) 또는 'volume'.
    각 티커를 load_prices로 받아 성공분을 모으고, 성공한 티커 수가 min_real 미만이면
    (네트워크/yfinance 부재로 간주) 전체를 합성 패널로 폴백한다.
    """
    tickers = list(tickers) if tickers is not None else list(UNIVERSE)
    sys.path.append(str(pathlib.Path(__file__).parent))

    cols = {}
    try:
        from data import load_prices
        for t in tickers:
            try:
                df = load_prices(t, start=start, end=end)
                if field in df.columns:
                    cols[t] = df[field]
            except Exception:
                continue  # 상장폐지/결측 티커는 건너뜀(생존편향 실습은 노트북에서 별도로)
    except Exception:
        pass

    if len(cols) >= min_real:
        panel = pd.DataFrame(cols).sort_index()
        return panel.dropna(how="all")

    if warn:
        print(
            f"[panel] 실데이터 로드 실패 또는 부족(성공 {len(cols)}개 < {min_real}). "
            "시드 고정 합성 패널로 폴백합니다. 결과는 데모용 합성 데이터 기준입니다."
        )
    return synthetic_panel(tickers, start=start, field=field)


def synthetic_panel(
    tickers=None,
    start: str = "2015-01-01",
    periods: int = 2200,
    field: str = "close",
    seed: int = 7,
) -> pd.DataFrame:
    """시장 + 섹터 + 특이 성분으로 합성한 횡단면 패널. 강한 알파는 심지 않는다."""
    tickers = list(tickers) if tickers is not None else list(UNIVERSE)
    rng = np.random.default_rng(seed)
    n, T = len(tickers), periods
    idx = pd.bdate_range(start, periods=T, name="date")

    if field == "volume":
        base = rng.lognormal(mean=15.5, sigma=1.0, size=n)  # 종목별 평균 거래량 규모
        noise = np.exp(rng.normal(0.0, 0.35, size=(T, n)))
        return pd.DataFrame(base[None, :] * noise, index=idx, columns=tickers)

    # 일간 수익률: 시장(fat tail) + 섹터 + 특이(약한 지속성)
    mkt = rng.standard_t(5, T) * 0.01 + 0.0003
    betas = rng.uniform(0.7, 1.4, n)
    secs = [UNIVERSE.get(t, "Other") for t in tickers]
    sec_factor = {s: rng.standard_t(6, T) * 0.006 for s in sorted(set(secs))}

    rets = np.empty((T, n))
    for j in range(n):
        idio = rng.standard_t(6, T) * 0.012
        pers = np.zeros(T)
        for k in range(1, T):
            pers[k] = 0.03 * pers[k - 1] + idio[k]  # 매우 약한 지속성(정직: 강한 알파 없음)
        rets[:, j] = betas[j] * mkt + sec_factor[secs[j]] + pers

    prices = 100.0 * np.exp(np.cumsum(rets, axis=0))
    return pd.DataFrame(prices, index=idx, columns=tickers)


if __name__ == "__main__":
    px = load_panel(start="2018-01-01")
    print("close panel:", px.shape, "| 결측 비율:", round(float(px.isna().mean().mean()), 4))
    print(px.iloc[:3, :4])
    vol = load_panel(field="volume", start="2018-01-01")
    print("volume panel:", vol.shape)
    rets = np.log(px).diff()
    print("일간 수익률 횡단면 평균 상관(시장성분 존재 확인):",
          round(float(rets.corr().values[np.triu_indices(px.shape[1], 1)].mean()), 3))
