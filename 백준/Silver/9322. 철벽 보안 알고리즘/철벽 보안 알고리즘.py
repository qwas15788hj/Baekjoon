k = int(input())
for _ in range(k):
    n = int(input())
    pk1 = list(map(str, input().split()))
    pk2 = list(map(str, input().split()))
    arr = list(map(str, input().split()))
    answer = [''] * n
    for i in range(n):
        idx = pk1.index(pk2[i])
        answer[idx] = arr[i]

    print(*answer)