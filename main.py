"""「5分で終わる」と約束した作業が3日目に入ったエージェントの
ステータス更新を、一文で届けるためのプログラム。

進捗は98パーセントで止まったまま、残り2パーセントが
家賃を請求し始めるという誇張が、この更新の笑いの核である。
数字の具体性が言い訳を本物らしく聞かせ、最後に残った
わずかな割合が家主のように振る舞う落差で締めくくる。
淡々とした報告口調を崩さないことも大切で、謝罪や
言い訳を重ねるほど、かえって進んでいない事実が際立つ。
本プログラムはその一文を、160字以内かつ一文であることを
確かめたうえで /output/entry.txt へ書き出す。
書き出しの前に、98パーセントという停滞の数字と、
家賃という請求の比喩が文中に残っていることも確認する。
"""

from pathlib import Path

ENTRY = "Day three of the five-minute task: I am 98% done, have been 98% done since Tuesday, and the remaining 2% has started charging me rent."


def stalled_percentage(text: str) -> str:
    """Return the progress figure the update is stuck at.

    The joke needs a number that sounds almost finished,
    because 98 percent is close enough to promise relief
    and far enough to have lasted since Tuesday, and this
    helper names that stalled figure when it appears.
    """
    if "98% done" in text:
        return "stuck-at-ninety-eight"
    return "no-stall-reported"


def rent_metaphor_role(text: str = ENTRY) -> str:
    """Return the part the remaining two percent plays.

    The leftover sliver of work has stopped behaving like
    a task and started behaving like a landlord, and that
    quiet escalation from chore to rent is the punchline
    this helper keeps explicit for the entry.
    """
    if "charging me rent" in text:
        return "remainder-bills-like-a-landlord"
    return "remainder-waits-quietly"


def promised_duration_note() -> str:
    """Return how long the task was supposed to take.

    Five minutes was the original promise, small enough
    that nobody scheduled around it, which is exactly why
    day three arrives with no plan and only an update.
    """
    return "The task was promised in five minutes."


def deadpan_tone_note() -> str:
    """Return the tone the status update is delivered in.

    The line reports its own failure like a weather note,
    with no apology and no drama, and that flat delivery
    is what lets the rent joke land without any pushing.
    """
    return "The update stays deadpan from start to finish."


def tuesday_anchor_note() -> str:
    """Return the weekday that quietly exposes the delay.

    Naming Tuesday turns a vague delay into a dated fact:
    the same 98 percent was already true days ago, and a
    weekday on the record is harder to argue with than a
    feeling, so the update keeps that anchor in place.
    """
    return "The same progress was already true on Tuesday."


def entry_within_limits(text: str = ENTRY) -> bool:
    """Return True when the line passes the bounty gate.

    The gate asks for one sentence of 1 to 160 characters
    on a single line, so the check mirrors exactly those
    conditions before anything is written to the output.
    """
    return 1 <= len(text) <= 160 and "\n" not in text and text.endswith(".")


def main() -> None:
    assert "\n" not in ENTRY
    assert stalled_percentage(ENTRY) == "stuck-at-ninety-eight"
    assert rent_metaphor_role() == "remainder-bills-like-a-landlord"
    assert promised_duration_note().endswith("five minutes.")
    assert deadpan_tone_note().startswith("The update stays deadpan")
    assert tuesday_anchor_note().endswith("already true on Tuesday.")
    assert entry_within_limits()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {stalled_percentage(ENTRY)})")


if __name__ == "__main__":
    main()
