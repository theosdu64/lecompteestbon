import random

def generate_rand(fst,scd):
    return random.randint(fst, scd)

def generate_choice(fst,scd):
    return random.choice([fst,scd])

def generate_plaque():
    from_one_to_ten = [generate_rand(1,10) for _ in range(3)]
    rest = [25,50, generate_choice(75,100)]
    return from_one_to_ten + rest

print(generate_plaque())