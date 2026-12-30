import time
from functools import wraps
def retry(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            try:
                print(f"Attempt {attempt}...")
                result = func(*args, **kwargs)
                print("Function executed successfully!")
                return result

            except Exception as error:
                print(f"Attempt {attempt} failed: {error}")

                if attempt == max_attempts:
                    print("All attempts failed.")
                    raise
                print("Retrying...")
                time.sleep(1)
    return wrapper

@retry
def connect_to_server():
    import random

    if random.random() < 0.7:
        raise ConnectionError("Server connection failed.")
    return "Connected to server!"
try:
    result = connect_to_server()
    print(result)

except Exception as error:
    print("Final error:", error)
