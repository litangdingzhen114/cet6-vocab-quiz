# CET-6 Vocab Quiz

A tiny command-line vocabulary trainer for the Chinese College English Test Band 6 (CET-6), built during **MLH Global Hack Week: Open Source Week**.

I am sitting the CET-6 exam this December, so I built the study tool I actually needed: a zero-dependency Python quiz that drills 50 high-frequency CET-6 words in multiple-choice rounds, with example sentences and an end-of-round review list for the words I got wrong.

## Features

- 50 high-frequency CET-6 words with Chinese meanings and example sentences
- Two modes: English → Chinese (default) and Chinese → English (`--reverse`)
- Custom round length (`--n`)
- Instant feedback, score summary, and a "words to review" list after each round
- Pure Python standard library — no dependencies, runs anywhere Python 3 runs

## Run it

```bash
python3 quiz.py            # 10 questions, English -> Chinese
python3 quiz.py --n 20     # 20-question round
python3 quiz.py --reverse  # Chinese -> English
```

Type `a` / `b` / `c` / `d` to answer, or `q` to quit early.

## Example

```
=== CET-6 Vocab Quiz (English -> Chinese) ===
10 questions. Type a/b/c/d, or q to quit.

[1/10] anticipate
    a. 放弃；抛弃
    b. 预期；期待
    c. 容纳；使适应
    d. 模棱两可的；含糊的
Your answer: b
Correct!
```

## License

MIT
