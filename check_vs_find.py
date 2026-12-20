import random
import time
N = 4
code = f"{(random.choice(range(10 ** N))):0{N}}"


def verify(guess):
    if guess == code:
        is_correct = True
    else:
        is_correct = False
    return is_correct


def brute_force():
    tries = 0
    for i in range(10 ** N):
        guess = f"{i:0{N}d}"
        answer = verify(guess)
        tries = tries + 1
        if answer == True:
            break
    return tries


def measure_times():
    start = time.perf_counter()
    verify(code)
    verify_time = time.perf_counter() - start

    start = time.perf_counter()
    tries = brute_force()
    find_time = time.perf_counter() - start

    print("TEST RESULTS")
    print(
        f"The time the machine took to verify the answer was {verify_time} seconds.")
    print(
        f"The time the machine took to find the answer was {find_time} seconds.")
    print(
        f"The number of tries the machine made to find the code was {tries}.")


measure_times()
