"""Demo project: greeting program"""
import datetime
def greet(name):
    return f"Hello, {name}! Now: {datetime.datetime.now():%Y-%m%d %H:%M}"
if __name__ == "__main__":
    print(greet("Python"))
print("Version: 1.1")
