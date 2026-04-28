def add(a,b):
	return a + b
	
def remove(a,b):
	return a - b

if __name__ = "__main__":
	print("calculator")
	x = float(input("First number: "))
	y = float(input("Second number: "))
	
	print(f"Adding {add(x,y)}")
	print(f"Remove {remove(x,y)}")
