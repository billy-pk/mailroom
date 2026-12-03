from mailroom import count_group, count_since, count_total, next_send


def test_counts_all_subscribers():
    assert count_total() == 24


def test_counts_tea_curious_subscribers():
    assert count_group("tea-curious") == 8


def test_counts_gift_buyers_subscribers():
    assert count_group("gift-buyers") == 8


def test_counts_daily_drinkers_subscribers():
    assert count_group("daily-drinkers") == 8


def test_counts_subscribers_who_joined_in_last_30_days():
    assert count_since("2026-11-20", 30) == 7


def test_next_send_after_2026_11_20_is_2026_12_07():
    assert next_send("2026-11-20") == "2026-12-07"


def test_next_send_after_2026_12_07_is_2027_01_04():
    assert next_send("2026-12-07") == "2027-01-04"
