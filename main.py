# One out-of-office auto-reply line, written to entry.txt.
# The joke: brutally honest about ignoring email, then offers an
# "emergency" procedure that is just panicking quietly until Monday.
import os

REPLY = (
    "I am out of office until Monday, bravely ignoring email from a "
    "beach chair; for emergencies, please panic quietly, in an "
    "orderly fashion, and email again on Monday."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REPLY)
    # The gate caps the line at 200 characters; this one is 164.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
