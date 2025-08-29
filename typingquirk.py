r = '\033[31m'
g = '\033[32m'
b = '\033[34m'
m = '\033[35m'
c = '\033[36m'
y = '\033[33m'
x = '\033[0m'
import sys

print(f"Welcome to {m}Apollo's {x}typing quirk generator!'-'@")
print(f"{b}Note: you'll have to add the lowercase and uppercase versions of letters as two seperate replacements.{x}\n")
replacements = int(input("How many replacements do you need to be made? \nI can do up to 8. \nIf you want to use a preset, type 0.\n"))
if replacements == 1:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 2:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 3:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 4:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    in4 = input("What's the fourth character(s) you're replacing? ")
    out4 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3).replace(in4, out4)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 5:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    in4 = input("What's the fourth character(s) you're replacing? ")
    out4 = input("What are you replacing it with? ")
    in5 = input("What's the fifth character(s) you're replacing? ")
    out5 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3).replace(in4, out4).replace(in5, out5)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 6:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    in4 = input("What's the fourth character(s) you're replacing? ")
    out4 = input("What are you replacing it with? ")
    in5 = input("What's the fifth character(s) you're replacing? ")
    out5 = input("What are you replacing it with? ")
    in6 = input("What's the sixth character(s) you're replacing? ")
    out6 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3).replace(in4, out4).replace(in5, out5).replace(in6, out6)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 7:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    in4 = input("What's the fourth character(s) you're replacing? ")
    out4 = input("What are you replacing it with? ")
    in5 = input("What's the fifth character(s) you're replacing? ")
    out5 = input("What are you replacing it with? ")
    in6 = input("What's the sixth character(s) you're replacing? ")
    out6 = input("What are you replacing it with? ")
    in7 = input("What's the seventh character(s) you're replacing? ")
    out7 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3).replace(in4, out4).replace(in5, out5).replace(in6, out6).replace(in7, out7)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 8:
    in1 = input("What's the first character(s) you're replacing? ")
    out1 = input("What are you replacing it with? ")
    in2 = input("What's the second character(s) you're replacing? ")
    out2 = input("What are you replacing it with? ")
    in3 = input("What's the third character(s) you're replacing? ")
    out3 = input("What are you replacing it with? ")
    in4 = input("What's the fourth character(s) you're replacing? ")
    out4 = input("What are you replacing it with? ")
    in5 = input("What's the fifth character(s) you're replacing? ")
    out5 = input("What are you replacing it with? ")
    in6 = input("What's the sixth character(s) you're replacing? ")
    out6 = input("What are you replacing it with? ")
    in7 = input("What's the seventh character(s) you're replacing? ")
    out7 = input("What are you replacing it with? ")
    in8 = input("What's the eighth character(s) you're replacing? ")
    out8 = input("What are you replacing it with? ")
    start = 1
    while start > 0:
        originaltext = input("Enter your text (type [quit] to end the program): ")
        newtext = originaltext.replace(in1, out1).replace(in2, out2).replace(in3, out3).replace(in4, out4).replace(in5, out5).replace(in6, out6).replace(in7, out7).replace(in8, out8)
        print(newtext)
        if originaltext == "[quit]":
            break
elif replacements == 0:
    print("\nBelow are the presets you can use:\n")
    print(f"1. {m}Apollo Hawley{x}")
    print(f"2. {c}Rivers Cuohmo{x}")
    print(f"3. {g}Dionys Fruity{x}")
    print(f"4. {b}Diddlr Master{x}\n\n")
    preset = input("Choose your preset by typing its number: ")
    if preset == "1":
        start = 1
        while start > 0:
            originaltext = input("Enter your text (type [quit] to end the program): ")
            newtext = originaltext.replace("a", "★").replace("A", "★")
            print(newtext)
            if originaltext == "[quit]":
                sys.exit(0)
    elif preset == "2":
        start = 1
        while start > 0:
            originaltext = input("Enter your text (type [quit] to end the program): ")
            newtext = originaltext.replace("w", "=w=").replace("W", "=W=")
            print(newtext)
            if originaltext == "[quit]":
                sys.exit(0)
    elif preset == "3":
        start = 1
        while start > 0:
            originaltext = input("Enter your text (type [quit] to end the program): ")
            newtext = originaltext.replace("a", "♤").replace("A", "♤").replace("o", "♡").replace("O", "♡")
            print(newtext)
            if originaltext == "[quit]":
                sys.exit(0)
    elif preset == "4":
        start = 1
        while start > 0:
            originaltext = input("Enter your text (type [quit] to end the program): ")
            newtext = originaltext.replace("a", "@").replace("c", "<").replace("i", "1").replace("o", "()").replace("e", "3").replace("h", "hh")
            print(f"((★ {newtext} ★))")
            if originaltext == "[quit]":
                sys.exit(0)