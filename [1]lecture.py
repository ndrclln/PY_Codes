"""Input and output.

How to input variable using python.
"""

#Output - print()
print("Hello world.")
print()

#Input - variable = input("prompt")
name = input("What is your name? ")
like = input("What do you like? ")

print()
print(f"{name} likes {like}")

print()
"""Variable.

Assigning values to a variable.
"""

team1 = "Liverpool"
team2 = "Chelsea"
score1 = 4
score2 = 3

"""F-string

print (f"")
Variable must be inclosed of {}.
"""

print(f"{team1} versus {team2}")
print(f"Final score: {score1} to {score2}")

print()
"""String.

Qoute Marks - ('), ("), \' \".
len() - used to know the size of a String
        ex. 
            greet = "Hello"
            len(greet) | 5 (Output)

Concatenation - combining two or more strings'
              - "+"
"""

first_name = input("What is your first name? ")
last_name = input("What is your last name? ")

print()
print(f"Your first name is {len(first_name)} letters long")
print(f"Your last name is {len(last_name)} letters long")


"""Basic arithmetic.

type() - used to identify the data type of the Variable.
format() - used to specify the number of decimal.
         - format(variable name, ".2f (if two decimal places)")
order precedence - PEMDAS
"""

print()
meters = 10
meter2feet = 3.28
feet = meters * meter2feet

print(f" {feet} feet")


"""Comments.

#single line
"""
