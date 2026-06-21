def sum_digits(n):
    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)
print(sum_digits(456)) 

def reverse_string(s):
    if len(s) == 0:
        return ""
    return s[-1] + reverse_string(s[:-1])

print(reverse_string("Python"))

contacts = ["Alice", "Bob", "Charlie", "David", "Eve"]
user_input = input("Who are you looking for? ")

found = False

for i in range(len(contacts)):
    if contacts[i] == user_input:
        print(f"Found {user_input} at index [{i}]")
        found = True
        break
if not found:
    print("Contact not found")