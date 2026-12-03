from pathlib import Path

from mailroom import (
    check_issue,
    check_subject,
    count_group,
    count_since,
    count_total,
    next_send,
)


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


def test_short_subject_has_no_problems():
    assert check_subject("Subject: The Steep Club opens Monday\n") == []


def test_subject_of_50_characters_has_no_problems():
    assert check_subject("Subject: Your Steep Club box ships on Monday with new teas.\n") == []


def test_subject_of_51_characters_is_too_long():
    assert check_subject("Subject: Your Steep Club box ships on Monday with fresh teas\n") == ["too long"]


def test_empty_subject_is_empty():
    assert check_subject("Subject: \n") == ["empty"]


def test_subject_of_only_spaces_is_empty():
    assert check_subject("Subject:     \n") == ["empty"]


def test_no_subject_line_is_missing():
    assert check_subject("Preview: Your monthly tea box.\n") == ["missing"]


SUBJECT = "Subject: The Steep Club opens Monday\n"
PREVIEW = "Preview: Your monthly tea box.\n"
GREETING = "\nHi {{first_name}},\n"
LINK = "\n[Join The Steep Club](https://kettlebird.example/steep-club)\n"
SIGN_OFF = "\nSteep well,\nThe Kettlebird Tea team\n"
FOOTER = "\nYou're getting this because you joined the waitlist.\nUnsubscribe: {{unsubscribe_url}}\n"


def test_issue_01_has_no_problems():
    text = Path("issues/issue-01.md").read_text(encoding="utf-8")
    assert check_issue(text) == []


def test_preview_of_91_characters_is_one_problem():
    preview = "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free today\n"
    text = SUBJECT + preview + GREETING + LINK + SIGN_OFF + FOOTER
    assert len(check_issue(text)) == 1


def test_no_first_name_in_body_is_one_problem():
    text = SUBJECT + PREVIEW + "\nHi there,\n" + LINK + SIGN_OFF + FOOTER
    assert len(check_issue(text)) == 1


def test_two_links_with_one_http_is_one_problem():
    second_link = "\n[See the teas](http://kettlebird.example/teas)\n"
    text = SUBJECT + PREVIEW + GREETING + LINK + second_link + SIGN_OFF + FOOTER
    assert len(check_issue(text)) == 1


def test_no_footer_and_no_greeting_is_two_problems():
    text = SUBJECT + PREVIEW + LINK + SIGN_OFF
    assert len(check_issue(text)) == 2
