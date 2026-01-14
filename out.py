import sys



class Drawing:
    

    def draw(self, pong1_cords, pong2_cords, ball, size) -> None:
        #sys.stdout.write(text)
        sys.stdout.write("\n")
        for i in range(size[0]):
            for j in range(size[1]):
                if (i, j) in [(x, y) for x, y in pong1_cords]:
                    sys.stdout.write("#")
                elif (i, j) in [(x, y) for x, y in pong2_cords]:
                    sys.stdout.write("#")
                elif i == ball[0] and j == ball[1]:
                    sys.stdout.write("O")
                else:
                    sys.stdout.write(" ")

        
        '''for i in range(size[0]):ß
            for j in range(size[1]):
                if i == snake_cords[0][0] and j == snake_cords[0][1]:
                    sys.stdout.write("#")
                elif (i, j) in [(x, y) for x, y in snake_cords[1:]]:
                    sys.stdout.write("#")
                elif i == apple_cords[0] and j == apple_cords[1]:
                    sys.stdout.write("@")
                else:
                    sys.stdout.write(" ")
        '''
        sys.stdout.flush()
            


