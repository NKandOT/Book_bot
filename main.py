import sys
from stats import get_num_words, get_book_text, get_letter_counts, report

def main():
	if len(sys.argv) == 2:
		filepath = sys.argv[1]
		report(filepath)
	else:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	

main()


