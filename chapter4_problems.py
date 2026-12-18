import matplotlib.pyplot as plt

def final_score(marks):
    return marks * 0.8 + 10

x_values = list(range(0, 100))
y_values = [final_score(x) for x in x_values]

plt.plot(x_values, y_values)
plt.xlabel("Written Marks (Input)")
plt.ylabel("Final Score (Output)")
plt.title("Score Function Graph")
plt.grid(True)
plt.show()

# problem 1
inputs = {5,3,2,65,6,7,8,9,10}

def square(x):
    return x * x

def add_five(x):
    return x+5

def is_even(x):
    return x % 2 == 0

def final_result(x):
    step1 = square(x)
    step2 = add_five(step1)
    result = is_even(step2)
    return result

outputs = [final_result(x) for x in inputs]
print("Final results: ", outputs)

# problem 2
def forward(x):
    return 2*x + 3

def backward(x):
    return (x-3)/2
