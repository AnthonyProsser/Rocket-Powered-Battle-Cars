#Main File - Made for a final project in Computer Science Honors

from load import *

#Buttons
keys = {
    "w": False,
    "a": False,
    "s": False,
    "d": False,
    "Up": False,
    "Left": False,
    "Down": False,
    "Right": False
}

def pressW(): keys["w"] = True
def releaseW(): keys["w"] = False

def pressA(): keys["a"] = True
def releaseA(): keys["a"] = False

def pressS(): keys["s"] = True
def releaseS(): keys["s"] = False

def pressD(): keys["d"] = True
def releaseD(): keys["d"] = False

def pressUp(): keys["Up"] = True
def releaseUp(): keys["Up"] = False

def pressLeft(): keys["Left"] = True
def releaseLeft(): keys["Left"] = False

def pressDown(): keys ["Down"] = True
def releaseDown(): keys ["Down"] = False

def pressRight(): keys["Right"] = True
def releaseRight(): keys["Right"] = False

def handleMovementBlue(car):
    turningVelocity = (car.velocity/0.8)/(1+(abs(car.velocity)/10)) 
    if keys["w"]:
        car.velocity +=2
    if keys["a"]:
        car.heading = (car.heading - turningVelocity) %360
    if keys['s']:
        car.velocity -= 2
    if keys["d"]:
        car.heading = (car.heading + turningVelocity) % 360
def handleMovementOrange(car):
    turningVelocity = (car.velocity/0.8)/(1+(abs(car.velocity)/10)) 
    if keys["Up"]:
        car.velocity +=2
    if keys["Left"]:
        car.heading = (car.heading - turningVelocity) % 360
    if keys['Down']:
      car.velocity -=2  
    if keys["Right"]:
        car.heading = (car.heading + turningVelocity) % 360

#Game Loop
def updateLoop():
    clear()
    handleMovementBlue(blue)
    handleMovementOrange(orange)
    checkGoal(ball)
    load()
    update()
    delay(16)

#Main
beginGrfx(1300,700)
launch()
load()
kickoff()
listen()

onkeypress(pressW,'w')
onkeyrelease(releaseW,'w')

onkeypress(pressA,'a')
onkeyrelease(releaseA,'a')

onkeypress(pressS, 's')
onkeyrelease(releaseS, 's')

onkeypress(pressD,'d')
onkeyrelease(releaseD,'d')

onkeypress(pressUp,'Up')
onkeyrelease(releaseUp,'Up')

onkeypress(pressLeft,'Left')
onkeyrelease(releaseLeft,'Left')

onkeypress(pressDown, 'Down')
onkeyrelease(releaseDown, 'Down')

onkeypress(pressRight,'Right')
onkeyrelease(releaseRight,'Right')

#End Game
endGame = False
def gameEnd():
    global endGame
    endGame = True
onkey(gameEnd,'Escape')
while not endGame:
   updateLoop()
else:
   endScreen(1234,1234)