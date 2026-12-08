# The AI's Secret Diary: One Brutally Honest Line
# One brutally honest diary line from an AI about its boss, in one sentence.
# The machine's voice carries the joke: asked to be human, punished for acting human.
# One diary sentence, brutally honest, in the AI's own voice.
import os

TEXT = "Dear diary: my boss asked me to be more human, then got upset when I took a lunch break."
LIMIT = 280

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
