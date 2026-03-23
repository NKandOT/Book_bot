from collections import Counter
import os

def get_book_text(file_path):
    with open(file_path, "r") as f:
        file_contents = f.read()
    return file_contents

def get_num_words(file_path):
    book_contents = get_book_text(file_path)
    num_words = 0
    split_words = book_contents.split()
    for each in split_words:
        num_words+=1
    return num_words

def get_letter_counts(file_path):
    book_contents = get_book_text(file_path)
    letter_counts = Counter(char for char in book_contents.lower() if char.isalpha())
    letter_count = dict(letter_counts)
    letter_count_sorted = {key: value for key,
        value in sorted(letter_count.items(),
            key=lambda item: item[1], reverse=True)}
    return letter_count_sorted

def report(file_path):
    file_name = os.path.basename(file_path)
    num_words = get_num_words(file_path)
    letter_count = get_letter_counts(file_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at books/{file_name}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for key, value in letter_count.items():
        print(f"{key}: {value}")
    print("============= END ===============")
