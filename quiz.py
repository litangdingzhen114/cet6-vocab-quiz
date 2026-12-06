#!/usr/bin/env python3
"""CET-6 Vocab Quiz — a tiny command-line vocabulary trainer.

Built for Global Hack Week: Open Source Week.
Pure Python standard library, no dependencies.

Usage:
    python3 quiz.py            # 10-question round, English -> Chinese
    python3 quiz.py --n 20     # custom round length
    python3 quiz.py --reverse  # Chinese -> English
"""

import argparse
import random
import sys

WORDS = [
    ("abandon", "放弃；抛弃", "He had to abandon his car in the snow."),
    ("abundant", "丰富的；充裕的", "The region has abundant natural resources."),
    ("accommodate", "容纳；使适应", "The hotel can accommodate up to 500 guests."),
    ("accumulate", "积累；积聚", "Dust had accumulated on the shelves."),
    ("accurate", "精确的；准确的", "The report gives an accurate description of the situation."),
    ("acknowledge", "承认；致谢", "He acknowledged that he had made a mistake."),
    ("acquire", "获得；习得", "She acquired a taste for coffee while studying abroad."),
    ("adequate", "足够的；适当的", "The supply is adequate to meet the demand."),
    ("advocate", "提倡；拥护者", "He advocates reducing plastic waste."),
    ("ambiguous", "模棱两可的；含糊的", "His reply was ambiguous and confused everyone."),
    ("anticipate", "预期；期待", "We anticipate a rise in sales next quarter."),
    ("apparent", "明显的；表面上的", "It was apparent that she was unhappy."),
    ("appreciate", "感激；欣赏；增值", "I really appreciate your help with the move."),
    ("approach", "方法；接近", "We need a new approach to this problem."),
    ("appropriate", "适当的；合适的", "Wear appropriate clothing for the interview."),
    ("assume", "假定；承担", "I assume you have read the instructions."),
    ("assure", "向……保证；使确信", "I can assure you that the data is safe."),
    ("attach", "附上；使依附", "Please attach the file to your email."),
    ("available", "可获得的；有空的", "The book is available in the library."),
    ("aware", "意识到的；知道的", "Are you aware of the risks involved?"),
    ("beneficial", "有益的；有利的", "Regular exercise is beneficial to your health."),
    ("candidate", "候选人；应试者", "She is a strong candidate for the position."),
    ("capacity", "能力；容量", "The stadium has a capacity of 60,000."),
    ("challenge", "挑战；质疑", "The exam was a real challenge for him."),
    ("characteristic", "特征；特有的", "Patience is a characteristic of a good teacher."),
    ("commit", "致力于；承诺；犯罪", "He committed himself to finishing the project."),
    ("community", "社区；社会", "The local community raised money for the school."),
    ("compare", "比较；对比", "Compare the prices before you buy."),
    ("compete", "竞争；参加比赛", "Small shops must compete with big supermarkets."),
    ("complex", "复杂的；综合体", "The issue is far more complex than it looks."),
    ("component", "组成部分；部件", "Trust is a key component of any relationship."),
    ("concentrate", "集中注意力；专心", "I can't concentrate with all this noise."),
    ("concept", "概念；观念", "The concept of time travel fascinates many people."),
    ("concern", "担忧；涉及", "There is growing concern about air pollution."),
    ("conclude", "得出结论；结束", "The study concludes that sleep affects memory."),
    ("concrete", "具体的；混凝土的", "Can you give me a concrete example?"),
    ("conduct", "进行；行为", "The survey was conducted last spring."),
    ("confidence", "信心；信任", "She spoke with confidence during the presentation."),
    ("confirm", "确认；证实", "Please confirm your booking by Friday."),
    ("conflict", "冲突；矛盾", "Their schedules conflict, so we must reschedule."),
    ("consequence", "结果；后果", "He didn't think about the consequences of his actions."),
    ("considerable", "相当大的；可观的", "The project took a considerable amount of time."),
    ("consistent", "一致的；持续的", "Her grades are consistent throughout the year."),
    ("consume", "消耗；消费", "The car consumes a lot of fuel."),
    ("contemporary", "当代的；同时代的", "The museum exhibits contemporary art."),
    ("contribute", "贡献；促成", "Everyone contributed to the success of the event."),
    ("convenient", "方便的；便利的", "Online shopping is convenient for busy people."),
    ("conventional", "传统的；常规的", "He has very conventional tastes in music."),
    ("convince", "说服；使确信", "She convinced me to join the club."),
    ("cooperate", "合作；配合", "The two companies decided to cooperate."),
]


def build_question(word, reverse, rng):
    """Return (prompt, options, answer_index)."""
    others = rng.sample([w for w in WORDS if w != word], 3)
    if reverse:
        prompt = word[1]
        correct = word[0]
        options = [w[0] for w in others] + [correct]
    else:
        prompt = word[0]
        correct = word[1]
        options = [w[1] for w in others] + [correct]
    rng.shuffle(options)
    return prompt, options, options.index(correct)


def run_quiz(n_questions, reverse, input_fn=input, out=print):
    rng = random.Random()
    deck = rng.sample(WORDS, min(n_questions, len(WORDS)))
    score = 0
    mistakes = []
    mode = "Chinese -> English" if reverse else "English -> Chinese"
    out(f"\n=== CET-6 Vocab Quiz ({mode}) ===")
    out(f"{len(deck)} questions. Type a/b/c/d, or q to quit.\n")
    for i, word in enumerate(deck, 1):
        prompt, options, answer = build_question(word, reverse, rng)
        out(f"[{i}/{len(deck)}] {prompt}")
        for j, opt in enumerate(options):
            out(f"    {'abcd'[j]}. {opt}")
        while True:
            choice = input_fn("Your answer: ").strip().lower()
            if choice == "q":
                out("\nQuiz stopped early.")
                return score, i - 1, mistakes
            if choice in "abcd" and len(choice) == 1:
                break
            out("Please enter a, b, c or d.")
        if "abcd".index(choice) == answer:
            out("Correct!\n")
            score += 1
        else:
            right = "abcd"[answer]
            out(f"Wrong — the answer is {right}. {options[answer]}")
            out(f"Example: {word[2]}\n")
            mistakes.append(word)
    return score, len(deck), mistakes


def main(argv=None):
    parser = argparse.ArgumentParser(description="CET-6 vocabulary quiz")
    parser.add_argument("--n", type=int, default=10, help="questions per round (default 10)")
    parser.add_argument("--reverse", action="store_true", help="Chinese -> English mode")
    args = parser.parse_args(argv)

    try:
        score, total, mistakes = run_quiz(args.n, args.reverse)
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
        return 0
    if total:
        print(f"=== Result: {score}/{total} ({score * 100 // total}%) ===")
    if mistakes:
        print("\nWords to review:")
        for en, zh, example in mistakes:
            print(f"  - {en}: {zh}  ({example})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
