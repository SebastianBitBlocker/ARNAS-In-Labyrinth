import pygame
import math
import time


class Game:
    def __init__(self,map,robot,physics):
        self.map = map
        self.robot = robot
        self.physics = physics
        self.config = {
            "lastInputTime": 0,
            "inputDelay": 0.15,  # seconds
            "tileSize": 25
        }
        pass    
    
    def runMapViewer(self):
        self.initializeGame()
        
        while self.running:
            # --- Handle events ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            v, theta = self.getKeyboardCommands()

            # --- Move robot ---
            self.moveRobot(v, theta)

            # --- Draw map ---
            self.drawMap()
            
            # --- Draw robot ---
            self.drawRobot()
            
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def getKeyboardCommands(self):
        currentTime = time.time()
        v = 0.0
        theta = self.robot.theta

        if currentTime - self.config["lastInputTime"] < self.config["inputDelay"]:
            return v, theta

        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            v = 1.0
            theta = -0.5*math.pi
        if keys[pygame.K_DOWN]:
            v = 1.0
            theta = 0.5*math.pi
        if keys[pygame.K_LEFT]:
            v = 1.0
            theta = 1.0*math.pi
        if keys[pygame.K_RIGHT]:
            v = 1.0
            theta = 0.0*math.pi

        self.config["lastInputTime"] = currentTime
        return v, theta
    
    def moveRobot(self,v,theta):
        self.robot.theta = theta
        self.robot.move(v, 0, self.physics.dt)
        self.physics.applyConstraints(self.robot,self.map)

    def drawMap(self):
        self.screen.fill((255, 255, 255))  # background

        for y in range(self.map.metadata['height']):
            for x in range(self.map.metadata['width']):
                if self.map.mapGrid[y][x] == 1:          # wall
                    color = (0, 0, 0)
                else:                        # free space
                    color = (220, 220, 220)

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x * self.config['tileSize'], y * self.config['tileSize'], self.config['tileSize'], self.config['tileSize'])
                )

    def drawRobot(self):
        robot_x = int(self.robot.x * self.config['tileSize'])
        robot_y = int(self.robot.y * self.config['tileSize'])
        robot_theta = self.robot.theta
        pygame.draw.circle(
            self.screen,
            (255, 0, 0),
            (robot_x + self.config['tileSize'] // 2, robot_y + self.config['tileSize'] // 2),
            self.config['tileSize'] // 3
        )
        pygame.draw.line(
            self.screen,
            (0, 0, 255),
            (robot_x + self.config['tileSize'] // 2, robot_y + self.config['tileSize'] // 2),
            (
                robot_x + self.config['tileSize'] // 2 + int((self.config['tileSize'] // 3) * math.cos(robot_theta)),
                robot_y + self.config['tileSize'] // 2 + int((self.config['tileSize'] // 3) * math.sin(robot_theta))
            ),
        )

    def initializeGame(self):
        metadata, grid = self.map.metadata, self.map.mapGrid
        rows, cols = metadata["height"], metadata["width"]

        self.width = cols*self.config['tileSize']
        self.height = rows*self.config['tileSize']

        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Labyrinth Map Viewer")

        self.running = True
        self.clock = pygame.time.Clock()
