arr = ['a', 'e', 'i', 'o', 'u']
while(True) :
    s = input().lower()
    cnt = 0
    if s == '#' : break
    for i in s :
        for word in arr :
            if i == word :
                cnt+=1
    print(cnt)