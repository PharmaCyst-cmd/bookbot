
def get_num_words(text):
    words = text.split()
    return len(words)

def get_char_counts(text):
    counts = {}
    for char in text.lower():
        counts[char] = counts.get(char, 0) + 1
    return counts

def get_num_words(text):
    words = text.split()
    return len(words)

def get_char_counts(text):
    counts = {}
    for char in text.lower():
        counts[char] = counts.get(char, 0) + 1
    return counts

def sort_char_counts(char_dict):

    # Convert dict -> list of dicts
    char_list = [{"char": ch, "num": count} for ch, count in char_dict.items()]

    # Sort in place by "num" descending
    char_list.sort(key=lambda x: x["num"], reverse=True)

    return char_list
