import random
def main():
    level = get_level()
    score = 0
    for _ in range(10):
        x, y = generate_numbers(level)
        z = x + y
        guess = get_guess(x, y)
        if guess == z:
            score += 1
    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            pass

def generate_numbers(level):
    if level == 1:
        return random.randint(1, 9), random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99), random.randint(10, 99)
    else:
        return random.randint(100, 999), random.randint(100, 999)

def get_guess(x, y):
    while True:
        try:
            guess = int(input(f"{x} + {y} = "))
            return guess
        except ValueError:
            pass
if __name__ == "__main__":
    main()
