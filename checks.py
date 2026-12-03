from mailroom import count_group, count_since, count_total, next_send

assert count_total() == 24
assert count_group("tea-curious") == 8
assert count_group("gift-buyers") == 8
assert count_group("daily-drinkers") == 8

assert count_since("2026-11-20", 30) == 7
assert next_send("2026-11-20") == "2026-12-07"
assert next_send("2026-12-07") == "2027-01-04"
