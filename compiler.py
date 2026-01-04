# compiler.py
import csv
from cfg import RegexToCFG
from DFA_BNF import regex_to_dfa
from cfg_with_type_checking import RegexToCFG_TC
from persistent_symbol_table import regex_to_dtm
from commands_functions import *
from cfg_optimization import OptCFG

# The new data array
data = [
    {"#": 1, "MT": "ANT", "RE": "(0+1)*", "Task": "printf"},
    {"#": 2, "MT": "TAN", "RE": "(0+1)*", "Task": "cin"},
    {"#": 3, "MT": "ATE", "RE": "(0+1)*", "Task": "int"},
    {"#": 4, "MT": "EAT", "RE": "(0+1)*", "Task": "char"},
    {"#": 5, "MT": "TEA", "RE": "(0+1)*", "Task": "string"},
    {"#": 6, "MT": "TEN", "RE": "(0+1)*", "Task": "float"},
    {"#": 7, "MT": "NET", "RE": "(0+1)*", "Task": "true"},
    {"#": 8, "MT": "NOT", "RE": "(0+1)*", "Task": "false"},
    {"#": 9, "MT": "TON", "RE": "(0+1)*", "Task": "continue"},
    {"#": 10, "MT": "ONE", "RE": "(0+1)*", "Task": "break"},
    {"#": 11, "MT": "OAT", "RE": "(0+1)*", "Task": "endl"},
    {"#": 12, "MT": "SON", "RE": "(0+1)*", "Task": "return"},
    {"#": 13, "MT": "SET", "RE": "(0+1)*", "Task": "new"},
    {"#": 14, "MT": "SAT", "RE": "(0+1)*", "Task": "sizeof"},
    {"#": 15, "MT": "SEA", "RE": "(0+1)*", "Task": "private"},
    {"#": 16, "MT": "SEE", "RE": "(0+1)*", "Task": "public"},
    {"#": 17, "MT": "SOT", "RE": "(0+1)*", "Task": "protected"},
    {"#": 18, "MT": "TOE", "RE": "(0+1)*", "Task": "array"},
    {"#": 19, "MT": "TOO", "RE": "(0+1)*", "Task": "elseif"},
    {"#": 20, "MT": "EON", "RE": "(0+1)*", "Task": "main"},
    {"#": 21, "MT": "ART", "RE": "(0+1)*", "Task": "if"},
    {"#": 22, "MT": "RAT", "RE": "(0+1)*", "Task": "else"},
    {"#": 23, "MT": "TAR", "RE": "(0+1)*", "Task": "while"},
    {"#": 24, "MT": "ERA", "RE": "(0+1)*", "Task": "do"},
    {"#": 25, "MT": '"', "RE": "001*(0+1)*", "Task": '"'},
    {"#": 26, "MT": ";", "RE": "010*(0+1)*", "Task": ";"},
    {"#": 27, "MT": "(", "RE": "100*(0+1)*", "Task": "("},
    {"#": 28, "MT": ")", "RE": "011*(0+1)*", "Task": ")"},
    {"#": 29, "MT": "+", "RE": "101*(0+1)*", "Task": "+"},
    {"#": 30, "MT": "-", "RE": "110*(0+1)*", "Task": "-"},
    {"#": 31, "MT": "*", "RE": "111*(0+1)*", "Task": "*"},
    {"#": 32, "MT": "/", "RE": "0(0+1)*", "Task": "/"},
    {"#": 33, "MT": ">", "RE": "0(0+1)*1", "Task": ">"},
    {"#": 34, "MT": "<", "RE": "0(0+1)*0", "Task": "<"},
    {"#": 35, "MT": "==", "RE": "(0+1)*", "Task": "=="},
    {"#": 36, "MT": "!=", "RE": "(0+1)*", "Task": "!="},
    {"#": 37, "MT": ">=", "RE": "(0+1)*", "Task": ">="},
    {"#": 38, "MT": "<=", "RE": "(0+1)*", "Task": "<="},
    {"#": 39, "MT": "<<", "RE": "(0+1)*", "Task": "<<"},
    {"#": 40, "MT": ">>", "RE": "(0+1)*", "Task": ">>"},
    {"#": 41, "MT": "&&", "RE": "(0+1)*", "Task": "&&"},
    {"#": 42, "MT": "[", "RE": "1001*(0+1)*", "Task": "["},
    {"#": 43, "MT": "]", "RE": "1010*(0+1)*", "Task": "]"},
    {"#": 44, "MT": "{", "RE": "1100*(0+1)*", "Task": "{"},
    {"#": 45, "MT": "}", "RE": "1011*(0+1)*", "Task": "}"},
    {"#": 46, "MT": "?", "RE": "1101*(0+1)*", "Task": "?"},
    {"#": 47, "MT": "++", "RE": "(0+1)*", "Task": "++"},
    {"#": 48, "MT": "--", "RE": "(0+1)*", "Task": "--"},
    {"#": 49, "MT": "~", "RE": "1110*(0+1)*", "Task": "~"},
    {"#": 50, "MT": "||", "RE": "(0+1)*", "Task": "||"}
]

