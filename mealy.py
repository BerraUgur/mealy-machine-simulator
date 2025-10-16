import os

states = []
input_alphabet = []
output_alphabet = [0, 1]

def new_machine_input(num_states):
    """
    Collects the number of states, input alphabet, and transition/output table from the user.
    """
    states.clear()
    input_alphabet.clear()
    transitions_outputs = [[0 for _ in range(5)] for _ in range(num_states)]
    for i in range(num_states):
        state_name = f"q{i}"
        states.append(state_name)
    while True:
        clear()
        print("Select input alphabet: \n1 >> 1 - 0\n2 >> a - b")
        try:
            choice = int(input("\nYour choice: "))
            if choice == 1:
                input_alphabet.extend(["0", "1"])
                break
            elif choice == 2:
                input_alphabet.extend(["a", "b"])
                break
            else:
                input("Invalid value entered")
                clear()
        except ValueError:
            input("Invalid value entered")
            clear()
            continue
    for i in range(num_states):
        clear()
        index = 0
        transitions_outputs[i][index] = states[i]
        for symbol in input_alphabet:
            clear()
            index += 1
            while True:
                if i != 0:
                    print_table(transitions_outputs, input_alphabet, i)
                valid = False
                print(f"\n{states[i]} State Transition:")
                for idx, st in enumerate(states, 1):
                    print(f"{idx} - {states[i]} >> {st}")
                try:
                    transition = int(input(f"\nTransition for input '{symbol}': "))
                    if 1 <= transition <= len(states):
                        valid = True
                    if valid:
                        transitions_outputs[i][index] = states[transition-1]
                        index += 1
                        break
                    else:
                        input("Invalid value entered\n")
                        clear()
                except ValueError:
                    input("Invalid value entered\n")
                    clear()
                    continue
        index = 2
        for symbol in input_alphabet:
            clear()
            valid = False
            while True:
                if i != 0:
                    print_table(transitions_outputs, input_alphabet, i)
                print("  Input / Output")
                for idx, out in enumerate(output_alphabet, 1):
                    print(f"{idx} >> {symbol}/{out}")
                try:
                    output_val = int(input(f"\nOutput for state {states[i]} and input '{symbol}': "))
                    if 1 <= output_val <= len(output_alphabet):
                        valid = True
                    if valid:
                        transitions_outputs[i][index] = output_val - 1
                        index += 2
                        break
                    else:
                        input("Invalid value entered\n")
                        clear()
                except ValueError:
                    input("Invalid value entered\n")
                    clear()
                    continue
    print_table(transitions_outputs, input_alphabet, i+1)
    return transitions_outputs

def print_table(transitions, input_alph, num_states):
    clear()
    # Improved transition table borders and alignment
    col_width = 10
    border = '+' + '+'.join(['-' * col_width for _ in range(5)]) + '+'
    print(border)
    print('|{:^{w}}|{:^{w}}|{:^{w}}|{:^{w}}|{:^{w}}|'.format(
        'Old State', 'New State', 'Output', 'New State', 'Output', w=col_width))
    print(border)
    for i in range(num_states):
        print('|{:^{w}}|{:^{w}}|{:^{w}}|{:^{w}}|{:^{w}}|'.format(
            transitions[i][0], transitions[i][1], transitions[i][2], transitions[i][3], transitions[i][4], w=col_width))
    print(border)

def mealy_simulation(input_string, transitions_outputs, num_states):
    """
    Simulates the Mealy machine for the given input string and prints the state/output transitions in a table.
    """
    input_count = len(input_string)
    current_state = "q0"
    states_visited = [current_state]
    outputs = []
    # For each symbol in the input string, find the next state and output
    for i in range(input_count):
        found = False
        for j, symbol in enumerate(input_alphabet):
            if input_string[i] == symbol:
                if j == 0:
                    ind = j + 1
                elif j == 1:
                    ind = j + 2
                for k in range(num_states):
                    if transitions_outputs[k][0] == current_state:
                        current_state = transitions_outputs[k][ind]
                        states_visited.append(current_state)
                        outputs.append(transitions_outputs[k][ind+1])
                        found = True
                        break
            if found:
                break
    # Improved simulation table formatting
    # Compact and correct simulation table
    def print_aligned_row(leading, values, col_width=4, leading_width=8):
        """Print a row with a leading label cell followed by values columns.

        leading: string for the first column (can be empty)
        values: list of column values (length = input_count or input_count+1)
        """
        print(f'{leading:<{leading_width}}', end='')
        for v in values:
            print(f'{str(v):^{col_width}}', end='')
        print()

    # Build columns with an explicit initial state column before input columns
    # There will be 1 + input_count data columns: [initial_state_col, input1, input2, ...]
    inputs = list(input_string)
    # First column holds initial state (q0) for State row and is blank for Input/Output/Trans
    initial_col = states_visited[0]
    # states_visited contains q0 followed by states after each input
    state_after_inputs = states_visited[1:]

    # Compose consistent columns (length = 1 + input_count)
    input_cols = [''] + inputs
    state_cols = [initial_col] + state_after_inputs
    output_cols = [''] + outputs
    trans_cols = [''] + [f'{input_string[i]}/{outputs[i]}' for i in range(input_count)]

    # Print rows using the same column count so columns align
    print_aligned_row('Input:', input_cols)
    print_aligned_row('State:', state_cols)
    print_aligned_row('Output:', output_cols)
    print_aligned_row('Trans:', trans_cols)

def clear():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear')

clear()
while True:
    clear()
    print("1. New Mealy Machine")
    print("0. Exit")
    try:
        menu_choice = int(input("\nSelect from menu: "))
        if menu_choice == 0:
            clear()
            input("Program terminated")
            break
        elif menu_choice == 1:
            clear()
            num_states = int(input("Enter the number of states: "))
            transitions = new_machine_input(num_states)
            while True:
                try:
                    input_str = input("\nInput string: ")
                    mealy_simulation(input_str, transitions, num_states)
                    again = input("Press 'e' to enter a new input string for the created Mealy machine\nPress any other key to exit.. ")
                    if again != 'e':
                        break
                except ValueError:
                    continue
            input("\n\nPress Enter to return to main menu")
        else:
            clear()
            input("\nInvalid selection. Press Enter to return to main menu")
    except ValueError:
        clear()
        input("\nInvalid selection. Press Enter to return to main menu")
        continue