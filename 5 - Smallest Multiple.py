number = 20
divisors = [19, 18, 17, 16, 15, 14, 13, 12, 11]
while not all(number % divisor == 0 for divisor in divisors):
    number += 20
print(number)
