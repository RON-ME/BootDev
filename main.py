import sys

from stats import accept_book_text
from stats import char_count
from stats import chars_dict_to_sorted_list


def get_book_text(filepath:str)->str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    #sys.exit(1)
    book = get_book_text(sys.argv[1])
    #print(book)
    num_of_Words = accept_book_text(book)
    #print(f"Found {num_of_Words} total words")
    dictionary = char_count(book)
    #print(chars_dict_to_sorted_list(dictionary))
    
    adict = chars_dict_to_sorted_list(dictionary)
    print_report(sys.argv[1],num_of_Words,adict)
    #print(sys.argv)



def print_report(filepath,num_of_Words,adict):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {num_of_Words} total words")
    print("--------- Character Count -------")
    for i in adict:
        if i[0].isalpha() == True:
            print(f"{i[0]}: {i[1]}")
    print("============= END ===============")
    
main()