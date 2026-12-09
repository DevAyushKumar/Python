'''Write a program to pronounnce list of names using win32 API. If your are given a list as follows: 

l = ["Rahul", "Nishant", "Harry"]

Your program should pronounce: 

Shoutout to Rahut
Shoutout to Nishant
Shoutout to Harry

Note: If you are not using windows, try to figure out how to do the same thing using somee other package '''

import os
names = ["Rahul", "Nishant", "Harry"]
for i in names:
    print(f"Shoutout to {i}")