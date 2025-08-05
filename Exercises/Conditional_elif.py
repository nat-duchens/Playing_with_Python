# -*- coding: utf-8 -*-
"""
Created on Mon May 12 14:53:41 2025

@author: Natalie

Trying to use elif
"""

its_raining = True
temperature = int(input("enter the temperature in C°"))
if temperature >= 18: 
    print("I will not bring an umbrella or a coat")
elif its_raining == True:
    print("I will bring an umbrella and a coat")
else:
    print("I will only wear a coat")


