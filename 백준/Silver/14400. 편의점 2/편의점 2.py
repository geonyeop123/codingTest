n = int(input())
arr = [0] * n
arr2 = [0] * n
for i in range(n) :
    a, b = map(int, input().split())
    arr[i] = a
    arr2[i] = b
arr.sort()
arr2.sort()
x,y,result = 0,0,0
if n % 2 == 0 :
    x = arr[n // 2 - 1]
    y = arr2[n // 2 - 1]
else :
    x = arr[(n - 1) // 2]
    y = arr2[(n - 1) // 2]

for i in range(n) :
    result += abs(arr[i] - x) + abs(arr2[i] - y)

print(result)