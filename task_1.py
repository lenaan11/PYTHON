from functools import reduce
import random

def make_prng(seed):
    state = seed    # начальное число генер
    def next_digit():
        nonlocal state  # разрешение на изменение state из внешн ф-ии
        sq = state ** 2
        s = str(sq).zfill(8)
        mid = int(s[2:6]) 
        state = mid
        return state % 10
    return next_digit

gen = make_prng(2345)
#for _ in range(10):
 #   print(gen())

def evaluate(gen, n=10000):
    counts = [0] * 10
    for _ in range(n):
        d = gen()
        counts[d] += 1
    
    procents = list(map(lambda c: (c / n) * 100, counts))

    ideal = n / 10
    sq_errors = list(map(lambda c: (ideal - c) ** 2, counts))
    sum_sq = reduce(lambda acc, x: acc + x, sq_errors, 0)
    sko = (sum_sq / 10) ** 0.5
    print('Процент выпадения:', procents,'|', 'СКО:', sko)

print('*****')
evaluate(make_prng(2345), 10000)
evaluate(lambda: random.randint(0,9), 10000)

def find_period(seed):
    state = seed
    seen = set()
    steps = 0
    while state not in seen:
        seen.add(state)
        sq = state ** 2
        s = str(sq).zfill(8)
        state = int(s[2:6]) 
        steps += 1
    print('Длина периода', steps)
    return steps

print('*****')
find_period(2345)