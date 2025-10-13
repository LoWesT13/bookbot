def get_num_words(fileContent):
    words = fileContent.split()
    return len(words)

def get_num_characters(fileContent):
    chars_dict = {}
    for c in fileContent:
        curr = c.lower()
        if curr in chars_dict.keys():
            chars_dict[curr] = chars_dict[curr] + 1
        else:
            chars_dict.update({curr:1})
    return chars_dict

def get_sorted_char_list(char_dict):
    char_list = []
    for key,value in char_dict.items():
        if key.isalpha():
            char_list.append({"char": key, "num": value})
    char_list.sort(reverse=True, key=sort_on)
    return char_list

def sort_on(items):
    return items["num"]