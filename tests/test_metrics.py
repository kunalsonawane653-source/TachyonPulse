from tachyonpulse.metrics import percentile, summarize


def test_percentile():
    values = [10, 20, 30, 40, 50]

    assert percentile(values, 50) == 30


def test_summary():
    result = summarize([10, 20, 30, 40, 50])

    assert result["count"] == 5
    assert result["mean"] == 30
    assert result["p50"] == 30


def test_empty_summary():
    result = summarize([])

    assert result["count"] == 0
    assert result["p95"] == 0