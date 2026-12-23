from functools import reduce
import random

def make_prng(seed):
    state = seed    # начальное число генер
    def next_digit():
        nonlocal state  # разрешение на изменение state из внешн ф-ии
        # 16-битный xorshift: сдвиги и XOR
        state ^= (state << 7) & 0xFFFF
        state ^= state >> 9
        state ^= (state << 8) & 0xFFFF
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
    seen = {}    # состояние -> шаг первого появления
    steps = 0
    while state not in seen:
        seen[state] = steps
        state ^= (state << 7) & 0xFFFF
        state ^= state >> 9
        state ^= (state << 8) & 0xFFFF
        steps += 1
    period = steps - seen[state]    # длина самого цикла
    print('Длина периода', period)
    return period

print('*****')
find_period(2345)