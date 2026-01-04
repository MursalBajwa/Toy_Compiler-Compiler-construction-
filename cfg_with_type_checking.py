# cfg_with_type_checking.py
class RegexToCFG_TC:
    def __init__(self):
        self.cfg_rules = []  # Stores the generated CFG rules
        self.variable_count = 0  # Counter for generating new variables

    def regex_to_cfg_with_type_checking(self, regex):
        """
        Converts a given regex into a context-free grammar (CFG).
        Args:
            regex (str): The regular expression to be converted.
        Returns:
            list: A list of CFG rules.
        """
        start_var = self.new_variable()
        self.cfg_rules.append(f"S -> {start_var}")  # Define the start rule
        self.process_regex(regex, start_var)
        self.append_static_rules()  # Add static rules at the end
        return self.cfg_rules

    def process_regex(self, regex, current_var):
        """
        Process the given regex and generate CFG rules recursively.
        Args:
            regex (str): The regex to process.
            current_var (str): The current variable to associate with the regex.
        """
        regex = regex.replace('(', '').replace(')', '')  # Remove brackets from the regex

        if '|' in regex:
            # Handle union (|)
            parts = regex.split('|')
            for part in parts:
                sub_var = self.new_variable()
                self.cfg_rules.append(f"{current_var} -> {sub_var}")
                self.process_regex(part, sub_var)
        elif '*' in regex:
            # Handle Kleene star (*)
            base = regex.replace('*', '')
            base_var = self.new_variable()
            self.cfg_rules.append(f"{current_var} -> {base_var} {current_var} | epsilon")
            self.process_regex(base, base_var)
        elif len(regex) > 1:
            # Handle concatenation
            prev_var = current_var
            for i, char in enumerate(regex):
                next_var = self.new_variable() if i < len(regex) - 1 else None
                if next_var:
                    self.cfg_rules.append(f"{prev_var} -> {char} {next_var}")
                else:
                    self.cfg_rules.append(self.modify_terminal_rule(prev_var, char))
                prev_var = next_var
        else:
            # Handle single character
            self.cfg_rules.append(self.modify_terminal_rule(current_var, regex))

    def modify_terminal_rule(self, variable, terminal):
        """
        Modify terminal rules to include "a ; M" or "b ; N" based on the terminal value.
        """
        if terminal == 'a':
            return f"{variable} -> a ; M"
        elif terminal == 'b':
            return f"{variable} -> b ; N"
        else:
            return f"{variable} -> {terminal}"

    def new_variable(self):
        """Generate a new unique variable name."""
        self.variable_count += 1
        return f"V{self.variable_count}"

    def append_static_rules(self):
        """Append the static rules for M and N."""
        self.cfg_rules.append("M -> int")
        self.cfg_rules.append("N -> char")

    def print_cfg(self):
        for rule in self.cfg_rules:
            print(rule)