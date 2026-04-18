def get_book_text(file_path):   #convert text to string
    with open(file_path) as f:
        file_content = f.read()

    return file_content

#count the num of words from book_text
def total_words_book(book_txt):
    lst_ofwords = book_txt.split()
    num_ofwords = len(lst_ofwords)

    return num_ofwords

#tally of words & symbols
def word_tally(text):
    char_count = {}
    for char in text.lower():
        char_count[char] = char_count.get(char, 0) + 1
    
    return char_count

#creating the list of dict & sorting it

def sort_tally(char_dict):

    def sort_on(list_ofdict):     #key to sort on 
        return list_ofdict["num"]
    
    sorted_tally = []
    for key, value in char_dict.items():

        if key.isalpha():
            sorted_tally.append({"char":key, "num":value})
    sorted_tally.sort(reverse = True, key = sort_on) #sorting 

    return sorted_tally 