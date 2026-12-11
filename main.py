"""A short letter to a friend after their first crypto mistake.

Craft notes: one named friend, one exact 1:12 a.m. text, one sum of
rent money, and one lesson only -- never move money while trying to
outrun shame. The writer's own first mistake is admitted in a single
scene (forty-seven refreshes) instead of a stack of advice, and the
ending lands on something already done at 8:03 this morning, not on
a promise that things will somehow feel better later.
"""

import os

LETTER = """Dear Sam,

At 1:12 a.m. you texted, "I think I just sent my rent to a stranger." $612 to a fake support account, hands shaking. I know that silence. In 2019 I sent $430 without the memo and refreshed forty-seven times, as if staring could pull it back.

My one lesson: it wasn't stupidity. It was moving money while trying to outrun shame. Now, when my heart pounds, nothing moves for ten minutes, and I call a person before touching a button. Borrow that.

I already called Mrs. Chen at 8:03. She moved your rent to Friday and waived the $35 fee. The dumplings by your door are still warm, the third batch this year. At seven I'll come over and we'll write the rule on your fridge.

Love, Jo"""


def main() -> None:
    """Print the letter and write it to /output/entry.txt for judging."""
    print(LETTER)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LETTER)
    except OSError:
        # Local runs may have no writable /output; the printed letter
        # is still the exact entry text.
        pass


if __name__ == "__main__":
    main()
