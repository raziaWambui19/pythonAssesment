import re


def read_article(file_name):
    """Read the news article from a text file."""
    try:
        with open(file_name, "r", encoding="utf-8") as article_file:
            return article_file.read()
    except FileNotFoundError:
        print(
            f"Error: '{file_name}' was not found. "
            "Save the news article as a text file in the same folder."
        )
        return ""


def count_specific_word(text, word):
    """Count occurrences of a specified word, ignoring letter case."""
    if not word.strip():
        return 0
    # Substring count, as requested in the assessment rubric.
    return text.lower().count(word.lower())


def identify_most_common_word(text):
    """Find the most frequently used word using regular expressions."""
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

    if not words:
        return "No words found", 0

    word_counts = {}

    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common = max(word_counts, key=word_counts.get)

    return most_common, word_counts[most_common]

def calculate_average_word_length(text):
    """Calculate average word length, excluding punctuation and symbols."""
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text)
    if len(words) == 0:
        return 0.0

    total_characters = 0
    for word in words:
        clean_word = re.sub(r"[^a-zA-Z0-9]", "", word)
        total_characters += len(clean_word)

    return total_characters / len(words)


def count_paragraphs(text):
    """Count non-empty paragraphs separated by blank lines."""
    if not text.strip():
        return 0
    paragraphs = re.split(r"\n\s*\n", text.strip())
    return sum(1 for paragraph in paragraphs if paragraph.strip())


def count_sentences(text):
    """Count sentences ending in a period, exclamation mark, or question mark."""
    sentences = re.findall(r"[^.!?]+[.!?]+", text)
    return len(sentences)


def main():
    print("NEWS ARTICLE TEXT ANALYSIS")
    print("--------------------------")

    file_name = input(
        "Enter the article text filename (press Enter for news_article.txt): "
    ).strip()
    if not file_name:
        file_name = "news_article.txt"

    article_text = read_article(file_name)
    if not article_text.strip():
        print("No article text was loaded. Please check the file and try again.")
        return

    while True:
        print("\nChoose a text analysis option:")
        print("1. Count a specific word")
        print("2. Find the most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Display all analysis results")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            word = input("Enter the word to count: ").strip()
            if word:
                count = count_specific_word(article_text, word)
                print(f"The substring '{word}' appears {count} time(s).")
            else:
                print("Please enter a word.")

        elif choice == "2":
            word, count = identify_most_common_word(article_text)
            print(f"Most common word: '{word}' ({count} occurrence(s))")

        elif choice == "3":
            average = calculate_average_word_length(article_text)
            print(f"Average word length: {average:.2f} characters")

        elif choice == "4":
            print(f"Number of paragraphs: {count_paragraphs(article_text)}")

        elif choice == "5":
            print(f"Number of sentences: {count_sentences(article_text)}")

        elif choice == "6":
            word = input("Enter the specific word to count: ").strip()
            if not word:
                print("A word is required for the specific-word count.")
                continue

            specific_count = count_specific_word(article_text, word)
            common_word, common_count = identify_most_common_word(article_text)
            average_length = calculate_average_word_length(article_text)

            print("\nNEWS ARTICLE ANALYSIS RESULTS")
            print("-----------------------------")
            print(f"Occurrences of '{word}': {specific_count}")
            print(f"Most common word: '{common_word}' ({common_count} occurrence(s))")
            print(f"Average word length: {average_length:.2f} characters")
            print(f"Number of paragraphs: {count_paragraphs(article_text)}")
            print(f"Number of sentences: {count_sentences(article_text)}")

        elif choice == "7":
            print("Thank you for using the News Article Text Analysis program.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
