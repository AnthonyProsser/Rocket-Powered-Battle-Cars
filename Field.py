#Field.py

from Graphics import *
import sys

def field(field):
    if field == 1:
      drawSoccerField()
    elif field == 2:
      setBackground("lightBlue")
    elif field ==3:
      drawSandField()
    else:
      raise ValueError("Must select one of the maps given")
        
def drawSoccerField():
    setBackground("darkGreen")
    
    setColor("white")
    width(2)

    drawRectangle(50, 100, 1250, 700)
    drawLine(650, 100, 650, 700)
    drawCircle(650, 400, 60)
    drawRectangle(50, 260.9, 248, 539.1)
    drawRectangle(1052, 260.9, 1250, 539.1)
    drawRectangle(50, 329.0, 116, 471.0)
    drawRectangle(1184, 329.0, 1250, 471.0)
    drawPoint(149, 400)
    drawPoint(1151, 400)
    width(4)
    drawLine(50, 329.0, 50, 471.0)
    drawLine(1250, 329.0, 1250, 471.0)
    width(0)

def drawSandField():

   setColor(246,196,157)
   fillRectangle(50,50,1250,700)
   setColor("grey")
   fillRectangle(140,350,575,450)
   width(0)
   fillRectangle(707,350,1142,450)
   width(20)
   drawCircle(640,400,70)
   setColor("blue")
   drawArc(640,400,70,180,360)
   setColor("orange")
   drawArc(640,400,70,0,180)
   setColor("grey")
   width(40)
   setColor("blue")
   drawArc(60,400,90,0,180)
   setColor("orange")
   drawArc(1235,400,90,180,360)
   width(10)
   setColor("blue")
   drawLine(190,370,220,400)#arrow 1
   drawLine(220,400,190,430)
   drawLine(260,370,290,400)#arrow 2
   drawLine(290,400,260,430)
   drawLine(330,370,360,400)#arrow 3
   drawLine(360,400,330,430)
   drawLine(400,370,430,400)#arrow 4
   drawLine(430,400,400,430)
   drawLine(470,370,500,400)#arrow 5
   drawLine(500,400,470,430)
   setColor("orange")
   drawLine(1089,370,1059,400)#arrow 1
   drawLine(1059,400,1089,430)
   drawLine(1029,370,999,400)#arrow 2
   drawLine(999,400,1029,430)
   drawLine(959,370,929,400)#arrow 3
   drawLine(929,400,959,430)
   drawLine(889,370,859,400)#arrow 4
   drawLine(859,400,889,430)
   drawLine(819,370,789,400)#arrow 5
   drawLine(789,400,819,430)

def launchScreen():
   setBackground(192,192,192)
   setColor('black')
   drawString("Rocket Powered Battle Cars",250,150,"Futura Extra Bold",50,"bold")

def endScreen(blueScore,orangeScore):
   clear()
   if blueScore == orangeScore == 1234:
      sys.exit(0)
   setBackground("DarkSlateGray")
   if blueScore == orangeScore:
      setColor("Gray")
      drawString("Draw",250,400,"Arial",200,"bold")
      setColor("blue")
      drawString(blueScore,400,600,"Courier New",150,"bold")
      setColor("orange")
      drawString(orangeScore,700,600,"Courier New",150,"bold")
      endGrfx()
   setColor("green")
   drawString("VICTORY",50,400,"Arial",200,"bold")
   setColor("blue")
   drawString(blueScore,100,600,"Courier New",150,"bold")
   setColor("orange")
   drawString(orangeScore,1100,600,"Courier New",150,"bold")
   if blueScore > orangeScore:
      setColor('blue')
      drawString('BLUE',350,600,"Courier New",200,"bold")
   else:
      setColor('orange')
      drawString('ORANGE',300,600,"Courier New",150,"bold")
   endGrfx()