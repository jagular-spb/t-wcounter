def counter(check_string):
    count = {}
    for s in check_string:
        if s in count:
            count[s] += 1
        else:
            count[s] = 1
    return count

alfabet = "abcdefghijklmnopqrstuvwxyz"

def countReverseWords(input_string):
    alfabet_counted = counter(alfabet)
    countedReversedWords = ""
    input_string_splitted = input_string.split(',')
    for current_part in input_string_splitted:
        current_part_counted = counter(current_part)
        for symbol in current_part_counted.keys():
            symbol_index = current_part_counted.get(symbol)

    input_string_counted = counter(input_string)

    return countedReversedWords


string = input()
print(countReverseWords(string))
