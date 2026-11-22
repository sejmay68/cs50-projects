import sys
import csv

def main():
    expected_number_of_arguments = 3

    # Check for command-line usage
    if len(sys.argv) != expected_number_of_arguments:
        print("Usage: python filename.py database.csv sequence.txt")
        sys.exit(1)

    # Read database file into a variable
    database_filename = sys.argv[1]
    with open(database_filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        str_names = reader.fieldnames[1:]  # Skip the first column which is the name

    # Read DNA sequence file into a variable
    sequence_filename = sys.argv[2]
    with open(sequence_filename, 'r') as file:
        sequence = file.read().strip()

    # Find the longest match for each STR in the DNA sequence
    str_counts = {}
    for str_name in str_names:
        str_counts[str_name] = longest_match(sequence, str_name)

    # Check database for matching profiles
    with open(database_filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            match = True
            for str_name in str_names:
                if int(row[str_name]) != str_counts[str_name]:
                    match = False
                    break
            if match:
                print(row['name'])
                return

    # If no match found
    print("No match")

# Rest of the code remains the same

def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
