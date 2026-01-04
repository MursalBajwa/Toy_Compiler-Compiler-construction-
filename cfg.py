# cfg.py
class RegexToCFG:
    def __init__(self):
        self.cfg_rules = []  # Stores the generated CFG rules
        self.variable_count = 0  # Counter for generating new variables

    def regex_to_cfg(self, regex):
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
                    self.cfg_rules.append(f"{prev_var} -> {char}")
                prev_var = next_var
        else:
            # Handle single character
            self.cfg_rules.append(f"{current_var} -> {regex}")

    def new_variable(self):
        """Generate a new unique variable name."""
        self.variable_count += 1
        return f"V{self.variable_count}"
    
    def print_cfg(self):
        for rule in self.cfg_rules:
            print(rule)