# Function to search for the Control String in the CSV
def search_control_string(csv_filename, control_string):
    try:
        with open(csv_filename, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row

            for row in reader:
                reference = row[0]  # First column (Reference)
                control_language = row[1]  # Second column (Control Language)
                control_str = row[2]  # Third column (Control String)

                if control_str == control_string:
                    return reference, control_language  # Return reference and control language if match is found

        # If control string not found
        return "Control string not found", None

    except FileNotFoundError:
        return f"File {csv_filename} not found.", None

#Function to search for the reference in the CSV and get the control string
def search_reference(csv_filename, reference):
    try:
        with open(csv_filename, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row

            for row in reader:
                ref = row[0]  # First column (Reference)
                control_language = row[1]  # Second column (Control Language)
                control_str = row[2]  # Third column (Control String)

                if ref == reference:
                    return control_str, control_language

        # If reference not found
        return "Reference not found", None

    except FileNotFoundError:
        return f"File {csv_filename} not found.", None

def convert_command(re_string):
    return re_string.replace('0', 'a').replace('1', 'b')

def find_tokens(reference, control_language, data):
    # Remove single quotes from reference if present
    reference = reference.strip("'")

    # Split the reference into numbers
    numbers = list(map(int, reference.split('-')))

    token_names = []
    tokens_in_order = []

    for num in numbers:
        token = next((item for item in data if item["#"] == num), None)
        if token:
            token_names.append(token["MT"])
            tokens_in_order.append((num, token))
        else:
            tokens_in_order.append((num, None))

    if token_names:
        print("Command : ", " ".join(token_names))
        print("Tokens Found:")

        # Iterate through the tokens and process each one
        for num, token in tokens_in_order:
            if token:
                print(f"{num}. {token['MT']}")
                print(f"The RE for {token['MT']} is : {token['RE']}")

                print("DFA of that RE is :")
                dfa = regex_to_dfa(token['RE'])
                dfa.print_dfa()
                print("\n")
                print("Type 3 to Type 2 Conversion (Interpreter) :")
                dfa.print_bnf()
                print("\n")
                print("Persistent Symbol Table :")
                dtm = regex_to_dtm(token['RE'])
                dtm.print_dtm()

                print("\n\n--------------------------------------\n\n")
            else:
                print(f"Token not found for reference {num}")

        #make a string REs of all the tokens without spaces
        token_REs = []
        for token in tokens_in_order:
            if token[1]:
                token_REs.append(token[1]['RE'])

        #convert the REs to a single RE as a string
        RE_string = "".join(token_REs)
        print("The RE of the command is : ", RE_string)
        RE = convert_command(RE_string)
        print("The command in a and b is : ", RE, "\n")
        converter = RegexToCFG()
        cfg = converter.regex_to_cfg(RE)
        print("Context-Free Grammar (CFG) : ")
        converter.print_cfg()
        print("\n")
        print("Type Checking. Giving weight of a to int and b to char : ")
        cfg_with_tc = RegexToCFG_TC()
        cfg_tc = cfg_with_tc.regex_to_cfg_with_type_checking(RE)
        cfg_with_tc.print_cfg()
        print("\n")
        print("Optimized CFG : ")
        Optimizer = OptCFG()
        optimized_cfg = Optimizer.optimize_cfg(RE)
        Optimizer.print_cfg()

        print("\n\n======================================\n\n")
        print("Executing the command")
        #make a string of all the tokens without spaces
        token_string = "".join(token_names)
        execute_command(token_string)
    else:
        print("No tokens found.")

# Main program
if __name__ == "__main__":
    print("How do you want to enter the command?")
    print("1. By Control String")
    print("2. By Command")
    choice = int(input("Enter your choice: "))

    if choice == 2:
        # Ask user for command input
        command = input('Enter Command, i.e. ANT << " " ;')

        # Split the command into tokens by space
        tokens = command.split()

        # Find the reference number of each token and make it in form of '1-2-3'
        reference = "\'"
        for token in tokens:
            for item in data:
                if item["MT"] == token:
                    reference += str(item["#"]) + "-"
                    break

        # Remove the last '-' if reference is not empty
        if reference:
            reference = reference[:-1]
            reference += "\'"    
        
        # Search for the reference and get the control string and control language
        control_string, control_language = search_reference('output.csv', reference)

    elif choice == 1:
        # Ask user for Control String input
        control_string = input("Enter Control String (unique ID): ")

        # CSV file to search (make sure this matches the file you generated earlier)
        csv_filename = 'output.csv'

        # Search for the Control String and get the reference and control language
        reference, control_language = search_control_string(csv_filename, control_string)

    else:
        print("Invalid choice.")
        exit()

    # Check if Control String or Reference is found
    if reference and control_language:
        print(f"Control Language: {control_language}")
        print(f"Reference: {reference}")
        print(f"Control String: {control_string}")

        # Find tokens and print the result, and perform the tasks
        find_tokens(reference, control_language, data)
    else:
        print("Syntax Error")