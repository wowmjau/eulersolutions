import math

number = 0
answer = 0
while answer != 10002:
    number += 1
    for i in range(2, math.floor(math.sqrt(number)) + 1):
        if number % i == 0: 
            break
    else: 
        answer += 1
print(number)
