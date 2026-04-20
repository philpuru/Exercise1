def ulam(n):
    count = 0
    while n > 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        count += 1
    return count

max_steps = 0
limit = 1000000

for i in range(1, limit):
    steps = ulam(i)
    if steps > max_steps:
        max_steps = steps

print("Max steps:", max_steps) # höchste Anzagl an Schritten wird ausgegeben



