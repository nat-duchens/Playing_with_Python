# -*- coding: utf-8 -*-
"""
Created on Mon Apr 28 14:49:46 2025

@author: Natalie

Create a Data Base: "Poems by  female Chilean authors"
    
"""
import sqlite3

connection = sqlite3.connect('poems.db')

cursor = connection.cursor()

cursor.execute(''' CREATE TABLE IF NOT EXISTS poets
                   (id INTEGER PRIMARY KEY,
                    author TEXT NOT NULL,
                    poem TEXT NOT NULL,
                    publication_date TEXT)''')

connection.commit()

cursor.close()
connection.close()