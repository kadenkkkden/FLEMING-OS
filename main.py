import time
import turtle as t
import random
import pygame
import os
import sys

# Check if the code is running on an Android device or a desktop computer
IS_ANDROID = hasattr(sys, 'getandroidapkversion') or 'ANDROID_ARGUMENT' in os.environ

# Initialize the pygame sound mixer
pygame.mixer.init()

# DIRECT LOADING (Fixed to work perfectly in Thonny without FileErrors)
try:
    boot_sound = pygame.mixer.Sound("Startup-1.mp3")
    error_1 = pygame.mixer.Sound("error-1.mp3")
    response_1 = pygame.mixer.Sound("Response-1.mp3")
    music_1 = pygame.mixer.Sound("music-1.mp3")
    error_3 = pygame.mixer.Sound("error-3.mp3")
    win_1 = pygame.mixer.Sound("win sound-1.mp3")
except pygame.error as e:
    print(f"Warning: Could not load sound files. Check that they are in the same folder. Error: {e}")

print("you have 3 tries")
for i in range(3):
    password = input("Enter password: \n")
    if password == "615831":
        print("ACCESS GRANTED")
        break
else:
    print("ACCESS DENIED READ ALL OF THE FILE\n")
    try: error_1.play()
    except: pass
    time.sleep(2)         
    exit()

name = input("your name user: ")
try: boot_sound.play()
except: pass

print("""welcome to the FLEMING os """ + name + """!
commands:

NEW FEATURES COMING SOON

EXIT FLEMING OS

ABOUT OS

CALCULATOR
           """)

while True:
    OS = input("FLEMING@>>>")
        
    # The ABOUT command
    if OS == "ABOUT OS":
        try: response_1.play()
        except: pass
        print("""the fleming os is a os that's text based and Operational.
and is made by kaden fleming. using if,elif,else,print,and more using python!""")
                  
    # The FEATURE command
    elif OS == "NEW FEATURES COMING SOON":
        try: response_1.play()
        except: pass
        print("""new features for V1.1 are
New features:

a new turtle mode!

more secrets!

paches!

more turtle secrets :)

file system. (unofficial)

V1.1 might be next month!
""")
            
    # The CALCULATOR command
    elif OS == "CALCULATOR":
        try: response_1.play()
        except: pass
        num1 = float(input("ENTER the first number : "))
        op = input("Enter the operater: ")
        num2 = float(input("ENTER the second number: "))
        if op == "+":
            try: response_1.play()
            except: pass
            print("Answer is: ", num1 + num2)
        elif op == "-":
            try: response_1.play()
            except: pass
            print("Answer is: ", num1 - num2)
        elif op == "*":
            try: response_1.play()
            except: pass
            print("Answer is: ", num1 * num2)
        elif op == "/":
            try: response_1.play()
            except: pass
            print("Answer is: ", num1 / num2)
        else:
            try: error_1.play()
            except: pass
            print("Invalid number or operator.")

    # The GUESSING GAME          
    elif OS == "GUESSING GAME":
        try: response_1.play()
        except: pass
        time.sleep(2)
        try: music_1.play(-1)
        except: pass
        print("welcome to the guessing game powered by FLEMING OS")
        number = random.randint(1, 100)
        
        while True:
            guess = input("number:")
            
            if guess == "EXIT GUESSING GAME":
                pygame.mixer.stop()
                break
            elif guess.isdigit():
                guess = int(guess)
                
                if 1 <= guess <= 100:
                    if guess == number:
                        print("YES! you got IT!")
                        pygame.mixer.stop()
                        try: win_1.play()
                        except: pass
                        break
                    else:
                        print(random.choice(["nope", "nope keep going", "keep trying"]))
                else:
                    print("only type numbers from 1 to 100")
            else:
                print("Please type numbers only")

    # The EXIT command
    elif OS == "EXIT FLEMING OS":
        print("exiting")
        time.sleep(3)
        exit()     
       
    # The chess secret
    elif OS == "RATE CHESS":
        try: response_1.play()
        except: pass
        print("I don't know maybe 9/10  :]")
          
    # The kaden secret     
    elif OS == "KADEN FLEMING":
        try: response_1.play()
        except: pass
        print("yep the creater of FLEMING OS")
   
    # The turtle1 secret
    elif OS == 'TURTLE1':
        if IS_ANDROID:
            try: response_1.play()
            except: pass
            print("\n[TURTLE MODE ACTIVE]")
            print("Drawing 360-step geometric color spiral... (Skipped on Android to prevent system crash)")
        else:
            t.clearscreen()
            t.setup(600, 600)
            t.bgcolor("black")
            t.speed(0)
            
            colors = ["red", "purple", "blue", "cyan", "green", "yellow"]
            for x in range(360):
                t.color(colors[x % 6])
                t.pensize(x // 100 + 1)
                t.forward(x)
                t.left(59)
                
            time.sleep(5)
            t.clearscreen()

    # The turtle virus
    elif OS == 'THE TURTLE VIRUS':
        print("WARNING: BIOLOGICAL VIRUS DETECTED...")
        time.sleep(1)
        try: error_3.play()   
        except: pass
        
        if IS_ANDROID:
            # Safely visualizes your art script instructions as clean text layout on mobile devices
            print("\n==================================================")
            print("   VIRUS CANVAS SIMULATION (PROTECTED MODE)   ")
            print("==================================================")
            print("1. Background Set: High-Contrast Black")
            print("2. Drawing Virus Cell Core... [Color: Dark Green / Lime Green]")
            print("3. Distributing 12 Biological Virus Spikes in a 30° Circle...")
            print("4. Growing Infectious Protein Crown Dots... [Color: Brilliant Red]")
            print("5. Generating Nucleic Acid Core Core Structure... [Color: Dark Red]")
            print("==================================================")
            time.sleep(7)
            print("System disinfected. Resuming FLEMING OS.")
        else:
            t.clearscreen()
            t.setup(600, 600)
            t.bgcolor("black")  
            t.speed(0)          
            
            # 1. Draw the virus cell core
            t.penup()
            t.goto(0, -80)
            t.pendown()
            t.color("darkgreen", "limegreen")
            t.begin_fill()
            t.circle(80)
            t.end_fill()
            
            # 2. Draw 12 biological virus spikes sticking out
            t.color("green")
            t.pensize(6)
            for i in range(12):
                t.penup()
                t.goto(0, 0)
                t.setheading(i * 30) 
                t.forward(80)
                t.pendown()
                t.forward(40)       
                t.dot(20, "red")    
                
            # 3. Draw inner cell details/nucleic acid core
            t.penup()
            t.goto(-20, 10)
            t.pendown()
            t.color("darkred")
            t.pensize(4)
           
            time.sleep(7)       
            t.clearscreen()     
            print("System disinfected. Resuming FLEMING OS.")

    # The secret sara
    elif OS == "SARA":
        try: response_1.play()
        except: pass
        time.sleep(5)
        try: response_1.play()
        except: pass
        print("bro")
        time.sleep(5)
        try: response_1.play()
        except: pass
        print("how do you guys know everything")
        time.sleep(5)
        try: response_1.play()
        except: pass
        print("you know what I quit")
        time.sleep(2)
        exit()
         
    # The ERROR message   
    else:
        print("""ERROR:
unknown command
(is it in uppercase)""")
