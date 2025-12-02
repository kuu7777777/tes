#!/usr/bin/env python3
"""
素数を100個見つけて表示するスクリプト
"""

def is_prime(n):
    """数値が素数かどうかを判定"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # 3から√nまでの奇数で割り切れるかチェック
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def find_primes(count):
    """指定された数の素数を見つける"""
    primes = []
    num = 2

    while len(primes) < count:
        if is_prime(num):
            primes.append(num)
        num += 1

    return primes

# 100個の素数を見つける
print("最初の100個の素数を探しています...\n")
primes = find_primes(100)

# 結果を表示
print(f"最初の100個の素数:")
print("-" * 60)

# 10個ずつ表示
for i in range(0, len(primes), 10):
    row = primes[i:i+10]
    print(" ".join(f"{p:4}" for p in row))

print("-" * 60)
print(f"\n100番目の素数: {primes[-1]}")
