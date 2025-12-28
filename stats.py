def count_words(book):
    words_list = book.split()
    num_words = len(words_list)
    return num_words

def count_character(book):
    character_lowerd = book.lower()
    counts = {}
    for character in character_lowerd:
        if character in counts:
            counts[character]+=1
        else:
            counts[character]=1
    return counts


def sort_on(d):
    return d["num"]


def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list