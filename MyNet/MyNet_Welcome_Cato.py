"""
Let's start working on our network. Download and examine the contents of the file 
"MiRedS2-Bienvenida.py". This is your first approach to the social network project.

RUN THE CODE

To begin, we will use the tools we know to perform some actions. First, you will need 
to run the code to display a welcome message on the screen and print the name of the network 
"My Network". Next, we ask you to request some information from the user to start building 
their profile. All user information will be stored in variables. Finally, you are asked 
to print the collected user data to the screen.

In the code, you will find comments to guide you through the steps mentioned above. 
Run the code and observe what happens. Once you fully understand the program, we invite 
you to solve the following exercise.

EXERCISE 1

Write 3 user input requests, for example, gender, phone number, city of residence, 
country of birth, and address. Store these data in appropriately typed variables and 
finally print them using the "print" function. You may add as many lines of code as necessary.

Once you run the code and complete Exercise 1, answer the questions in the quiz that follows 
to verify you have done everything correctly.
"""

# Hello, to start our social network project, we will use the tools
# we know to perform some actions.
#
# First, we will display a message welcoming the user
# and showing the name of the network.

# Then, we will ask the user for some information to build their profile,
# and store this information in variables.

# Finally, we will print all the data we have collected and allow
# the user to write a status message.

# I invite you to review the code, read the comments, and understand the data types
# we are using in each case.

# To learn more about the user, we’ll ask for some data.
# For example, their birth year, and we’ll use this to estimate the user's age.
# How? We'll use a variable to store the result of the age calculation.
# This will be an integer variable.

# Next, we'll ask the user's height in meters. This is a float value,
# and we’ll use this to calculate centimeters.

# Finally, we'll print the user data using print and ask for
# a message to display.

############################################################
# First, we will display a welcome message with the name of the network.
# You can modify this message to represent your own network name.
# Note: using triple quotes """ also defines a string that includes newlines.

print("Welcome to ... ")
print("""
              _                  __
   ____ ___  (_)  ________  ____/ /
  / __ `__ \/ /  / ___/ _ \/ __  /
 / / / / / / /  / /  /  __/ /_/ /
/_/ /_/ /_/_/  /_/   \___/\__,_/

""")

# First interaction: Ask for the user's name and store it in a string variable
name = input("To start, tell me your name: ")
print()
print("Hi", name, ", welcome to My Network")
print()

# Second interaction: Ask for the birth year and use it to estimate age
year = int(input("To set up your profile, tell me the year you were born: "))
age = 2025 - year - 1
print()

# Third interaction: Ask for the user's height in meters and convert it to meters and centimeters
height = float(input("Tell me more about you to complete your profile. How tall are you (in meters)? "))
height_m = int(height)
height_cm = int((height - height_m) * 100)

# Fourth interaction: Ask for the number of friends
num_friends = int(input("Great. Finally, how many friends do you have? "))

# Print a summary of the collected data
print()
print("Very well,", name, ". Then we can create a profile with this data.")
print("--------------------------------------------------")
print("Name:    ", name)
print("Age:     ", age, "years old")
print("Height:  ", height_m, "meter(s) and", height_cm, "centimeter(s)")
print("Friends: ", num_friends)
print("--------------------------------------------------")
print("Thanks for the information. We hope you enjoy My Network.")
print()

# Ask for a status message
message = input("Now let’s publish your first message. What are you thinking today? ")
print()
print("--------------------------------------------------")
print(name, "says:", message)
print("--------------------------------------------------")

# Exercise 1: Request additional user data
print()

# Gender
gender = input("We need to know a bit more about you, such as your gender: ")
print()

# Phone number
phone = input("Enter your mobile phone number (remember the country code: +): ")
print()

# City and country of birth
city = input("We also need to know your city and country of birth. First, the city: ")
print()
country = input("Now the country: ")
print()

print("Let’s review your information.")
print("--------------------------------------------------")
print("Name:    ", name)
print("Age:     ", age, "years old")
print("Height:  ", height_m, "meter(s) and", height_cm, "centimeter(s)")
print("Friends: ", num_friends)
print("Gender:  ", gender)
print("Phone:   +", phone)
print("City of Birth: ", city)
print("Country of Birth: ", country)
print("--------------------------------------------------")
print("Now your profile in My Network is complete.")
print()

# We’ll use a boolean variable to track whether the user wants to continue
continue_using = True

# This loop runs until the user decides to exit
while continue_using:

    # Ask the user for their choice
    write_message = str(input("Do you want to write a message? (Y/N) "))

    # Accept "Y", "y", or nothing as affirmative
    if write_message == "Y" or write_message == "y" or write_message == "":
        message = input("Let's publish a message. What are you thinking today? ")
        print()
        print("--------------------------------------------------")
        print(name, "says:", message)
        print("--------------------------------------------------")
    elif write_message == "N" or write_message == "n":  # Exit the loop
        continue_using = False
    else:
        continue_using = False

# Exit message
print("Thanks for using My Network. See you soon!")

# You can now write as many messages as you want.
# Note we used a while loop to keep asking for a message
# until the user writes something other than "Y".

# But social networks can do more than just sending messages.

# We propose the following challenges:
# 1. This program ends whenever 'write_message' is not "Y" or "y".
#    Modify it so that it only ends when the user enters "N" or "n".
#    If they type something else, ask again.
#
# 2. Modify this menu to allow the user to perform more actions.
#    For example, you can add an action that allows the user to change their name.

print("""
              
.__   __.      ___   .___________.
|  \ |  |     /   \  |           |
|   \|  |    /  ^  \ `---|  |----`
|  . `  |   /  /_\  \    |  |     
|  |\   |  /  _____  \   |  |     
|__| \__| /__/     \__\  |__|     

""")