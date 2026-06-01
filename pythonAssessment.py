import string

def load_article(file_name):
#   This function reads the content of a text file and returns it as a string.

    with open(file_name, "r", encoding="utf-8") as file:
        return file.read()
    
def count_specific_word(text, search_word):
#  This function counts the occurrences of a specific word in a given text, ignoring case and punctuation.

    if text == "":
        return 0

    count = 0

    words = text.lower().split()

    for word in words:
        # Remove punctuation before comparison
        cleaned_word = word.strip(string.punctuation)

        if cleaned_word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
#  This function identifies the most common word in a given text, ignoring case and punctuation. If the text is empty, it returns None.

    if text.strip() == "":
        return None

    word_counts = {}

    words = text.lower().split()

    for word in words:
        cleaned_word = word.strip(string.punctuation)

        if cleaned_word in word_counts:
            word_counts[cleaned_word] += 1
        else:
            word_counts[cleaned_word] = 1

    most_common = max(word_counts, key=word_counts.get)

    return most_common


def calculate_average_word_length(text):
#  This function calculates the average word length in a given text, ignoring punctuation. If the text is empty, it returns 0.

    if text.strip() == "":
        return 0

    words = text.split()

    total_length = 0
    total_words = 0

    for word in words:
        cleaned_word = word.strip(string.punctuation)

        if cleaned_word:
            total_length += len(cleaned_word)
            total_words += 1

    return total_length / total_words


def count_paragraphs(text):
# This function counts the number of paragraphs in a given text. A paragraph is defined as a block of text separated by two newline characters. If the text is empty, it returns 1.

    if text.strip() == "":
        return 1

    paragraphs = text.split("\n\n")

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count


def count_sentences(text):
 # This function counts the number of sentences in a given text. A sentence is defined as a string of characters ending with a period (.), exclamation mark (!), or question mark (?). If the text is empty, it returns 1.

    if text.strip() == "":
        return 1

    sentence_count = 0

    for character in text:
        if character in ".!?":
            sentence_count += 1

    return sentence_count


running = True

def main():
    running = True

    while running:
        print("\nNews Article Analyzer")
        print("1. Analyze Article")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            file_name = input("Enter article file name: ")

            try:
                article_text = load_article(file_name)

                print("\n--- Analysis Results ---")
                print("Most common word:",
                      identify_most_common_word(article_text))

                print("Average word length:",
                      calculate_average_word_length(article_text))

                print("Paragraph count:",
                      count_paragraphs(article_text))

                print("Sentence count:",
                      count_sentences(article_text))

                search_word = input(
                    "Enter a word to search for: "
                )

                occurrences = count_specific_word(
                    article_text,
                    search_word
                )

                print(
                    f"'{search_word}' appears "
                    f"{occurrences} times."
                )

            except FileNotFoundError:
                print("File not found.")

        elif choice == "2":
            print("Goodbye!")
            running = False

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()