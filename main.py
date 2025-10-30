import sys
from stats import get_num_words
from stats import get_num_chars
from stats import sort_on


def get_book_text(file_path):
    with open(file_path, encoding="utf-8") as f:
        file_contents=f.read()
    return file_contents


def main():
    if len(sys.argv)!=2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book=get_book_text(sys.argv[1])
    word_count=get_num_words(book)
    print("============ BOOKBOT ============\n")
    print(f"Analyzing book found at {sys.argv[1]}...\n")
    print("----------- Word Count ----------\n")
    print(f"Found {word_count} total words")
    char_num=get_num_chars(book)
    print("--------- Character Count -------\n")
    sorted_chars=dict(sorted(char_num.items(), key=lambda item: item[1], reverse=True))
    for key,value in sorted_chars.items():
        if key.isalpha():
            print(f"{key}: {value}\n")
    
    
main()
