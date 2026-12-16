from tachyonpulse.collector import EventCollector
from tachyonpulse.models import ProfileEvent


def make_event():
    return ProfileEvent(
        name="test",
        kind="async",
        start_ns=100,
        end_ns=200,
        duration_ns=100,
    )


def test_add_event():
    collector = EventCollector()
    collector.add(make_event())

    assert len(collector) == 1


def test_clear_events():
    collector = EventCollector()
    collector.add(make_event())
    collector.clear()

    assert len(collector) == 0


def test_max_events():
    collector = EventCollector(max_events=2)

    for _ in range(3):
        collector.add(make_event())

    assert len(collector) == 2