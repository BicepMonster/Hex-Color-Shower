# Author: Zhi Gao
# ULID: C00571719
# Course/Section: CMPS 150 – Lecture Section # 004
# Assignment: pa4
# Date Assigned: Monday, October 20, 2025
# Date/Time Due: Saturday, October 25, 2025 –- 11:59 pm
#
# Description: This program uses string processing methods to extract and analyze
# information from a color code written in hexadecimal (RGB) format
# and uses tkinter to view the color in a small window.
#
# Certification of Authenticity:
# I certify that this assignment is entirely my own work.
import tkinter as tk
while True:
    error=0
    user=input("Enter a hex color code:#")    
    clean=user.upper().strip()
    for i in range(0,len(clean)):
        if clean[i] not in "0123456789ABCDEF":
            error+=1
    if error>0:
        print("Please Enter Characters Only in base 16")
        continue
    elif error==0:
        if len(clean)!=6:
            print("Please Enter Only 6 Character")
            continue
        elif len(clean)==6:
            color="#" + clean
            first_two=clean[:2]
            second=clean[2:4]
            third=clean[4:]
            dec_one=int(first_two,16)
            dec_two=int(second,16)
            dec_three=int(third,16)
            print(f"{'Color':10}{'Hex':10}{'Decmial':10}")
            print("-"*27)
            print(f"{'Red':10}{first_two:<10}{dec_one}")
            print(f"{'Green':10}{second:<10}{dec_two}")
            print(f"{'Blue':10}{third:<10}{dec_three}")
            if dec_one==dec_two==dec_three:
                print("This color is neutral")
            elif max(dec_one,dec_two,dec_three)==dec_one:
                print("This color is mostly red → \U0001f525 Warm.")
            elif max(dec_one,dec_two,dec_three)==dec_three:
                print("This color is mostly blue → ❄ Cool.")
            elif max(dec_one,dec_two,dec_three)==dec_two:
                print("This color is  mostly green -> \U0001f343 Calm")
    while True:
        yes_no=input(f"Would you like to display the color {color} (y/n):")
        if yes_no=="y":
            #display the window
            window=tk.Tk()
            #give the window a title
            window.title("Color Viewer")
            #label is one of the widget in tkinter use to display items which in  this case is use to display color
            # i use label instead of frame it is not wrong it is just another way of doing it
            label=tk.Label(
                #the color variable will be in place of bg="background"
                bg=color,
                #height and width are self explain dont need me to beat yap abt it
                height=10,
                width=30
            )
            #look at my top comment font is nesscary for the task
            label_color=tk.Label(
                text=f"Color:{color}",
                height=2,
                font=("Arial",14)
            )
            #grid is one of tkinter way of placement in the gui row is across and column is down padx and pady is use to give space between the different widget
            label.grid(row=0,column=0,padx=20,pady=20)
            #look at my top comment
            label_color.grid(row=1,column=0)
            #update the window as we go
            window.mainloop()
            break
        elif yes_no=="n":
            break
        else:
            print("Enter y or n")

