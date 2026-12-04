import random
import time

SENTENCES = [
    "The quick brown fox jumps over the lazy dog near the riverbank.",
    "Python makes building terminal applications clean, fast, and readable.",
    "Consistent daily practice is the most reliable way to improve typing speed.",
    "A good programmer writes code that humans can easily read and maintain.",
    "Debugging is twice as hard as writing the code in the first place.",
    "Version control helps developers track changes and collaborate safely.",
    "Small steps every day lead to massive progress over a few months.",
    "Always test your edge cases before pushing your final code to GitHub.",
]


def calculate_accuracy(target: str, typed: str) -> float:
    """Compare typed characters against target characters."""
    if not typed:
        return 0.0

    correct_chars = sum(
        1 for target_char, typed_char in zip(target, typed) if target_char == typed_char
    )
    total_compared = max(len(target), len(typed))
    return (correct_chars / total_compared) * 100


def run_typing_test() -> None:
    sentence = random.choice(SENTENCES)

    print("\n=== PYTHON TYPING SPEED TEST ===")
    print("Type the following sentence as fast and accurately as you can:\n")
    print(f"  \"{sentence}\"\n")
    input("Press ENTER when you are ready to start...")

    print("\nStart typing now:\n")
    start_time = time.perf_counter()
    typed_text = input("> ")
    end_time = time.perf_counter()

    elapsed_seconds = end_time - start_time
    elapsed_minutes = elapsed_seconds / 60

    # Standard WPM formula: (total typed characters / 5) / minutes
    gross_wpm = (len(typed_text) / 5) / elapsed_minutes if elapsed_minutes > 0 else 0
    accuracy = calculate_accuracy(sentence, typed_text)
    net_wpm = gross_wpm * (accuracy / 100)

    print("\n--- RESULTS ---")
    print(f"Time taken : {elapsed_seconds:.2f} seconds")
    print(f"Accuracy   : {accuracy:.1f}%")
    print(f"Gross WPM  : {gross_wpm:.1f}")
    print(f"Net WPM    : {net_wpm:.1f}")


if __name__ == "__main__":
    while True:
        run_typing_test()
        again = input("\nTry another sentence? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break