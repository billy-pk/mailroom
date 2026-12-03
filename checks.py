from mailroom import count_group, count_total

assert count_total() == 24
assert count_group("tea-curious") == 8
assert count_group("gift-buyers") == 8
assert count_group("daily-drinkers") == 8
