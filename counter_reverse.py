
alfabet = "abcdefghijklmnopqrstuvwxyz"

def countReverseWords(input_string):
    rdict = dict([ (x[1],x[0]) for x in enumerate(alfabet) ])
    input_string_splitted = input_string.split(',')
    resulting_list = []
    for current_part in input_string_splitted:
        reversed_part = ""
        for symbol in current_part:
            symbol_index = rdict[symbol]+1
            reversed_symbol = alfabet[-symbol_index]
            reversed_part +=f"{reversed_symbol}"
        resulting_list.append(f"{reversed_part}")
    resulting_string_dict_counted = dict((x,resulting_list.count(x)) for x in set(resulting_list))

    result =""
    for s in list(dict.fromkeys(resulting_list)):
        result += f"{s} {resulting_string_dict_counted[s]}\n"

    countedReversedWords = result

    return countedReversedWords

string = input()
# string = "mama,papa,mama,olololo"
print(countReverseWords(string))
