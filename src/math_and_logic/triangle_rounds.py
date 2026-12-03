run_distance = 560
park_perimeter = 90

rounds = 0

x = run_distance
while x > 0:
    x = x - park_perimeter
    rounds += 1

print(rounds)
