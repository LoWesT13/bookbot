import sys
from stats import *

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filePath = sys.argv[1]
    fileContent = get_book_text(filePath)
    wordCount = get_num_words(fileContent)
    wordsCount = get_num_characters(fileContent)
    sorted_char_list = get_sorted_char_list(wordsCount)
    print_report(filePath, wordCount, sorted_char_list)

def get_book_text(filePath):
    fileContent = ""
    with open(filePath) as f:
        fileContent = f.read()
    return fileContent

def print_report(filePath, wordCount, sorted_char_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filePath}...")
    print("----------- Word Count ----------")
    print(f"Found {wordCount} total words")
    print("--------- Character Count -------")
    for i in sorted_char_list:
        print(f"{i["char"]}: {i["num"]}")
    print("============= END ===============")

main()