def get_letters(text: str) -> dict[str, int]:
    sentences = text.split()
    letters = dict()
    for sentence in sentences:
        for word in sentence:
            word = word.lower()
            for letter in word:
                if not letter.isalpha(): continue
                letters[letter] = letters.get(letter, 0) + 1
    return letters

def order_dictionary_of_letters(letters :dict[str, int]) -> dict[str, int]:
    ordered_letters = dict()
    all_letters = list()
    for k in letters:
        all_letters.append((letters[k], k))
    all_letters = sorted(all_letters, reverse=True)
    for value, key in all_letters:
        ordered_letters[key] = value
    return ordered_letters

    for character in characters:
        characters_count.append((characters[character], character))
    characters_count = sorted(characters_count, reverse=True)
    for item in characters_count:
        ordered_dict[item[1]] = item[0]
    print()
    print(ordered_dict)



def report(characters: dict[str, int]) -> None:
    pass