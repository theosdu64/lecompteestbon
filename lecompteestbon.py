import random

operation_data= ['+', '-', '*', '/']

input_choice_numbers = 'Choissez deux nombre dans la plaque: '
user_choice_operation = "Quel type d'operation souhaitez vous faire: "
user_input_operation_condition = lambda x : x not in operation_data 

def print_separator():
    print('-' * 50)

def print_title(text):
    print_separator()
    print(f'{text:^50}') 
    print_separator()

def print_result(result):
    print_title('Résultat de l\'opération')
    print(f'→ {result}')
    print_separator()

def print_updated_plaque(plaque):
    print_title('Plaque mise à jour')
    print(f'{sorted(plaque)}')
    print_separator()

def print_victory():
    print_title('Le compte est bon 💩💩')

def user_input_number_condition(x, plaque):
    """
    Vérifie que l'utilisateur a entré deux nombres valides présents dans la plaque.
    
    :param x: entrée utilisateur sous forme de chaîne
    :param plaque: liste des nombres disponibles
    :return: True si l'entrée est invalide, False sinon
    """
    parts = x.strip().split()
    if len(parts) != 2:
        return True  
    if not all(part.isdigit() for part in parts):
        return True  

    numbers = list(map(int, parts))
    return not all(n in plaque for n in numbers)

def separate():
    print('-' * 50)

def finish_or_continue(num_to_find, operation_result):
    """
    Vérifie si le joueur a gagné ou si il veux continuer.
    
    :param num_to_find: nombre à atteindre
    :param operation_result: résultat de l'opération effectuée
    :return: False si le joueur a gagné, sinon le résultat de input_yes_or_no
    """
    if(num_to_find == operation_result):
        print_victory()
        return False
    else:
        return input_yes_or_no('Voulez vous continuez')

def user_input(message, condition):
    """
    Génère un input personnalisable avec validation.
    
    :param message: message d'invite
    :param condition: Retourne True si l'entrée est invalide
    """
    first_input = input(message)
    while condition(first_input):
        print("Entrée invalide, réessaie.")
        first_input = input(message)
    return first_input

def input_yes_or_no(prompt):
    """
    Demande à l'utilisateur de répondre oui ou non à une question.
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
    """Génère un nombre aléatoire entre 101 et 999."""
    return random.randint(101,999)

def generate_unique_rand():
    """Génère 3 nombres uniques entre 1 et 10."""
    return random.sample(range(1,11), 3)

def generate_choice(fst, scd):
    """Choisit aléatoirement entre deux valeurs."""
    return random.choice([fst,scd])

def transform_uniquestr_to_many_num(str):
    """
    Convertit une chaîne de nombres séparés par des espaces en liste d'entiers.
    
    :param str: chaîne contenant des nombres séparés par des espaces
    :return: liste d'entiers
    """
    return [int(num) for num in str.split()]

def operation(op, number_one, number_two):
    """
    Effectue l'opération arithmétique demandée.
    
    :param op: opérateur (+, -, *, /)
    :param number_one: premier nombre
    :param number_two: second nombre
    :return: résultat de l'opération
    """
    match op:
        case '+':
            return number_one + number_two
        case '-':
            return number_one - number_two
        case '*':
            return number_one * number_two
        case '/':
            return number_one / number_two
        
def remove_num(to_remove, dict_to_remove):
    """
    Retire les nombres de la plaque.
    
    :param to_remove: liste des nombres à retirer
    :param dict_to_remove: plaque à modifier
    """
    for num in to_remove:
        dict_to_remove.remove(num)

def append_num(num_to_append, destination):
    return destination.append(num_to_append)

def do_operation(user_number, op):
    """
    Effectue l'opération sur les deux nombres choisis.
    
    :param user_number: liste contenant les deux nombres
    :param op: opérateur à appliquer
    :return: résultat de l'opération
    """
    fst = user_number[0]
    scd = user_number[1]
    res = operation(op, fst, scd)
    return res

def generate_plaque():
    """
    Génère la plaque de jeu initiale.
    
    :return: liste de 6 nombres (3 entre 1-10 + 25, 50 et 75 ou 100)
    """
    from_one_to_ten = generate_unique_rand()
    rest = [25, 50, generate_choice(75, 100)]
    return from_one_to_ten + rest    

def append_remove(plaque, num_to_remove, num_to_append):
    """
    Met à jour la plaque en retirant les nombres utilisés et en ajoutant le résultat.
    
    :param plaque: plaque de jeu à modifier
    :param num_to_remove: nombres à retirer
    :param num_to_append: résultat à ajouter
    """
    remove_num(num_to_remove, plaque)
    append_num(num_to_append, plaque)


def main():
    """Fonction principale du jeu 'Le compte est bon'."""
    continue_game = True
    plaque = generate_plaque()
    num_to_find = generate_rand()
    
    print_title('Plaque de départ')
    print(f'numéro à atteindre: {num_to_find}')
    print(f'{plaque}')
    print_separator()

    while continue_game:
        user_number = user_input(input_choice_numbers, lambda x: user_input_number_condition(x, plaque))
        user_operation = user_input(user_choice_operation, user_input_operation_condition)

        format_selectioned_number = transform_uniquestr_to_many_num(user_number)
        operation_result = do_operation(format_selectioned_number, user_operation)

        print_result(operation_result)

        append_remove(plaque, format_selectioned_number, operation_result)
        print_updated_plaque(plaque)

        continue_game = finish_or_continue(num_to_find, operation_result)

if __name__ == '__main__':
    main()