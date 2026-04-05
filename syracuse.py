def is_even(x):
    if x % 2 == 1:
        return False
    else:
        return True

def syracuse(x):
    memory = [x]
    while True:
        if is_even(x) == True:
            x = x // 2
            memory.append(x)
        elif x == 1:
            return f"finish {memory}"
        elif is_even(x) == False:
            x = x * 3
            x = x + 1
            memory.append(x)

i = input("")
print(syracuse(int(i)))