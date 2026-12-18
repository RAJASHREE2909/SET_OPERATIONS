text = input("Enter a sentence: ")

letters = set(text.lower())

alphabet = set("abcdefghijklmnopqrstuvwxyz")

if alphabet.issubset(letters):
    print("Pangram")
else:
    print("Not a Pangram")