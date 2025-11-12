#Classes.py

from math import *
from Graphics import *

def rotate(x,y,angle,dx,dy):
   dx /=20
   dy /=20
   angle = radians(angle)
   newX = round(cos(angle)*dx-sin(angle)*dy)+x
   newY = round(sin(angle)*dx+cos(angle)*dy)+y
   return [newX,newY]

class Object:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
class Car(Object):
    collisionRadius = 30
    def __init__(self,x,y,color,heading,velocity):
         super().__init__(x,y,color)
         self.heading = heading
         self.velocity = 0
    def drawCar(self):
        rotatedWheels2 = []
        wheels2 = [326,450,626,450,326,-450,626,-450]
        for k in range(0,len(wheels2)-1,2):
         x = rotate(self.x,self.y,self.heading,wheels2[k],wheels2[k+1])
         rotatedWheels2 = x + rotatedWheels2
        setColor("black")
        fillPolygon(rotatedWheels2)
        rotatedWheels = []
        wheels = [-630,-450,-330,-450,-630,450,-300,450]
        for k in range(0,len(wheels)-1,2):
         x = rotate(self.x,self.y,self.heading,wheels[k],wheels[k+1])
         rotatedWheels = x + rotatedWheels
        setColor("black")
        fillPolygon(rotatedWheels)
        rotatedBreakout = []
        breakout = [-880,355,-660,400,-580,250,-300,250,-300,250,-300,400,770,400,770,-400,-300,-400,-300,-250,-580,-250,-660,-400,-880,-355]
        for k in range(0,len(breakout)-1,2):
         x = rotate(self.x,self.y,self.heading,breakout[k],breakout[k+1])
         rotatedBreakout = x + rotatedBreakout
        setColor(self.color)
        fillPolygon(rotatedBreakout)
    def wallCollisionDetection(self):
        if (self.x < 50 or self.x > 1250) or (self.y < 100 or self.y > 700):
            self.velocity *= -0.8
        if self.x < 50:
            self.x = 50
        if self.x > 1250:
            self.x = 1250
        if self.y < 100:
            self.y = 100
        if self.y > 700:
            self.y = 700
    def ballCollisionDetection(self,ball):
        ballDistance = sqrt((ball.x-self.x)**2+(ball.y-self.y)**2)
        if ballDistance <= self.collisionRadius + ball.radius:
            if sqrt(ball.xVelocity**2 + ball.yVelocity**2) > self.velocity:
                strength = sqrt(ball.xVelocity**2 + ball.yVelocity**2)
            else:
                strength = (abs(self.velocity)+1)
            ball.xVelocity += ((ball.x-self.x)/ballDistance)*strength
            ball.yVelocity += ((ball.y-self.y)/ballDistance)*strength
    def updateCarPosition(self):
        self.wallCollisionDetection()
        self.velocity *= 0.95
        if self.velocity > 10:
            self.velocity = 10
        if self.velocity < -7:
            self.velocity = -7
        angle = radians(self.heading)
        self.x += -1 *self.velocity*cos(angle)
        self.y += -1 *self.velocity*sin(angle)
class Ball(Object):
    radius = 25
    def __init__(self,x,y,color,xVelocity,yVelocity):
       super().__init__(x,y,color)
       self.xVelocity = xVelocity
       self.yVelocity = yVelocity
    def drawBall(self):
        setColor(self.color)
        fillCircle(self.x, self.y, self.radius)
    def wallCollisionDetection(self):
        if self.x < 50:
            self.x = 50
            self.xVelocity *= -0.8
            self.yVelocity *= 0.8
        if self.x > 1250:
            self.x = 1250
            self.xVelocity *= -0.8
            self.yVelocity *= 0.8
        if self.y < 100:
            self.y = 100
            self.yVelocity *= -0.8
            self.xVelocity *= 0.8
        if self.y > 700:
            self.y = 700
            self.yVelocity *= -0.8
            self.xVelocity *= 0.8
    def updateBallPosition(self):
        self.wallCollisionDetection()
        if self.xVelocity > 20:
            self.xVelocity = 20
        if self.xVelocity < -20:
            self.xVelocity = -20
        if self.yVelocity > 20:
            self.yVelocity = 20
        if self.yVelocity < -20:
            self.yVelocity = -20
        self.x += self.xVelocity
        self.y += self.yVelocity
        self.xVelocity*=0.99
        self.yVelocity*=0.99