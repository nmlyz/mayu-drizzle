import os

ENTRY = (
    "Drizzle a teaspoon of black garlic oil over the hot noodles, "
    "its inky beads perfuming the steam with roasted garlic and "
    "lending the broth a silky, bitter-sweet, ramen-shop depth."
)


class GateError(RuntimeError):
    pass


def check_gate(text):
    if not text.strip():
        raise GateError("gate_empty: entry text is blank")
    if not 1 <= len(text) <= 180:
        raise GateError(f"gate_length: {len(text)} chars, need 1..180")
    if "\n" in text.strip() or "\r" in text:
        raise GateError("gate_one_line: entry must be a single line")
    if sum(text.count(mark) for mark in ".!?") != 1 or not text.endswith("."):
        raise GateError("gate_one_sentence: entry must be one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError("gate_utf8: entry text is not valid UTF-8") from exc


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise GateError("gate_readback: written bytes differ from entry")


if __name__ == "__main__":
    main()
