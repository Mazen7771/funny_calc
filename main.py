import json
import os
import sys
import math
import pygame
import numpy as np

####################################################################################################################################


print(""" nnnn_
        dGGGGMMb
       @p~qp~~qMb
       M|@||@) M|
       @,----.JM|
      JS^\__/  qKL
     dZP        qKRb
    dZP          qKKb
   fZP            SMMb
   HZM            MMMM
   FqM            MMMM
 __| ".        |\dS"qML
 |    `.       | `' \Zq
_)      \.___.,|     .'
\____   )MMMMMP|   .'
     `-'       `--' hjm
""")


"""
YO guys this the function section of the prgram where we all create the functions we want here
then we call them in the main section of the program. This is a good way to keep your code organized and easy to read
Please do not add new functions out of this section every function it should be created here first and called later in the main section
"""

"""
for all the functions it shoul be in this exact name do not change so for me during the program flow I don't struggle
to find the names of yall functions so here is the list of the functions that we need to create in this section

Mazin:
load_data()
save_data()
show_menu()
main()
calculator_menu()
solve_algebra()
shape_area()
add_clip()
update_clip()

Omer:
mp3_manager()
view_clips()
delete_clip()
play_random_clip()
toggle_mute()
division()

Monzer:
start_session()
add_history()
view_history()
clear_history()
history_menu()
get_number()
addition()
subtraction()
multiplication()
"""

# show_menu() so the user can choose what they want to do

def show_menu():
    global menu_choice
    print("1. Calculator")
    print("2. Manage clips")
    print("3. Manage history")
    print("4. Mute")
    print("5. Exit")
    menu_choice = int(input("Enter your choice (1-5): "))

#calculator_menu so the user in the calculator can choose what they want to do

def calculator_menu():
    global calc_choice
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. solve algebraic equations")
    print("6. find an area of a shape")
    print("7. Back to main menu")
    calc_choice = int(input("Enter your choice (1-7): "))

# load_data function to load the saved data from data.json and returns empty data if the file does not exist

def load_data():
    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"history": [], "clips": []}
    return data

# save_data function to save the data to data.json

def save_data(data):
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# solve_algbra() function to solve all the algebra equations by entering therequired values

