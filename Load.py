#Load.py

from Graphics import *
from Field import *
from Classes import *
from random import *

blue = Car(300, 400, "blue", 180,0)
orange = Car(1000, 400, "orange", 0,0)
ball = Ball(650,400,'deeppink',0,0)

blueScore = 0
orangeScore = 0
time = 120 #CHANGE BACK BEFORE TURN IN
tick = -3

def reset(blue,orange,ball):
   blue.x = 300
   blue.y =400
   blue.heading = 180
   blue.velocity = 0
   orange.x = 1000
   orange.y = 400
   orange.heading = 0
   orange.velocity = 0
   ball.x = 650
   ball.y = 400
   ball.xVelocity = 0
   ball.yVelocity = randint(-2000,2000) / 1000


def launch():
   launchScreen()
   global Field 
   Field = numinput("Map Selection","1=Soccer Field \n2=Hockey Rink\n3=Sand Field (Slo Mo)")

def loadFieldIn():
    field(Field)

def loadFieldOut():
   #Outline of field
   setColor("gray")
   fillPolygon([50,700,0,700,0,0,1300,0,1300,700,1250,700,1250,100,50,100])
   setColor("Black")
   width(2)
   drawRectangle(50,700,1250,100)
   #Goals
   setColor("blue")
   width(25)
   fillRectangle(12,325,38,475)
   width(0)
   fillRectangle(12,313,50,487)
   setColor("orange")
   width(25)
   fillRectangle(1288,325,1262,475)
   width(0)
   fillRectangle(1288,313,1250,487)

def loadField():
    loadFieldIn()
    loadFieldOut()

def loadHeading():
   setColor("white")
   drawString("Rocket-Powered Battle Cars by Anthony & Jameson",150,50,"Courier New",28,"bold")
   setColor("black")
   drawLine(0,50,1300,50)
   #Score
   width(25)
   setColor("blue")
   fillRectangle(525,62,650,88)
   setColor("orange")
   fillRectangle(650,62,775,88)
   width(0)
   setColor("black")
   fillRectangle(575,50,725,100)

def loadScoreboard():
   global time, tick, blueScore, orangeScore
   setColor('white')
   seconds = (time%60)
   formatedSeconds = "{:02d}".format(seconds)
   drawString(f"{time//60}:{formatedSeconds}",620,95,"Arial",25,"bold")
   drawString(str(blueScore),535,95,"Arial",25,"bold")
   drawString(str(orangeScore),745,95,"Arial",25,"bold")
   if tick %24 == 0:
      time -= 1
   tick += 1
   if time < 0:
      loadField()
      loadHeading()
      blue.ballCollisionDetection(ball)
      orange.ballCollisionDetection(ball)
      ball.updateBallPosition()
      drawCars()
      ball.drawBall()
      update()
      delay(100)
      endScreen(blueScore,orangeScore)

def drawCars():
   blue.updateCarPosition()
   blue.drawCar()
   orange.updateCarPosition()
   orange.drawCar()
   
def load():
   loadField()
   loadHeading()
   loadScoreboard()
   blue.ballCollisionDetection(ball)
   orange.ballCollisionDetection(ball)
   ball.updateBallPosition()
   drawCars()
   ball.drawBall()
   update()

def kickoff():
   reset(blue,orange,ball)
   load()
   setColor('black')
   drawString('3',638,350,'Arial',50,'bold')
   update()
   #Sound
   delay(1000)
   clear()
   load()
   setColor('black')
   drawString('2',638,350,'Arial',50,'bold')
   update()
   #Sound
   delay(1000)
   clear()
   load()
   setColor('black')
   drawString('1',638,350,'Arial',50,'bold')
   update()
   #Sound
   delay(1000)
   clear()
   load()
   setColor('black')
   drawString('Go!',600,350,'Arial',50,'bold')
   update()
   #Sound
   delay(1000)
   clear()

def checkGoal(ball):
   global blueScore,orangeScore
   if ball.x <= 50 and 312.5 < ball.y < 477.5:
      #Sound
      orangeScore += 1    
      load()
      setColor('orange')
      drawString('Goal!',550,350,'Arial',50,'bold')
      update()
      delay(2000)
      clear()
      kickoff()

   if ball.x >=1250 and 312.5 < ball.y < 477.5:
      #Sound
      blueScore += 1
      load()
      setColor('blue')
      drawString('Goal!',550,350,'Arial',50,'bold')
      update()
      delay(2000)
      clear()
      kickoff()