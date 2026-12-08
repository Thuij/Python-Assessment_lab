import re
from collections import Counter


# 1. Count how many times a specific word appears
def count_specific_word(text, search_word):
    words = re.findall(r"\b\w+\b", text.lower())
    return words.count(search_word.lower())


# 2. Identify the most common word
def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    most_common = word_counts.most_common(1)

    return most_common[0][0]


# 3. Calculate the average length of words
def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    return float(total_length / len(words))


# 4. Count the number of paragraphs
def count_paragraphs(text):
    paragraphs = [p for p in text.strip().split("\n\n") if p.strip()]
    return len(paragraphs)


# 5. Count the number of sentences
def count_sentences(text):
    sentences = re.findall(r"[.!?]+(?:[\"')\]]*)?(?=\s|$)", text)
    return len(sentences)


# Main program
if __name__ == "__main__":

    # Replace this sample text with the assigned news article.
    news_article = """
    Technology is changing the world at a rapid pace.
    Artificial intelligence is becoming increasingly popular.

    Many companies are investing in artificial intelligence.
    Technology helps businesses improve their productivity.
    """

    print("NEWS ARTICLE TEXT ANALYSIS")
    print("--------------------------")

    # Ask the user for a word to search
    search_word = input("Enter a word to count: ")

    # Display analysis results
    print("\nANALYSIS RESULTS")
    print("--------------------------")

    print("Specific word count:",
          count_specific_word(news_article, search_word))

    print("Most common word:",
          identify_most_common_word(news_article))

    print("Average word length:",
          round(calculate_average_word_length(news_article), 2))

    print("Number of paragraphs:",
          count_paragraphs(news_article))

    print("Number of sentences:",
          count_sentences(news_article))

    # While loop example
    counter = 1
    while counter <= 3:
        print("Analysis completed successfully.")
        counter += 1

    # For loop example
    analysis_tasks = [
        "Word count",
        "Most common word",
        "Average word length",
        "Paragraph count",
        "Sentence count"
    ]

    print("\nCompleted Analysis Tasks:")
    for task in analysis_tasks:
        print("-", task)

    # If/else conditional example
    if count_sentences(news_article) > 0:
        print("\nThe article contains sentences.")
    else:
        print("\nThe article does not contain any sentences.")