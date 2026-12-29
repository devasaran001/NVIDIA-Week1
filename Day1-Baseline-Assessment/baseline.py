import random


QUESTIONS = [
    (
        'Which type represents 3.5?',
        'float',
        (
            'int',
            'str',
        ),
    ),
    (
        'What does input() return in Python 3?',
        'str',
        (
            'int',
            'bool',
        ),
    ),
    (
        "What is int('12') + 2?",
        '14',
        (
            '122',
            '10',
        ),
    ),
    (
        'Which is a Boolean value?',
        'False',
        (
            '0.5',
            "'yes'",
        ),
    ),
    (
        'How many values does range(4) yield?',
        '4',
        (
            '3',
            '5',
        ),
    ),
    (
        'What is the mean of 3, 6 and 9?',
        '6',
        (
            '9',
            '18',
        ),
    ),
    (
        'Which operator requires both conditions to be true?',
        'and',
        (
            'or',
            'not',
        ),
    ),
    (
        'What is 7 % 2?',
        '1',
        (
            '3',
            '0',
        ),
    ),
]


def ask_question(number, question):
    prompt, correct, alternatives = question
    choices = [correct, *alternatives]
    random.shuffle(choices)

    print(f"{number}. {prompt}")
    options = dict(zip("ABC", choices))
    for letter, choice in options.items():
        print(f"  {letter}. {choice}")

    answer = input("Choose A, B or C: ").strip().upper()
    while answer not in options:
        answer = input("Please enter A, B or C: ").strip().upper()

    return options[answer] == correct


def print_summary(results):
    print("=== Baseline Summary ===")
    print(f"Total: {sum(results)}/{len(results)}")

    for number, correct in enumerate(results, 1):
        print(f"Q{number:02}", "Correct" if correct else "Review")


def run_quiz():
    results = []
    for number, question in enumerate(QUESTIONS, 1):
        correct = ask_question(number, question)
        results.append(correct)

    print_summary(results)
    return results


if __name__ == "__main__":
    results = run_quiz()
