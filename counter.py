
def counter(check_string):
    count = {}
    for s in check_string:
        if s in count:
            count[s] += 1
        else:
            count[s] = 1
    return count

def countWord(input_string):
    counted = 0
    target = "Rumpelstiltskin"
    temporary_dict = {}
    target_counted = counter(target.lower())
    input_counted = counter(input_string.lower())
    if target_counted.keys() <= input_counted.keys():
        for key in target_counted.keys():
            temporary_dict[key] = int(input_counted.get(key)/target_counted.get(key))
        counted = min(temporary_dict.values())

    return counted


string = input()

print(countWord(string))

