def accept_book_text(book):
    words = book.split()
    return len(words)

def char_count(book):
    count = {}
    
    lower_case = book.lower()
    for i in lower_case:        
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

    return count

def sort_on(item):
    return item[1]

def chars_dict_to_sorted_list(count:dict[str,int])->list[tuple[str,int]]:
    dict_to_list:list = []
    for key in count:
        dict_to_list.append((key,count[key]))

    sorted_list = sorted(dict_to_list,reverse=True,key=sort_on)

    return sorted_list
