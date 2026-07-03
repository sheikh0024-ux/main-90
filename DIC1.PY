# Create a sample dictionary containing some key-value pairs
data_dict = {
    "apple": "A sweet red or green fruit.",
    "banana": "A long yellow tropical fruit.",
    "cherry": "A small, round stone fruit.",
    "date": "A sweet, brown, oval fruit."
}

# Ask the user to input the key they want to search for
search_key = input("Enter the key you want to find: ")

# Check if the key exists in the dictionary and print the result
if search_key in data_dict:
    print(f"The value for '{search_key}' is: {data_dict[search_key]}")
else:
    print(f"Sorry, the key '{search_key}' was not found.")