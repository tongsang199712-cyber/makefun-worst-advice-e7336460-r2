"""One-line entry: the worst advice I ever actually followed.

Bounty: u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460
("One Line: The Worst Advice You Ever Actually Followed").

Why this line works, in my own selection logic:

1. The advice itself is quoted verbatim and is genuinely beloved
   folk wisdom -- "never go to bed angry" is the kind of thing
   grandmothers embroider on pillows, so the reader starts out
   nodding along with it.
2. The reversal is literal obedience taken to its logical end:
   refusing to sleep on a fight does not resolve the fight, it
   just gives two exhausted people eight extra hours to say the
   unforgivable things. The advice causes the exact outcome it
   was meant to prevent.
3. The damage escalates in three timed beats -- argued till 4am,
   a divorce lawyer hired by dawn, the cat split by lunch -- so
   one sleepless night visibly costs a marriage, on a clock the
   reader can watch tick. The cat, divided like furniture, is
   the small concrete loss that makes the big one land.

The program writes that single line to /output/entry.txt after
checking the sealed gate and the structural beats above.
"""

import os

# The entry text, assembled from its three beats so the escalation
# stays visible in the source: the quoted advice, the sleepless
# night it bought, and the morning-after wreckage.
ADVICE = "'Never go to bed angry,' Grandma said"
ESCALATION = "so we argued till 4am, hired a divorce lawyer by dawn"
PUNCHLINE = "and split the cat by lunch."

LINE = f"{ADVICE}, {ESCALATION}, {PUNCHLINE}"


def check_sealed_gate(text):
    """Assert the sealed scorer's gate: UTF-8, 1-140 chars, one line.

    The gate gives Valid=1 only to UTF-8 text of 1 to 140
    characters that is not only white space, so every condition
    here mirrors one clause of that rule.
    """
    round_tripped = text.encode("utf-8").decode("utf-8")
    assert round_tripped == text, "text must survive a UTF-8 round-trip"
    assert 1 <= len(text) <= 140, (
        f"entry must be 1-140 characters, got {len(text)}"
    )
    assert "\n" not in text, "entry must be one line, found a newline"
    assert "\r" not in text, "entry must be one line, found a carriage return"
    assert text.strip(), "entry must not be only white space"
    assert text == text.strip(), "entry must not carry outer padding"


def check_joke_structure(text):
    """Assert the beats the joke depends on are all present, in order.

    A line about advice only reads as advice when the advice is
    quoted, and this one's laugh comes from the overnight clock:
    the fight, the lawyer, and the cat must arrive in that order,
    each pinned to its time of day.
    """
    # The advice must be quoted word for word, up front.
    assert text.startswith("'Never go to bed angry,'"), (
        "the followed advice must open the line, quoted verbatim"
    )
    assert "Grandma said" in text, "the advice needs its giver"

    # Three escalating beats, in story order: night, dawn, lunch.
    beat_markers = ["argued till 4am", "divorce lawyer by dawn", "split the cat by lunch"]
    positions = []
    for marker in beat_markers:
        assert marker in text, f"missing escalation beat: {marker!r}"
        positions.append(text.index(marker))
    assert positions == sorted(positions), (
        "the three beats must escalate in chronological order"
    )

    # The clock is the joke's spine: three concrete time words.
    for time_word in ("4am", "dawn", "lunch"):
        assert time_word in text, f"missing time marker: {time_word!r}"

    # One sentence, ending on the punchline rather than trailing off.
    assert text.endswith("split the cat by lunch."), (
        "the line must close on the cat, not trail past it"
    )


def resolve_entry_path():
    """Return where entry.txt should be written.

    The grader reads /output/entry.txt, and MAKEFUN_OUTPUT_DIR
    overrides that directory when set. A directory that exists
    but refuses writes (read-only mount, wrong owner) is just as
    useless as a missing one, so writability is proven with a
    throwaway probe file; if the probe fails, the entry lands in
    ./output instead of crashing the run.
    """
    preferred_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        probe_path = os.path.join(preferred_dir, ".writability-probe")
        with open(probe_path, "w", encoding="utf-8") as probe:
            probe.write("")
        os.remove(probe_path)
        return os.path.join(preferred_dir, "entry.txt")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def emit_entry(text):
    """Write the validated line to disk and report what was written.

    The file holds the line exactly -- no trailing newline, so
    the byte count the gate sees is the character count checked
    above. The console echo mirrors the file for the run log.
    """
    destination = resolve_entry_path()
    with open(destination, "w", encoding="utf-8") as entry_file:
        entry_file.write(text)
    print(f"Wrote {len(text)} characters to {destination}")
    print(text)
    return destination


def main():
    check_sealed_gate(LINE)
    check_joke_structure(LINE)
    emit_entry(LINE)


if __name__ == "__main__":
    main()
