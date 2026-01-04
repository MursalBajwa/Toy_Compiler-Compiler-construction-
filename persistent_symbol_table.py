# persistent_symbol_table.py
class DTM:
    def __init__(self, states, alphabet, start_state, accept_states, transitions):
        self.states = states
        self.alphabet = alphabet
        self.start_state = start_state
        self.accept_states = accept_states
        self.transitions = transitions

    def print_dtm(self):
        print("DTM States:", self.states)
        print("Alphabet in (Read | Write | Move) format:", self.alphabet)
        print("Start State:", self.start_state)
        print("Accept States:", self.accept_states)
        print("Transitions:")
        for (state, symbol), next_state in self.transitions.items():
            print(f"  δ({state}, {symbol}) -> {next_state}")
    
def regex_to_dtm(regex):
    if regex == "(0+1)*":
        states = {"q0"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q0"}
        transitions = {
            ("q0", "0 | 0 | R"): "q0",
            ("q0", "1 | 1 | R"): "q0",
        }
    elif regex == "0(0+1)*":
        states = {"q0", "q1", "q2"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q1"}
        transitions = {
            ("q0", "0 | 0 | R"): "q1",
            ("q0", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q1",
            ("q1", "1 | 1 | R"): "q1",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
        }
    elif regex == "0(0+1)*1":
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "0 | 0 | R"): "q1",
            ("q0", "1 | 1 | R"): "q3",
            ("q1", "0 | 0 | R"): "q1",
            ("q1", "1 | 1 | R"): "q2",
            ("q2", "0 | 0 | R"): "q1",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "0(0+1)*0":
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "0 | 0 | R"): "q2",
            ("q0", "1 | 1 | R"): "q3",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q1",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q1",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "001*(0+1)*":  # starts with 00
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "0 | 0 | R"): "q1",
            ("q0", "1 | 1 | R"): "q3",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "010*(0+1)*":  # starts with 01
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "0 | 0 | R"): "q1",
            ("q0", "1 | 1 | R"): "q3",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "100*(0+1)*":  # starts with 10
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q3",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "011*(0+1)*":  # starts with 01
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "0 | 0 | R"): "q1",
            ("q0", "1 | 1 | R"): "q3",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "101*(0+1)*":  # starts with 10
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q3",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "110*(0+1)*":  # starts with 11
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q3",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "111*(0+1)*":  # starts with 11
        states = {"q0", "q1", "q2", "q3"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q2"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q3",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q3",
            ("q2", "0 | 0 | R"): "q2",
            ("q2", "1 | 1 | R"): "q2",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
        }
    elif regex == "1001*(0+1)*":  # starts with 100
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q4",
            ("q2", "0 | 0 | R"): "q3",
            ("q2", "1 | 1 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    elif regex == "1010*(0+1)*":  # starts with 101
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q4",
            ("q2", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    elif regex == "1100*(0+1)*":  # starts with 110
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q4",
            ("q2", "0 | 0 | R"): "q3",
            ("q2", "1 | 1 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    elif regex == "1011*(0+1)*":  # starts with 101
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "0 | 0 | R"): "q2",
            ("q1", "1 | 1 | R"): "q4",
            ("q2", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    elif regex == "1101*(0+1)*":  # starts with 110
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q4",
            ("q2", "0 | 0 | R"): "q3",
            ("q2", "1 | 1 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    elif regex == "1110*(0+1)*":  # starts with 111
        states = {"q0", "q1", "q2", "q3", "q4"}
        alphabet = {"0 | 0 | R", "1 | 1 | R"}
        start_state = "q0"
        accept_states = {"q3"}
        transitions = {
            ("q0", "1 | 1 | R"): "q1",
            ("q0", "0 | 0 | R"): "q4",
            ("q1", "1 | 1 | R"): "q2",
            ("q1", "0 | 0 | R"): "q4",
            ("q2", "1 | 1 | R"): "q3",
            ("q2", "0 | 0 | R"): "q4",
            ("q3", "0 | 0 | R"): "q3",
            ("q3", "1 | 1 | R"): "q3",
            ("q4", "0 | 0 | R"): "q4",
            ("q4", "1 | 1 | R"): "q4",
        }
    else:
        raise NotImplementedError("Regex to DTM conversion for this case is not implemented.")
    
    return DTM(states, alphabet, start_state, accept_states, transitions)