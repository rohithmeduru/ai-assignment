from rapidfuzz import process, fuzz

names = [
    "Geetha","Gita","Gitu","Geeta","Githa",
    "Rohit","Rohith","Rohita","Rohitha",
    "Suresh","Sures","Suresha",
    "Anita","Anitha",
    "Kiran","Kiraan","Kiranth",
    "Priya","Priyanka","Prya",
    "Rahul","Raghul","Raul",
    "Sneha","Snehaa","Sneh",
    "Vikram","Vickram","Vikraan"
]

def find_matches(user_input):
    matches = process.extract(
        user_input,
        names,
        scorer=fuzz.ratio,
        limit=5
    )
    return matches

user_input = input("Enter name: ")

matches = find_matches(user_input)

print("\nBest Match:")
print(matches[0])

print("\nOther Matches:")
for match in matches:
    print(match)