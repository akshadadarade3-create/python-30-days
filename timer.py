import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Function '{func.__name__}' took "
              f"{end - start:.4f} seconds")

        return result
    return wrapper

@timer
def calculate_sum():
    total = 0
    for number in range(1, 10001):
        total += number
    return total

@timer
def greet(name):
    time.sleep(1)
    print("Hello", name)

print("Sum:", calculate_sum())
greet("Akshada")
