from cs50 import get_string

# Prompt the user for some text
text = get_string("Text: ")

# Count the number of letters, words, and sentences in the text
letter_count = 0
word_count = 1  # Start with 1 to account for the last word
sentence_count = 0
i = 0

while i < len(text):
    if text[i].isalpha():
        letter_count += 1
    if text[i] == ' ':
        word_count += 1
    if text[i] in ['.', '!', '?']:
        sentence_count += 1
    i += 1

# Compute the Coleman-Liau index
L = (letter_count / word_count) * 100
S = (sentence_count / word_count) * 100
index = 0.0588 * L - 0.296 * S - 15.8

# Print the grade level
if index < 1:
    print("Before Grade 1")
elif index >= 16:
    print("Grade 16+")
else:
    print(f"Grade {round(index)}")
