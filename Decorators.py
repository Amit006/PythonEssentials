## Decorator in S3
from functools import wraps

def my_decorator(func):
	@wraps(func)
	def wrapper(*args, **kwargs):
		print("1. Running code before the function")
		result = func(*args, **kwargs)
		print("pyth2. Running code After the function")
		return result
	return wrapper
	

@my_decorator
def greet(name):
	return f"Hello, {name}!"
	
	
	
print(greet("Alice"))