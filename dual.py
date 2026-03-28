import pyautogui as pg
from pyautogui import ImageNotFoundException
from time import sleep
import os
pg.FAILSAFE = True

os.system("color 0a && title Dank Memer")
print("Libraries loaded.")

def left():
    try:
        sleep(1.5)
        pg.moveTo(pg.locateCenterOnScreen("left2.png", grayscale=True))
        pg.click()
    except ImageNotFoundException:
        try:
            pg.moveTo(pg.locateCenterOnScreen("left.png"))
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
    pg.moveTo(960,501)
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

count = 1
switch = 0
initial = int(input("Enter initial NET WORTH : "))
countdown()
try:
    while True:
        if switch%2==0:
            pg.moveTo(300, 20)
            pg.click()
            sleep(.25)
            run()
            switch +=1
        elif switch%2!=0:
            pg.moveTo(1200, 20)
            pg.click()
            sleep(.25)
            run()       
            switch +=1
        os.system('cls')
        print(f"Run number : {count}\nInitial Net : {initial}")
        count += 1
except KeyboardInterrupt:
    final=int(input("Enter final net worth : "))
    print(f"Initial amount : {initial}\n\nInput final net worth : {final}\nProfit : {final-initial}")