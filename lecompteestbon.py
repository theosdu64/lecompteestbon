import random
import numpy as np

def generate_rand(fst,scd):
    return random.randint(fst, scd)

def generate_choice(fst,scd):
    return random.choice([fst,scd])

def operation(op, number_one, number_two):
    match op:
        case 'add':
            return number_one + number_two
        case 'sub':
            return number_one - number_two
        case 'mul':
            return number_one * number_two
        case 'div':
            return number_one / number_two


def generate_plaque():
    from_one_to_ten = [generate_rand(1,10) for _ in range(3)]
    rest = [25,50, generate_choice(75,100)]
    return from_one_to_ten + rest

print(operation('add', 2 ,2))