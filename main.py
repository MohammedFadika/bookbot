import sys 
from stats import total_words_book, get_book_text,  word_tally, sort_tally 

def main():
    #extarcting the text from frankenstein
    try:
        extracted_text = get_book_text(sys.argv[1])
        words_in_franken = total_words_book(extracted_text)          # total num of words in book 
        character_tally = word_tally(extracted_text)                 #char & their count
        sorted_list_of_char = sort_tally(character_tally)
        
        #creating the report
        print("============ BOOKBOT ============\n",f"\nAnalyzing book found at {sys.argv[1]}...\n""\n----------- Word Count ----------\n")
        print(f"Found {words_in_franken} total words\n\n--------- Character Count -------\n")
        
        for dicto in sorted_list_of_char:
            character = dicto['char']
            count = dicto["num"]
            print(f"{character}: {count}\n")

        print("============= END ===============")
    except FileNotFoundError:
       sys.exit("\nUsage: python3 main.py <path_to_book>\n")

    
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\nUsage: python3 main.py <path_to_book>\n")
    else:
        main()
