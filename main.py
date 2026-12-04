import stats

def main() -> None:
    with open("books/frankenstein.txt") as f:
        text = f.read()
    content = stats.get_letters(text)
    print(content)
    print(stats.order_dictionary_of_letters(content))
    #stats.report(characters)

    return None

main()