arr = ['-', '\\', '(', '@', '?', '>', '&', '%']
while(True) :
    word = input()
    if word == '#' : break
    length = len(word)
    result = 0
    for i in range(length) :
        number = 0
        w = word[i]
        if w in arr : number = arr.index(w)
        else : number = -1
        
        exponent = length - 1 - i
        if exponent > 0 :
            result += number * int(8 ** exponent)
        else :
            result += number
    print(result)
