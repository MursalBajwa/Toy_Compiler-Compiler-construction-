# control_string.py
import csv
import itertools
import uuid  # Import the uuid library for generating unique strings

# Generate the infinite combinations of 'a' and 'b'
def generate_combinations():
    chars = ['a', 'b']

    # Use itertools.product to generate combinations of increasing length
    for length in itertools.count(1):
        for comb in itertools.product(chars, repeat=length):
            yield ''.join(comb)

# Generate the required pattern in the first column
def generate_pattern():
    pattern = []
    for i in range(1, 51):
        for j in range(i, 51):
            # Add a single quote to force text format in spreadsheet programs
            pattern.append(f"'{i}-{j}'")
    #adding 20 commands (updated references)
    pattern.append("'1-39-25-25-26'") # ANT<<" ";
    pattern.append("'21-27-28'")  # ART()
    pattern.append("'24-44-45'")  # ERA{}
    pattern.append("'22-27-28-26'")  # RAT();
    pattern.append("'8-26'")  # NOT;
    pattern.append("'2-40-26'")  # TAN>>;
    pattern.append("'21-27-3-28'")  # ART(ATE)
    pattern.append("'21-27-4-28-26'")  # ART(EAT);
    pattern.append("'15-44-45'")  # SEA{}
    pattern.append("'49-5'")  # ~TEA
    pattern.append("'42-6-43'")  # [TEN]
    pattern.append("'41-13'")  # &&SET
    pattern.append("'3-29-6'")  # ATE+TEN
    pattern.append("'3-30-6-26'")  # ATE-TEN;
    pattern.append("'44-19-45'")  # {TOO}
    pattern.append("'44-20-45-26'")  # {EON};
    pattern.append("'49-4-26'")  # ~EAT;
    pattern.append("'42-18-43-26'")  # [TOE];
    pattern.append("'7-27-14-28-46'")  # NET(SAT)?
    pattern.append("'49-42-17-43'")  # ~[SOT]
    return pattern

# Generate a unique control string for each row
def generate_control_string():
    return str(uuid.uuid4())  # Use uuid4 to generate a random unique identifier

# Write the CSV file with the pattern, infinite combinations, and random control strings
def write_csv(pattern, filename='output.csv'):
    try:
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Refrence', 'Control Language', 'Control String'])  # Add new header for Control String

            # Generate infinite combinations
            combination_generator = generate_combinations()

            # Write each pattern, corresponding combination, and unique control string to the CSV
            for p in pattern:
                combination = next(combination_generator)  # Get the next combination
                wrapped_combination = f"(a+b)*{combination}(a+b)*"
                control_string = generate_control_string()  # Generate a unique control string
                writer.writerow([p, wrapped_combination, control_string])
        
        print(f"CSV file has been saved to {filename} in the current directory.")
    
    except Exception as e:
        print(f"Error saving CSV: {e}")

# Main logic
if __name__ == "__main__":
    # Generate the pattern for column 1
    pattern = generate_pattern()

    # Write the CSV with the pattern, infinite combinations, and control strings
    write_csv(pattern)