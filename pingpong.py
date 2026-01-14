import random 



class Ball:


    def __init__(self, position=[10,10], direction=['right', 'down']):
        self.position = position
        self.direction = direction

    
    def move(self):
        if self.direction[0] == 'right':
            self.position[0] += 1
        elif self.direction[0] == 'left':
            self.position[0] -= 1
        
        if self.direction[1] == 'down':
            self.position[1] += 1
        elif self.direction[1] == 'up':
            self.position[1] -= 1


    def check_border_collision(self, size):
        if self.position[0] <= 0 or self.position[0] >= size[0]:
            self.direction[0] = 'left' if self.direction[0] == 'right' else 'right'
            return True
        if self.position[1] <= 0 or self.position[1] >= size[1]:
            self.direction[1] = 'up' if self.direction[1] == 'down' else 'down'
            return False

    def check_pong_collision(self, pong_cords):
       for cord in pong_cords:
           if self.position[0] == cord[0] and self.position[1] == cord[1]:
                self.direction[0] = 'left' if self.direction[0] == 'right' else 'right'
                self.direction[1] = random.choice(['up', 'down'])

class Ping_pong:


    def __init__(self, direction=None, position=1, cords=[], up='up', down='down'):
        self.direction = direction
        self.up = up
        self.down = down
        
        if position == 1:
            self.body = [[5,1], [4,1], [3,1], [2,1], [1,1]]
        else:
            self.body =  [[5, cords[1]], [4, cords[1]], [3, cords[1]], [2, cords[1]], [1, cords[1]]]
        

    def move(self):
        if self.direction == self.up:
            for i in range(len(self.body)):
                self.body[i][0] -= 2
            
        elif self.direction == self.down:
            for i in range(len(self.body)):
                self.body[i][0] += 2




    def check_collision(self):
        pass







if __name__ == "__main__":
    pass