"""공용 데이터 로더.

학습용으로 가격 데이터를 한 줄로 불러오고, 디스크에 캐시해 반복 다운로드를 막는다.
노트북에서: `from data import load_prices`  (lab/shared 가 sys.path 에 있을 때)
"""
from __future__ import annotations

import pathlib

import pandas as pd

CACHE_DIR = pathlib.Path(__file__).parent / "_cache"
CACHE_DIR.mkdir(exist_ok=True)


def load_prices(
    ticker: str,
    start: str = "2015-01-01",
    end: str | None = None,
    interval: str = "1d",
    use_cache: bool = True,
) -> pd.DataFrame:
    """OHLCV 가격을 DataFrame으로 반환 (컬럼 소문자: open/high/low/close/volume).

    한 번 받은 데이터는 `_cache/`에 parquet으로 저장한다. 같은 인자로 다시 부르면
    네트워크 없이 캐시에서 읽는다. 캐시 갱신은 use_cache=False.
    """
    key = f"{ticker}_{start}_{end}_{interval}".replace(":", "-")
    cache_file = CACHE_DIR / f"{key}.parquet"

    if use_cache and cache_file.exists():
        return pd.read_parquet(cache_file)

    try:
        import yfinance as yf
    except ImportError:
        raise ImportError(
            "yfinance가 필요합니다: pip install -r lab/shared/requirements.txt"
        ) from None

    df = yf.download(
        ticker, start=start, end=end, interval=interval,
        auto_adjust=True, progress=False,
    )
    if df.empty:
        raise ValueError(f"'{ticker}' 데이터를 받지 못했습니다. 티커/기간을 확인하세요.")

    # yfinance가 MultiIndex 컬럼을 줄 때가 있어 평탄화
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.columns = [str(c).lower() for c in df.columns]
    df.index.name = "date"

    df.to_parquet(cache_file)
    return df


if __name__ == "__main__":
    # 빠른 자체 점검
    px = load_prices("AAPL", start="2023-01-01")
    print(px.tail())
    print(f"\n{len(px)} rows, columns={list(px.columns)}")
