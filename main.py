import keyboard
import time
import os, sys
from pingpong import Ping_pong as Pong
from pingpong import Ball
from out import Drawing
from threading import Thread


size = os.get_terminal_size()
ping1 = Pong(direction=None, position=1, cords=[0,0], up='w', down='s')
ping2 = Pong(direction=None, position=2, cords=[size.lines - 6, size.columns - 2], up='up', down='down')
ball = Ball(position=[size.lines // 2, size.columns // 2], direction=['right', 'down'])
draw = Drawing()


def check_keys():
    while True:
        #print(keyboard.read_key())
        if keyboard.is_pressed('down'):
            ping2.direction = ping2.down
        elif keyboard.is_pressed('up'):
            ping2.direction = ping2.up
        elif keyboard.is_pressed('ц'):
            ping1.direction = ping1.up    
        elif keyboard.is_pressed('ы'):
            ping1.direction = ping1.down
        else:
            ping1.direction = None
            ping2.direction = None



key_thread = Thread(target=check_keys)
key_thread.daemon = True
key_thread.start()


while True:
    ball.check_pong_collision(ping1.body)
    ball.check_pong_collision(ping2.body)
    if ball.check_border_collision((size.lines-1, size.columns-1)) == False:
        break
    ball.move()
    ping1.move()
    ping2.move()
    draw.draw(ping1.body, ping2.body, ball.position, (size.lines, size.columns))
    #sys.stdout.write('\033[H')
    time.sleep(0.1)

sys.stdout.write("Game Over\n")