def solve_algebra():
    print("1. Solve linear equations")
    print("2. Solve quadratic equations")
    print("3. solve cubic equations")
    print("4. solve rational equations")
    print("5. solve logarithmic equations")
    print("6. Back to calculator menu")
    algebra_option = int(input("Enter your option (1-6): "))
    #Option one 1
    if algebra_option == 1:
        def linear_equation():
            print("ax + b = 0 ")
            a = int(input("enter a: "))
            b = int(input("enter b: "))
            c = int(input("enter c: "))
            final_ans = int((c - b) / a)
            print(f"x = {final_ans}")
            wanna_continue = input("Do you wanna solve same type of equation again? (y/n)").lower
            if wanna_continue == "y":
                con = True
                while con:
                    linear_equation()
            else:
                solve_algebra()
        linear_equation()
    #option two 2
    elif algebra_option == 2:
        def quadratic_equation():
            print("ax^2 + bx + x = 0")
            a = int(input("enter a: "))
            b = int(input("enter b: "))
            c = int(input("enter c: "))
            if a == 0:
                print("Not a quadritic equation a can not be 0 ")
            else:
                discriminant = b**2 - 4 * a * c
                if discriminant < 0:
                    print("No real roots")
                    solve_algebra()
                elif discriminant == 0:
                    x = -b / (2 * a)
                    print(f"x1 = {x}")
                    print(f"x2 = {x}")
                    solve_algebra()
                else:
                    root_d = math.sqrt(discriminant)
                    x1 = (-b + root_d) / (2 * a)
                    x2 = (-b - root_d) / (2 * a)
                    print(f"x1 = {x1}")
                    print(f"x2 = {x2}")
                    solve_algebra()
        quadratic_equation()
    #option three 3
    elif algebra_option == 3:
        def cubic_equation():
            print("ax^3 + bx^2 + cx + d = 0")
            a = float(input("enter a: "))
            b = float(input("enter b: "))
            c = float(input("enter c: "))
            d = float(input("enter d: "))
            if a == 0:
                print("Not a cubic equation (a cannot be 0).")
            else:
                p = (3 * a * c - b**2) / (3 * a**2)
                q = (2 * b**3 - 9 * a * b * c + 27 * a**2 * d) / (27 * a**3)
                shift = b / (3 * a)
                delta = (q / 2) ** 2 + (p / 3) ** 3
                if delta >= 0:
                    sqrt_d = math.sqrt(delta)
                    raw_u = -q / 2 + sqrt_d
                    raw_v = -q / 2 - sqrt_d
                    u = math.copysign(abs(raw_u) ** (1 / 3), raw_u)
                    v = math.copysign(abs(raw_v) ** (1 / 3), raw_v)
                    x1 = (u + v) - shift
                    print(f"x1 = {x1}")
                    if abs(delta) < 1e-12:
                        print(f"x2 = {-u - shift}")
                    else:
                        print("Other two roots are complex.")
                else:
                    r = math.sqrt(-(p**3) / 27)
                    cos_arg = max(-1.0, min(1.0, (-q / 2) / r))
                    phi = math.acos(cos_arg)
                    m = 2 * math.sqrt(-p / 3)
                    x1 = m * math.cos(phi / 3) - shift
                    x2 = m * math.cos((phi + 2 * math.pi) / 3) - shift
                    x3 = m * math.cos((phi + 4 * math.pi) / 3) - shift
                    print(f"x1 = {x1}")
                    print(f"x2 = {x2}")
                    print(f"x3 = {x3}")
        cubic_equation()
    #option four 4
    elif algebra_option == 4:
        def rational_equations():
            print("(a*x + b) / (c*x + d) = (e*x + f) / (g*x + h)")
            a = int(input("enter a: "))
            b = int(input("enter b: "))
            c = int(input("enter c: "))
            d = int(input("enter d: "))
            e = int(input("enter e: "))
            f = int(input("enter f: "))
            g = int(input("enter g: "))
            h = int(input("enter h: "))
            if (c == 0 and d == 0) or (g == 0 and h == 0):
                print("Not a valid rational equation: denominator cannot be 0.")
            else:
                A = a * g - e * c
                B = (a * h + b * g) - (e * d + f * c)
                C = b * h - f * d
                disc = B**2 - 4 * A * C
                if A == 0 and B == 0:
                    if C == 0:
                        print("Infinitely many solutions (except where denominators equal 0).")
                    else:
                        print("No solution.")
                elif A == 0:
                    x = -C / B
                    if (c * x + d == 0) or (g * x + h == 0):
                        print("Extraneous root rejected:", x)
                    else:
                        print("x =", x)
                elif disc < 0:
                    print("No real solutions.")
                elif disc == 0:
                    x = -B / (2 * A)
                    if (c * x + d == 0) or (g * x + h == 0):
                        print("Extraneous root rejected:", x)
                    else:
                        print("x =", x)
                else:
                    x1 = (-B + math.sqrt(disc)) / (2 * A)
                    x2 = (-B - math.sqrt(disc)) / (2 * A)

                    if (c * x1 + d == 0) or (g * x1 + h == 0):
                        print("Extraneous root rejected:", x1)
                    else:
                        print("x1 =", x1)

                    if (c * x2 + d == 0) or (g * x2 + h == 0):
                        print("Extraneous root rejected:", x2)
                    else:
                        print("x2 =", x2)
        rational_equations()
# This is just pure math don't get confuse about it I just flipped (ax+b)/(cx+d) = (ex+f)/(gx+h) into A*x^2 + B*x + C = 0 via cross-multiply
# Blocks dead denominators first theh runs 0=0/no-cap/linear/disc branches and yeets fake roots
    #option five 5
    elif algebra_option == 5:
        def logarithmic_eqation():
            print("log_b(a*x + c) = d")
            b = int(input("enter b (base): "))
            a = int(input("enter a: "))
            c = int(input("enter c: "))
            d = int(input("enter d: "))

            if b <= 0 or b == 1:
                print("Invalid log base: b must be > 0 and != 1.")
            elif a == 0:
                if c <= 0:
                    print("Invalid log argument: c must be > 0.")
                elif math.log(c) / math.log(b) == d:
                    print("True for all x.")
                else:
                    print("No solution.")
            else:
                rhs = b ** d
                x = (rhs - c) / a
                if a * x + c <= 0:
                    print("Extraneous root rejected:", x)
                else:
                    print("x =", x)
    else:
        show_menu()


"""THIS THE END OF THE FUNCTION SECTION OF THE PROGRAM NOW WE WILL START THE MAIN SECTION OF THE PROGRAM"""

"""MAIN SECTION OF THE PROGRAM"""


