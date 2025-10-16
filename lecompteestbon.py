import random

operation_data= ['+', '-', '*', '/']

input_choice_numbers = 'Choissez deux nombre dans la plaque: '
user_choice_operation = "Quel type d'operation souhaitez vous faire: "
user_input_operation_condition = lambda x : x not in operation_data 

def user_input_number_condition(x,plaque):
    parts = x.strip().split()
    if len(parts) != 2:
        return True  
    if not all(part.isdigit() for part in parts):
        return True  

    numbers = list(map(int, parts))

    return not all(n in plaque for n in numbers)


def user_input(message, condition):
    """
    Genere un input personalisable
    """
    first_input = input(message)
    while condition(first_input):
        print("Entrée invalide, réessaie.")
        first_input = input(message)
    return first_input

def input_yes_or_no(prompt):
    """
    Demande à l'utilisateur de répondre oui ou non à une question.

    :param prompt: message d'invite à la saisie
    :return: True s'il a répondu oui
    """
    valid_answer = False
    answer_str = None
    # dictionnaire associant les réponses admises à leur valeur booléenne
    answers_values = {'o': True, 'oui': True, 'n': False, 'non': False}

    print(prompt)
    print("répondre {o, oui} ou {n, non} (casse ignorée)")
    while not valid_answer:
        answer_str = input().strip().lower()
        valid_answer = (answer_str in answers_values)
        if not valid_answer:
            print("Merci de saisir une réponse valide !")

    return answers_values[answer_str]

def generate_rand():
    return random.randint(101,999)

def generate_unique_rand():
    return random.sample(range(1,11), 3)

def generate_choice(fst,scd):
    return random.choice([fst,scd])

def transform_uniquestr_to_many_num(str):
    return  [int(num) for num in str.split()]

def operation(op, number_one, number_two):
    match op:
        case '+':
            return number_one + number_two
        case '-':
            return number_one - number_two
        case '*':
            return number_one * number_two
        case '/':
            return number_one / number_two

def do_operation(user_number,op):
    fst = user_number[0]
    scd = user_number[1]

    res = operation(op,fst,scd)
    return res

def generate_plaque():
    from_one_to_ten = generate_unique_rand()
    rest = [25,50, generate_choice(75,100)]
    return from_one_to_ten + rest    


def main():
    continue_game = True
    plaque = generate_plaque()
    num_to_find = generate_rand()
    print(plaque)
    while continue_game:
        user_number = user_input(input_choice_numbers, lambda x: user_input_number_condition(x, plaque))
        user_operation = user_input(user_choice_operation, user_input_operation_condition)  
        selectioned_number = (transform_uniquestr_to_many_num(user_number))
        print(selectioned_number)
        print(do_operation(selectioned_number,user_operation))
        continue_game = input_yes_or_no('Voulez vous continuez')

# test = '1 4'

# numbers = [int(num) for num in test.split()]
# print(numbers)
if __name__ == '__main__':
    main()

