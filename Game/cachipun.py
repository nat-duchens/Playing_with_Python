# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 11:22:32 2025

@author: Natalie 

Game: "Cachipun"
"""
import random as rd

# Machine play

def machine():
    play = rd.randrange(0, 3)
    if play == 0:
        return "rock"
    if play == 1:
        return "paper"
    if play == 2:
        return "scissor"

# To interact with the machine

def match(play):
    python = machine()
    
    print("Python played: " + python)
    
    if play == python:
        return 0
    if play == "rock" and python == "paper":
        return -1
    if play == "rock" and python == "scissor":
        return 1
    if play == "paper" and python == "scissor":
        return -1
    if play == "paper" and python == "rock":
        return 1
    if play == "scissor" and python == "rock":
        return -1
    if play == "scissor" and python == "paper":
        return 1

# Define the game and text results
   
def cachipun(round = 1):
    
    games = list()
    
    for i in range(0, round):
        print("Round: " + "#" + str(i+1))
        print("Play: rock, paper or scissor")
        player = input()
        game = match(player)
        games.append(game)
        print("________________")
        
    if sum(games) == 0:
        print("Tie")
    if sum(games) > 0:
        print("You win")
    if sum(games) < 0:
        print("You lose")
        
cachipun(3)
    
    