while(True) :
    n = input()
    if n == '0' : break
    cnt = 0
    for w in n :
        if w == '1' :
            cnt += 2
        elif w == '0' :
            cnt += 4
        else :
            cnt += 3
    cnt += len(n) + 1
    print(cnt)