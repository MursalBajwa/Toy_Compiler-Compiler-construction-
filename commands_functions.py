# commands_functions.py

def execute_printf():
    print("printf statement executed")
    print("Output stream initialized")
    print("Printing string literal")

def execute_if():
    print("if-condition encountered")
    print("Evaluating conditional expression")

def execute_do_loop():
    print("do-loop detected")
    print("Executing loop body at least once")

def execute_else():
    print("else block executed")
    print("Executing alternative branch")

def load_false_literal():
    print("Boolean literal detected")
    print("Value: false")

def execute_cin():
    print("cin statement executed")
    print("Reading input from standard input")

def if_with_int():
    print("if-condition with integer expression")
    print("Type: int")

def if_with_char():
    print("if-condition with character expression")
    print("Type: char")

def set_private_scope():
    print("Access specifier detected")
    print("Scope: private")

def apply_bitwise_not_string():
    print("Unary operator detected")
    print("Operator: bitwise NOT (~) on string")

def declare_array_float():
    print("Array declaration detected")
    print("Element type: float")

def logical_and_new():
    print("Logical AND operation detected")
    print("Dynamic memory allocation using new")

def add_int_float():
    print("Arithmetic expression detected")
    print("Operands: int + float")

def subtract_int_float():
    print("Arithmetic expression detected")
    print("Operands: int - float")

def execute_elseif():
    print("elseif block detected")
    print("Evaluating secondary condition")

def enter_main():
    print("main function detected")
    print("Program execution begins")

def apply_bitwise_not_char():
    print("Unary operator detected")
    print("Operator: bitwise NOT (~) on char")

def access_array():
    print("Array access detected")
    print("Indexing operation")

def execute_sizeof():
    print("sizeof operator detected")
    print("Computing memory size")

def set_protected_scope():
    print("Access specifier detected")
    print("Scope: protected")


# ===================== Command Dispatcher =====================
def execute_command(command):
    if command == 'ANT<<"";':
        execute_printf()
    elif command == "ART()":
        execute_if()
    elif command == "ERA{}":
        execute_do_loop()
    elif command == "RAT();":
        execute_else()
    elif command == "NOT;":
        load_false_literal()
    elif command == "TAN>>;":
        execute_cin()
    elif command == "ART(ATE)":
        if_with_int()
    elif command == "ART(EAT);":
        if_with_char()
    elif command == "SEA{}":
        set_private_scope()
    elif command == "~TEA":
        apply_bitwise_not_string()
    elif command == "[TEN]":
        declare_array_float()
    elif command == "&&SET":
        logical_and_new()
    elif command == "ATE+TEN":
        add_int_float()
    elif command == "ATE-TEN;":
        subtract_int_float()
    elif command == "{TOO}":
        execute_elseif()
    elif command == "{EON};":
        enter_main()
    elif command == "~EAT;":
        apply_bitwise_not_char()
    elif command == "[TOE];":
        access_array()
    elif command == "NET(SAT)?":
        execute_sizeof()
    elif command == "~[SOT]":
        set_protected_scope()
    else:
        print("Syntax Error")
        exit(0)
