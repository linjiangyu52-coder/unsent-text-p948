"""Write the one unsent text message to /output/entry.txt.

The entry is a single sentence: a text its maker typed out more than
once and never sent, to someone they no longer talk to.
"""

import os
import tempfile

MESSAGE = (
    "hey, I know we don't talk anymore, but your mom still waves at me "
    "at the grocery store and I never know if I'm allowed to wave back"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(message: str) -> str:
    """Return the message unchanged, or raise if it breaks the gate."""
    text = message.strip()
    if not text:
        raise ValueError("the message is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the message is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("the message must be one line, like a real text")
    endings = [ch for ch in text if ch in ".!?"]
    if len(endings) > 1:
        raise ValueError("the message must stay a single sentence")
    return text


def write_entry(message: str, path: str = OUTPUT_PATH) -> None:
    """Write the message to path, replacing any previous entry whole."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(message)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main() -> None:
    write_entry(validate(MESSAGE))


if __name__ == "__main__":
    main()
