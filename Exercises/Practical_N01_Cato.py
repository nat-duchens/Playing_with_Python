# -*- coding: utf-8 -*-
"""
Created on Tue May  6 15:46:43 2025

@author: Nat

Practical Questionnaire
"""

"""
Question 1  
A well-known measure of body mass relative to height is the BMI (Body Mass Index).  
To calculate it, a person's mass and height are used. The equation is:

BMI = mass / (height ^ 2)

Where mass is in kilograms and height in meters.

To solve this problem and the ones that follow,  
you must write the missing code in the indicated space.  
Assume that variables named `mass` and `height` already exist  
and contain the required values (do not ask the user for input).  
Perform the necessary calculations and store the result in a variable called `bmi`.

def bmi(mass, height):
  bmi = 0
  # from here down you must modify the program
  # update the variable bmi
  # remember that the data is stored in the variables mass and height
  return bmi
"""

# Result N#1

def bmi(mass, height):
  bmi = 0
  # from here down you must modify the program
  # update the variable bmi
  # remember that the data is stored in the variables mass and height
  bmi = mass / (height ** 2)
  return bmi
  

"""
Question 2  
To get some statistics from a trip,  
write a program that, given a distance,  
outputs the speed in kilometers per hour and in meters per second.  

There are two variables: `time` in seconds and `distance` in kilometers.  
Your program must store in the variable `result` a string.  

For example, given:

time = 1  
distance = 0.01

The variable `result` should contain:  
"The speed is 36.0 km/h or 10.0 m/s"

To solve this problem,  
write the missing code in the indicated space.  
Assume that variables named `time` and `distance` already exist  
and contain the required values (do not ask the user for input).  
Perform the necessary calculations and store the result in a variable called `result`.

def speed(distance, time):
  result = ""
  # from here down you must modify the program
  # update the variable result
  # remember that the data is stored in the variables distance and time
  return result
"""

# Result N#2

def speed(distance, time):
  result = ""
  # from here down you must modify the program
  # update the variable result
  # remember that the data is stored in the variables distance and time
  speed_kmh = (distance / time) * 3600
  speed_ms = (distance * 1000) / time
  result = "The speed is " + str(speed_kmh) + " km/h or " + str(speed_ms) + " m/s"
  return result


"""
Considering that variables can store any type of data,  
in this exercise we will use boolean variables.  
In computing, a well-known operator is the logical XOR (exclusive OR),  
which, given two boolean expressions a and b,  
returns True only if one of them is True,  
and False in all other cases.

For example:

result = True XOR False  → result is True  
result = True XOR True   → result is False  
result = False XOR False → result is False

def xor(a, b):
  xor = False
  # from here down you must modify the program
  # update the variable xor
  # remember that the data is stored in the variables a and b
  return xor
"""

# Result N#3

def xor(a, b):
  xor = False
  # from here down you must modify the program
  # update the variable xor
  # remember that the data is stored in the variables a and b
  xor = a != b
  return xor
