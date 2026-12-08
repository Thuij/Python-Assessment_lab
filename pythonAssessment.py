def count_specific_word(text, word):
    count = 0
    for w in text.split():
        if w.strip(".,!?;:").lower() == word.lower():
            count += 1
    return count


def identify_most_common_word(text):
    words = text.split()
    if not words:
        return None

    word_counts = {}

    for word in words:
        word = word.strip(".,!?;:").lower()
        if word:
            if word in word_counts:
                word_counts[word] += 1
            else:
                word_counts[word] = 1

    most_common = None
    highest_count = 0

    for word in word_counts:
        if word_counts[word] > highest_count:
            highest_count = word_counts[word]
            most_common = word

    return most_common


def calculate_average_word_length(text):
    words = text.split()

    if not words:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word.strip(".,!?;:"))

    return total_length / len(words)


def count_paragraphs(text):
    paragraphs = text.split("\n\n")
    count = 0

    i = 0
    while i < len(paragraphs):
        if paragraphs[i].strip():
            count += 1
        i += 1

    return count if count > 0 else 1


def count_sentences(text):
    count = 0

    for char in text:
        if char in ".!?":
            count += 1

    return count if count > 0 else 1