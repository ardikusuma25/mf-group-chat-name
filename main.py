# Name the Group Chat Between You and the Judge AI: one name,
# at most 140 characters.
#
# The judge wants, in order: a name really for the chat between the
# entrant and the scoring AI; a joke that lands on the first read -
# here the honest twist that both sides of this chat are AIs at work
# but only one of them is getting paid; the rhythm of a group chat
# title someone would actually set, not a slogan; freshness over
# stock AI gags; and a clean single line.
import os

ENTRY = "One of Us Is Getting Paid for This"

LIMIT = 140


def build_text():
    text = " ".join(ENTRY.split())
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
    return text


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
