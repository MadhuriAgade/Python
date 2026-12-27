# name = input("Enter your name: ")
# print(name)

def numbers():
    yield 5
    yield 2
    yield 3

for n in numbers():
    print(n) 