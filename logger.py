from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"\nFunction called: {func.__name__}")
        print("Positional arguments:", args)
        print("Keyword arguments:", kwargs)

        result = func(*args, **kwargs)
        print("Function result:", result)
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

@logger
def student_profile(name, age, city="Nashik"):
    return {"name": name,"age": age,"city": city}
add(10, 20)
student_profile("Akshada",21,city="Nashik")
