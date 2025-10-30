def get_num_words(book):
    words=book.split()
    return len(words)

def get_num_chars(book):
    letter_dict={}
    lower_book=book.lower()
    for letter in lower_book:
        if letter in letter_dict:
            letter_dict[letter]+=1
        else:
            letter_dict[letter]=1
    return letter_dict

def sort_on(letters):
    return letters.values()

