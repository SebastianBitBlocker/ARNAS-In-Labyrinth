class Physics:
    def __init__(self, dt = 1):
        self.dt = dt
        pass

    def checkCollision(self, robot, map):
        grid = map.mapGrid
        rows, cols = map.metadata["height"], map.metadata["width"]

        # Convert robot's future continuous position to grid coordinates
        grid_x = int(robot.x)
        grid_y = int(robot.y)

        # Check for out-of-bounds
        if grid_x < 0 or grid_x >= cols or grid_y < 0 or grid_y >= rows:
            return True  # Collision with boundary

        # Check for wall collision
        if grid[grid_y][grid_x] == 1:  # 1 represents a wall
            return True

        return False
    
    def applyConstraints(self, robot,map):
        if self.checkCollision(robot, map):
            robot.x, robot.y = robot.prev_x, robot.prev_y