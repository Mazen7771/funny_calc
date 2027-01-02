import json  # Provides functions for reading JSON data and writing Python objects as JSON.
import math
import os
import sys
from pathlib import (
    Path,  # Provides an object-oriented interface for working with filesystem paths.
)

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
manager_menu()
history_menu()

Omer:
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
get_number()
addition()
subtraction()
multiplication()
"""


"""
MAZIN'S FUNCTIONS
"""
#main() to run the program flow 

def main():
    show_menu()
    if menu_choice == 1:
        calculator_menu()
        if calc_choice == 1:
            addition()
        elif calc_choice == 2:
            subtraction()
        elif calc_choice == 3:
            multiplication()
        elif calc_choice == 4:
            division()
        elif calc_choice == 5:
            solve_algebra()
        elif calc_choice == 6:
            shape_area()
        elif calc_choice == 7:
            show_menu()
        else:
            print('please choose a valid option')
            show_menu()
    elif menu_choice() == 2:
        mp3_manager()
        if manager_choice == 1:
            view_clips()
        elif manager_choice == 2:
            delete_clip()
        elif manager_choice == 3:
            add_clip()
        elif manager_choice == 4: 
            update_clip()
        elif manager_choice == 5:
            show_menu()
        else: 
            print('Please enter a valid option')
            mp3_manager()
    elif menu_choice == 3:
        history_menu()
    elif menu_choice == 4:
        toggle_mute()
    elif menu_choice == 5:
        print('Exiting the program...')
        sys.exit()
        

# history_menu() so the user can choose what they want to do in the history section
def history_menu():
    global history_choice
    print("1. View history")
    print("2. Clear history")
    print("3. Back to main menu")
    history_choice = int(input("Enter your choice (1-3): "))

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

# Load saved data from data.json. This is the read operation for the stored JSON data.

def load_data():
    # Check whether the JSON file exists before attempting to open it.
    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            # Convert the JSON text in the file into a Python dictionary.
            data = json.load(f)
    else:
        # Start with empty history and clips lists when no saved JSON file exists.
        data = {"history": [], "clips": []}
    return data

# Save a Python dictionary to data.json. This writes all current JSON data to disk.

def save_data(data):
    with open("data.json", "w", encoding="utf-8") as f:
        # Convert the Python dictionary to formatted JSON text and save it.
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

# shape_area function to find areas for different shapes

def shape_area():
    print("1. Square")
    print("2. Rectangle")
    print("3. Parallelogram")
    print("4. Rhombus")
    print("5. Trapezoid")
    print("6. Triangle")
    print("7. Triangle(Heron's)")
    print("8. Triangle(SAS)")
    print("9. Circle")
    print("10. Sector")
    print("11. Segment")
    print("12. Regular n-gon")
    print("13. Go back to the main menu")
    shape_option = int(input("enter your option number: "))
    if shape_option == 1:
        def square_area():
            print("s^2")
            s = float(input("enter a side's length: "))
            if s == 0:
                print("this not a square please try again: ")
                square_area()
            else:
                print(f"the area is: {s * s}")
                shape_area()
        square_area()

    elif shape_option == 2:
        def rectangle_area():
            print("l * w")
            l = float(input("enter the length: "))
            w = float(input("enter the width: "))
            if l <= 0 or w <= 0:
                print("this is not a rectangle please enter a correct input")
                rectangle_area()
            else:
                print(f"The area of this rectangle: {l * w}")
                shape_area()
        rectangle_area()

    elif shape_option == 3:
        def parallelogram_area():
            print("b * h")
            b = int(input("enter the base: "))
            h = int(input("enter the hight:"))
            if b == 0 or h == 0:
                print("this is not a parallelogram please enter the correct input")
                parallelogram_area()
            else:
                print(f"the area is: {h *b}")
                shape_area()
        parallelogram_area()

    elif shape_option == 4:
        def rhombus_area():
            print("1. 1/2 * d1 * d2")
            print("2. s^2 sin theta")
            formula = int(input("which formula do you wanna use(1 , 2): "))
            if formula == 1:
                d1 = float(input("enter d1: "))
                d2 = float(input("enter d2: "))
                if d1 == 0 or d2 == 0:
                    print("Please enter a proper value")
                    rhombus_area()
                else:
                    print(f"the area is: {d1 * d2}")
                    shape_area()
            elif formula == 2:
                s = float(input("enter the side value: "))
                theta = float(input("enter the angle between the sides: "))
                if s == 0 or theta == 0:
                    print("Please enter a proper value ")
                    rhombus_area()
                else:
                    print(f"the area is: {s**2 * math.sin(theta)}")
                    shape_area()
            else:
                print("invalid option please choose 1/2")
                rhombus_area()
        rhombus_area()

    elif shape_option == 5:
        def trapezium_area():
            print("(a + b)/2 * h")
            a = float(input("enter a: "))
            b = float(input("enter b: "))
            h = float(input("enter c: "))
            if h == 0:
                print("Please enter a valid value for h (hight can't be 0)")
                trapezium_area()
            else:
                print("the area is:", float(((a + b)/2) * h))
                shape_area()
        trapezium_area()

    elif shape_option == 6:
        def triangle_area():
            print("1/2 b h")
            b = float(input("enter the base: "))
            h = float(input("enter the hight: "))
            if b == 0 or h == 0:
                print("please enter a valid value (non of b or h can be 0)")
                triangle_area()
            else:
                print("the area is: ", float(0.5 * b * h))
                shape_area()
        triangle_area()

    elif shape_option == 7:
        def triangle_H_area():
            print("sqrt(s(s - a)(s - b)(s - c))")
            a = int(input("enter a: "))
            b = int(input("enter b: "))
            c = int(input("enter c: "))

            if a + b > c and a + c > b and b + c > a:
                semi = (a + b + c) / 2
                area = math.sqrt(semi * (semi - a) * (semi - b) * (semi - c))
                print("area =", area)
                shape_area()
            else:
                print("Not a valid triangle.")
                triangle_H_area()
        triangle_H_area()

    elif shape_option == 8:
        def triangle_S_area():
            print("1/2 * a * b * sin(c)")
            a = float(input("enter a: "))
            b = float(input("enter b: "))
            c = float(input("enter c: "))
            if a == 0 or b == 0 or c == 0:
                print("Please enter a valid value")
                triangle_S_area()
            else:
                print("the area is: ", float(0.5 * a * b * math.sin(c)))
                shape_area()
        triangle_S_area()

    elif shape_option == 9:
        def circle_area():
            print("pi * r^2")
            r = float(input("enter r: "))
            if r <= 0:
                print("invalid value of r")
                circle_area()
            else:
                print("the area of the circle is: ", float(math.pi * r**2))
                shape_area()
        circle_area()

    elif shape_option == 10:
        def sector_area():
            print("1. 1/2 * r^2 * theta (rad)")
            print("2. theta/360 * pi * r^2")
            sector_option = int(input("please choose your option(1/2): "))
            if sector_option == 1:
                r = float(input("enter the value of r: "))
                theta1 = float(input('enter the value of theta:'))
                if r <= 0 or theta1 <= 0:
                    print('please enter a valid value')
                    sector_area()
                else:
                    print('the area is: ', float(0.5 * r**2 * theta1))
                    shape_area()
            elif sector_option == 2:
                r2 = float(input('enter the value of r: '))
                theta2 = float(input('enter the value of theta: '))
                if r2 <= 0 or theta2 <= 0:
                    print('Invalid values please try again')
                    sector_area()
                else:
                    print('the area is: ', float((theta2/360) * math.pi * r**2))
                    shape_area()
            else:
                print('Ivalid option')
                sector_area()
        sector_area()

    elif shape_option == 11:
        def segment_area():
            print('1/2 * r^2 * (theta - sin (theta)')
            r = float(input('enter the value of r: '))
            theta = float(input('enter the value of theta: '))
            if r <= 0 or theta <= 0:
                print('please enter a valid value')
                segment_area()
            else:
                print('the area is: ', float(0.5 * r**2(theta - math.sin(theta))))
                shape_area()
        solve_algebra()

    elif shape_option == 12:
        def regular_n_gon():
            print('1. (ns^2/4*tan(pi/n))')
            print('2. 1/2 * P * a')
            regular_option = int(input('enter your option: '))
            if regular_option == 1:
                n = float(input('enter the value of  n: '))
                s = float(input('enter the value of s: '))
                if n <= 0 or s <= 0:
                    print('Please enter a valid value')
                    regular_n_gon()
                else:
                    print('the area is', float((n * s**2) / 4 * math.tan(math.pi * n)))
                    shape_area()
            elif regular_option == 2:
                p = float(input('enter the value of P: '))
                a = float(input('enter the value of a: '))
                if p <= 0 or a <= 0:
                    print('Please enter a valid value')
                    regular_n_gon()
                else:
                    print('the area is: ', float(0.5 * p * a))
                    shape_area()
            else:
                print('Please enter a valid option')
                regular_n_gon()
        regular_n_gon()

    elif shape_option == 13:
        show_menu()

    else:
        print('Invalid option please re-enter it')
        shape_area()

# add_clip() function to add a new clip to the data.json file

def add_clip():
    # Collect the values that will be stored in the new clip dictionary.
    clip_id = input("enter clip id: ")
    clip_title = input("enter clip title: ")
    clip_path = input("enter the clip's full file path: ")
    if not Path(clip_path).is_file():
        print("File not found. Clip was not added.")
        return
    clip_info = {
        "id": clip_id,
        "title": clip_title,
        "path": clip_path,
    }
    data = load_data()
    # Get the clips list, creating it if needed, and append the new clip record.
    data.setdefault("clips", []).append(clip_info)
    # Write the updated data back to the JSON file.
    save_data(data)

# update_clip() function to update the clip information in the data.json file

def update_clip():
    # Ask for the ID used to find the clip that should be changed.
    clip_id = input("enter the clip id to update: ")
    # Read the current JSON data so it can be changed in memory.
    data = load_data()
    # Get the clips list, using an empty list if one is not present.
    clips = data.get("clips", [])

    # Search the collection for a clip whose ID matches the entered ID.
    for clip in clips:
        if clip.get("id") == clip_id:
            # Prompt for replacement values; blank input means keep the old value.
            new_title = input("enter the new clip title (leave blank to keep current): ")
            new_path = input("enter the new clip file path (leave blank to keep current): ")

            # Update only the fields that the user filled in.
            if new_title:
                clip["title"] = new_title
            if new_path:
                clip["path"] = new_path

            # Save the modified collection back to the JSON file.
            save_data(data)
            print("clip updated")
            return

    print("clip not found")

# mp3_manager() so the user can choose what they want to do in the mp3 manager section

def mp3_manager():
    global manager_choice
    print('1. view all clips')
    print('2. delete a clip')
    print('3. add a clip')
    print('4. update a clip')
    print('5. Back to the main menu')
    manager_choice = int(input('Enter your option: '))

"""OMER'S FUNCTIONS"""



"""MOMZIR'S FUNTIONS"""


#THIS THE END OF THE FUNCTION SECTION OF THE PROGRAM NOW WE WILL START THE MAIN SECTION OF THE PROGRAM"""
"""MAIN SECTION OF THE PROGRAM"""



