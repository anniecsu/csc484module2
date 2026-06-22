import pandas as pd

# read file
with open("DCPD-202500325.txt", "r") as file:
    text = file.read()

# count sentences
sentence_count = 0
for char in text:
    if char in ".!?":
        sentence_count += 1

# calculate word count
word_count = 0
for char in ".,!?;:\"()[]{}-_":
    text = text.replace(char, " ")
words = text.split() 
word_count += len(words)

# calculate character count
char_count = len(text)

# calculate avg word length
avg_word_len = sum(len(word) for word in words) / word_count

# calculate avg sentence length
avg_sentence_len = word_count / sentence_count

# calculate word frequency, initialize dictionary
word_freq = {}

for word in words:
    word = word.lower()

    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

# find top 10 longest words
top_ten_longest = sorted(list(set(words)), key=len, reverse=True)[:10]

# assign table values
results = {
    "Type": ["Word count", "Character count", "Average word length", "Average sentence length", "Word distribution of the words frequency", "Top ten longest words"],
    "Counts": [word_count, char_count, avg_word_len, avg_sentence_len, word_freq, top_ten_longest]
}

# create DataFrame
df = pd.DataFrame(results)

# print table
print(df)

# close text file
file.close()