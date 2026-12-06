# Counting the number of times a specific word is used
# Identifying the most common word
# Calculating the average length of words
# Counting the number of paragraphs
# Counting the number of sentences in the text.

with open("news_article.txt", "r", encoding="utf-8") as file:
    article = file.read()

print(article)    

def get_words(text):
    punctuation = ".,!?;:\"'()[]{}-—"
    words = []
    for word in text.lower().split():
        # remove punctuation from the start and end of each word
        word = word.strip(punctuation)
        if word != "":
            words.append(word)
    return words

# 1. Count a specific word
def count_specific_word(text, search_word):
    words = get_words(text)
    search_word = search_word.lower()
    count = 0
    for word in words:
        if word == search_word:
            count = count + 1
    return count

# 2. Most common word
def identify_most_common_word(text):
    words = get_words(text)
    if len(words) == 0:
        return None

    most_common = None
    highest_count = 0
    for word in words:
        count = words.count(word)
        if count > highest_count:
            highest_count = count
            most_common = word
    return most_common

# 3. Average word length
def calculate_average_word_length(text):
    words = get_words(text)
    if len(words) == 0:
        return 0

    total_letters = 0
    for word in words:
        total_letters = total_letters + len(word)
    return total_letters / len(words)

# 4. Number of paragraphs (separated by empty lines)
def count_paragraphs(text):
    if text.strip() == "":
        return 1

    lines = text.split("\n")
    paragraphs = 0
    in_paragraph = False
    i = 0
    while i < len(lines):
        if lines[i].strip() != "":
            if in_paragraph == False:
                paragraphs = paragraphs + 1
                in_paragraph = True
        else:
            in_paragraph = False
        i = i + 1
    return paragraphs

# 5. Number of sentences (. ! ?)
def count_sentences(text):
    if text.strip() == "":
        return 1

    sentences = 0
    for character in text:
        if character == "." or character == "!" or character == "?":
            sentences = sentences + 1

    if sentences == 0:
        return 1
    return sentences

 
search_word = "the"
print("Count of '" + search_word + "':", count_specific_word(article, search_word))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", calculate_average_word_length(article))
print("Number of paragraphs:", count_paragraphs(article))
print("Number of sentences:", count_sentences(article))