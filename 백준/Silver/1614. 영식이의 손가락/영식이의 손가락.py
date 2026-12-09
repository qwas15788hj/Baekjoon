x = int(input())
y = int(input())

# 최대 값이기에 x손가락이 한 번 더 나오는 것 바로 전까지 체크하기 위해 y += 1
y += 1

answer = 0
# 엄지는 8(n-1) + 1 만큼 등장
if x == 1:
    answer = 8*(y-1) + 1
    
# 검지는 2, 6, 2, 6, 2, 6 ... 순으로 더하면 됨
elif x == 2:
    answer = 8 * (y//2)
    if y%2 != 0:
        answer += 2
    
# 중지는 4(n-1) + 3 만큼 등장
elif x == 3:
    answer = 4*(y-1) + 3
    
# 약지는 4를 시작으로 2, 6, 2, 6, 2, 6 ... 순으로 더하면 됨
elif x == 4:
    answer = 4
    y -= 1
    
    answer += 8 * (y//2)
    if y%2 != 0:
        answer += 2

# 새끼는 8(n-1) + 5 만큼 등장
else:
    answer = 8*(y-1) + 5

print(answer - 1)