r = '\033[31m'
g = '\033[32m'
b = '\033[34m'
m = '\033[35m'
c = '\033[36m'
y = '\033[33m'
x = '\033[0m'
gay = 0

def presets():
    print("Which preset would you like to use? Type its number:")
    print(f"1. {m}Apollo{x} \n2. {c}Rivers{x} \n3. {g}Dionys{x} \n4. {b}Douran{x} \n\n5. {r}Aradia{x} \n6. {y}Sollux{x} \n7. {c}Terezi{x} \n8. {m}Eridan{x}")
    print(f"(For {b}Douran{x}, put your sentence in [brackets]; for {r}Aradia{x}, {y}Sollux{x}, and {m}Eridan{x}, type in all lowercase; for {c}Terezi{x}, type in all UPPERCASE)")
    preset = int(input())
    return preset

def acquire_quirk():
    replacements = {}
    num = int(input("How many replacements do you need to be made? \nIf you want to use a preset, type 0.\n"))
    if num == 0:
        gay = presets()
        if gay == 1:
            replacements = {
                'a': '★',
                'A': '★'
            }
        elif gay == 2:
            replacements = {
                'w': '=w=',
                'W': '=W=',
                'v': '=v=',
                'V': '=V='
            }
        elif gay == 3:
            replacements = {
                'a': '♤',
                'A': '♤',
                'o': '♡',
                'O': '♡'
            }
        elif gay == 4:
            replacements = {
                'a': '@',
                'e': '3',
                'c': '<',
                'h': 'hh',
                'i': '1',
                'o': '()',
                '[': '((★ ',
                ']': ' ★))'
            }
        elif gay == 5:
            replacements = {
                'o': '0'
            }
        elif gay == 6:
            replacements = {
                'i': 'ii',
                's': '2'
            }
        elif gay == 7:
            replacements = {
                'A': '4',
                'E': '3',
                'I': '1'
            }
        elif gay == 8:
            replacements = {
                'w': 'ww',
                'v': 'vv',
                'ing': 'in'
            }
        else:
            print("Error")
    for i in range(num):
      old = input(f"Enter character {i+1} to replace: ")
      new = input(f"Enter what to replace '{old}' with: ")
      replacements[old] = new
    return replacements

def replace(text, replacements):
    for old,new in replacements.items():
        text = text.replace(old, new)
    return text

def main():
    print(f"Welcome to {m}Apollo's {x}typing quirk generator!'-'@")
    print(f"{b}Note: you'll have to add the lowercase and uppercase versions of letters as two separate replacements.{x}\n")
    replacements = acquire_quirk()
    print("Your quirk:")
    for old,new in replacements.items():
        print(f"'{old}' -> '{new}'")
    text = 0
    while text != "[x]":
        text = input(f"\nEnter your text (type [x] to leave): ")
        newtext = replace(text, replacements)
        print(newtext)

main()
