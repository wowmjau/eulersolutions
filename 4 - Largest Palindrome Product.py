highest = 0
for i in range(100, 1000):
    for j in range(i+1, 1000):
        if str(i*j) == str(i*j)[::-1]:
            if i*j > highest:
                highest = i*j
print(highest)

# note: it would probably be better to check at each for loop if it is greater than highest
