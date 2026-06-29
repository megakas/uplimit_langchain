import random


def generate_random_integers(count=10, low=1, high=100):
    return [random.randint(low, high) for _ in range(count)]


def generate_random_floats(count=10, low=0.0, high=1.0):
    return [random.uniform(low, high) for _ in range(count)]


if __name__ == "__main__":
    print("Random integers (1-100):")
    print(generate_random_integers())

    print("\nRandom floats (0.0-1.0):")
    print([round(x, 4) for x in generate_random_floats()])
