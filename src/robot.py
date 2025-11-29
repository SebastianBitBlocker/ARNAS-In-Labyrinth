from math import sin, cos, pi
class Robot:
    def __init__(self,x,y,theta):
        self.x = x
        self.y = y
        self.prev_x = x
        self.prev_y = y
        self.theta = theta
        pass    

    def move(self,v,w,dt):
        self.prev_x = self.x
        self.prev_y = self.y
        self.x += v * dt *  cos(self.theta)
        self.y += v * dt *  sin(self.theta)
        self.theta += w * dt % (2*pi)
