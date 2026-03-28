import pyautogui as pg
from pyautogui import ImageNotFoundException
from time import sleep
import os
import random
pg.FAILSAFE = True

os.system("color 0a && title Dank Memer")
print("Libraries loaded.")

def left():
    try:
        sleep(3)
        pg.moveTo(pg.locateCenterOnScreen("hunt.png", grayscale=True))
        pg.click()
    except ImageNotFoundException:
        pass

def hunt():
    pg.write("/hunt")
    sleep(.5)
    pg.press('enter')
    pg.press('enter')
    sleep(0.5)

def beg():
    pg.write("/beg")
    sleep(.5)
    pg.press('enter')
    pg.press('enter')
    sleep(0.5)

def dig():
    pg.write("/dig")
    sleep(.5)
    pg.press('enter')
    pg.press('enter')
    sleep(0.5)

def search():
    pg.write("/search")
    sleep(.5)
    pg.press('enter')
    pg.press('enter')
    sleep(3)
    try:
        pg.moveTo(pg.locateCenterOnScreen('search.png'))
    except:
        try:
            pg.moveTo(pg.locateCenterOnScreen('search.png'))
        except:
            pass
    pg.click()
    sleep(2)


def hl():
    pg.write("/highlow")
    sleep(.5)
    pg.press('enter')
    pg.press('enter')
    pg.moveTo(900,500)
    sleep(3)
    try:
        pg.moveTo(pg.locateCenterOnScreen('1.png', grayscale=True))
    except:
        try:
            pg.moveTo(pg.locateCenterOnScreen('1.png', grayscale=True))
        except:
            pass
    pg.click()
    sleep(.5)

def countdown():
    for i in range(0, 5):
        print(f"Starting in {5-i}")
        sleep(1)
        os.system('cls')

def run():
    hunt()
    left()
    dig()
    left()
    beg()
    search()
    hl()
    sleep(8)

count = 1
initial = int(input("Enter initial NET WORTH : "))
countdown()
try:
    while True:
        run()
        os.system('cls')
        print(f"Run number : {count}\nInitial Net : {initial}")
        count += 1
except KeyboardInterrupt:
    final=int(input("Enter final net worth : "))
    print(f"Initial amount : {initial}\n\nInput final net worth : {final}\nProfit : {final-initial}")


# os.system("cls && color 0a")
# os.system("mode 500,200")
# os.system("title Dank Memer AUTOBOT V1 2026 ~mOOn")
# print("-----------------------------------------")
# print("Welcome to the screen of doom, this is a dank memer autobot that requires you to KEEP discord open in any channel(particularly without cooldown)")
# print("The following commands can be run as of now:\n1. Hunt\n2. Beg\n3. Dig\n4. Search\n5. Highlow\n\n")
# print("This bot produces 4m-6m per hour if UNATTENDED and 7m-12m if attentive due to events and other obtainables(Dragon, mole man, search items etc)")
# print("For other custom commands such as Auto buy tools, use buffs/debuffs, gambling; Contact owner for custom scripts.")
# print("This screen will clear itself in 30s and initiate the autobot.\n You can pull your cursor to the top left corner or top right corner during the execution of the bot to quit anytime.\n This ensures a failsafe maneuver to keep the bot in control.\nHappy grinding")