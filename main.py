import os

ENTRY = """Subject lines (pick one):
1. [Company]'s Tuesday launch
2. Peer cut no-shows 31% in 30 days
3. 17 leads leaked yesterday
4. Reply SEND for 2 minutes?

Hi [Name],

Saw [Company] [trigger: hired 3 reps Tuesday]. At that pace, slow first replies can leak 17 qualified leads a week, roughly $4,800 in pipeline gone before a rep ever calls.

A same-size peer cut missed first replies from 17 to 4 a week in 30 days, with no new headcount.

Reply SEND and I'll send a 2-minute teardown built only from your public pages. If it shows nothing, delete it and I won't follow up.

— Thanks for your time

Day-3 follow-up
Subject: Close the file today?
Quick bump: reply SEND for the 2-minute teardown, or NO and I'll close the file today. Either answer helps, and a NO ends it cleanly.

Rule: no dated trigger, no send. Swap only the bracketed facts, and keep every number honest.
"""


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        if configured.endswith(".txt"):
            return configured
        return os.path.join(configured, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
