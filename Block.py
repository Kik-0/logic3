import pygame
from types_ import Camera, get_color
from math import cos, sin, radians

# lx --> lambda x
lx=lambda s, a, l:s.cam.zoom*((s.x + s.cam.x) + (s.size * l) * cos(radians(s.a + a)))
ly=lambda s, a, l:s.cam.zoom*((s.y + s.cam.y) + (s.size * l) * sin(radians(s.a + a)))
lx_=lambda s, a, l:(s.x + (s.size * l) * cos(radians(s.a + a)))
ly_=lambda s, a, l:(s.y + (s.size * l) * sin(radians(s.a + a)))

class Block():
    def __init__(self, x, y, a, size=10, cam: Camera=None):
        if isinstance(size, Camera):
            cam = size
            size = 10
        self.x = x
        self.y = y
        self.a = a
        self.size = size
        self.cam = cam if cam is not None else Camera()
        self.input = []
        self.out = []
        self.input_pos = []
        self.input_pos_end = []
        self.out_pos = []
        self.set_connection()

    def draw(self, mw, color=[255, 255, 255]):
        # Отрисовка с учетом смещения камеры и зума
        rect = pygame.Rect((self.x + self.cam.x) * self.cam.zoom,
                           (self.y + self.cam.y) * self.cam.zoom,
                           self.size * self.cam.zoom, 
                           self.size * self.cam.zoom)
        pygame.draw.rect(mw, color, rect)

    def set_connection(self):...

    def update(self):
        pass

    def get_input_pos(self):
        return self.input_pos
    def get_out_pos(self):
        return self.out_pos
    def get_input(self):
        return self.input
    def get_out(self):
        return self.out

    def update_connection_pos(self):...

    def is_clicked(self, world_x, world_y):
        return ((world_x - self.x) ** 2 + (world_y - self.y) ** 2) ** 0.5 <= self.size

class Test(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_pos_end=[None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))]]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 0  ,1), ly(self,0  ,1)],
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0,1),ly(self,0,1)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3*2)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3*2)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        for i in self.out_pos:
            pygame.draw.rect(mw, [255, 0, 0], pygame.Rect([(i[0] + self.cam.x)*self.cam.zoom-1, (i[1] + self.cam.y)*self.cam.zoom-1], [3, 3]))
        for i in self.input_pos:
            pygame.draw.rect(mw, [255, 255, 0], pygame.Rect([(i[0] + self.cam.x)*self.cam.zoom-1, (i[1] + self.cam.y)*self.cam.zoom-1], [3, 3]))
        #if self.input[0] == 1:
        #    print("testA")

class AND(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_pos_end=[None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = min(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 90 ,cos(radians(30))), ly(self,90 ,cos(radians(30)))],
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
            [lx(self, -90 ,cos(radians(30))), ly(self,-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + self.cam.x - self.size * cos(radians(30))) * self.cam.zoom,
                          (self.y + self.cam.y - self.size * cos(radians(30))) * self.cam.zoom,
                          self.size * self.cam.zoom * 2 * cos(radians(30)), 
                          self.size * self.cam.zoom * 2 * cos(radians(30)))
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0, cos(radians(30))),ly(self,0, cos(radians(30)))
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3*2)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3*2)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class OR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_pos_end=[None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = max(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(self,120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(self,240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0, 1),ly(self,0, 1)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(self, 240,1)-lx(self, 120,1))/3*2)+lx(self, 120,1), ((ly(self,240,1)-ly(self,120,1))/3*2)+ly(self,120,1)
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class XOR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_pos_end=[None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        if self.input[0] == self.input[1]:
            self.out[0] = 0
        elif self.input[0] == 0:
            self.out[0] = self.input[1]
        elif self.input[1] == 0:
            self.out[0] = self.input[0]
        else:
            self.out[0] = 1

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
        ]
        p2=[
            [self.cam.zoom*((lx_(self,120,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(self,120,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
            [self.cam.zoom*((lx_(self,240,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(self,240,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(self,120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(self,240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0, 1),ly(self,0, 1)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class XOR_plus(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_pos_end=[None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = 0 if self.input[0] == self.input[1] else self.input[0] + self.input[1]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
        ]
        p2=[
            [self.cam.zoom*((lx_(self,120,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(self,120,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
            [self.cam.zoom*((lx_(self,240,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(self,240,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(self,120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(self,240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(self,240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0, 1),ly(self,0, 1)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(self,240,1)-lx_(self,120,1))/3*2)+lx_(self,120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(self,240,1)-ly_(self,120,1))/3*2)+ly_(self,120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0, -.3),ly(self,0, -.3)
        ],[
            lx(self, 0,.3),ly(self,0,.3)
        ])
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 90, -.3),ly(self,90, -.3)
        ],[
            lx(self, 90,.3),ly(self,90,.3)
        ])

class NOT(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0]
        self.input_pos_end=[None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[lx_(self,180,1.25),ly_(self,180,1.25)]]

    def update(self):
        self.out[0] = self.input[0] * -1

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 0  ,1), ly(self,0  ,1)],
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 0,1),ly(self,0,1)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])
        pygame.draw.line(mw, get_color(self.input[0]), [
            (lx(self, 240,1)+lx(self, 120,1))/2, (ly(self,240,1)+ly(self,120,1))/2
        ],[
            lx(self, 180,1.25),ly(self,180,1.25)
        ])

class Button(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, -45  ,1), ly(self,-45  ,1)],
            [lx(self, 45,1), ly(self,45,1)],
            [lx(self, 135,1),ly(self,135,1)],
            [lx(self, 225,1),ly(self,225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            (((lx_(self,-45,1)+lx_(self,45,1))/2+self.cam.x)*self.cam.zoom), ((ly_(self,-45,1)+ly_(self,45,1))/2+self.cam.y)*self.cam.zoom
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

class Button_pulse(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, -45  ,1), ly(self,-45  ,1)],
            [lx(self, 45,1), ly(self,45,1)],
            [lx(self, 135,1),ly(self,135,1)],
            [lx(self, 225,1),ly(self,225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        p=[
            [lx(self, -45  ,1), ly(self,-45  ,1)],
            [lx(self, 135,1),ly(self,135,1)],
            [lx(self, 45,1), ly(self,45,1)],
            [lx(self, 225,1),ly(self,225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            (((lx_(self,-45,1)+lx_(self,45,1))/2+self.cam.x)*self.cam.zoom), ((ly_(self,-45,1)+ly_(self,45,1))/2+self.cam.y)*self.cam.zoom
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])

    def update(self):self.out[0]=0

class LED(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.input=[0]
        self.input_pos_end=[None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.input_pos=[[lx_(self,180,1.25),ly_(self,180,1.25)]]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 90 ,cos(radians(30))), ly(self,90 ,cos(radians(30)))],
            [lx(self, 120,1), ly(self,120,1)],
            [lx(self, 240,1), ly(self,240,1)],
            [lx(self, -90 ,cos(radians(30))), ly(self,-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + self.cam.x - self.size * cos(radians(30))) * self.cam.zoom,
                          (self.y + self.cam.y - self.size * cos(radians(30))) * self.cam.zoom,
                          self.size * self.cam.zoom * 2 * cos(radians(30)), 
                          self.size * self.cam.zoom * 2 * cos(radians(30)))
        pygame.draw.circle(mw, get_color(self.input[0]), [(self.x + self.cam.x) * self.cam.zoom, (self.y + self.cam.y) * self.cam.zoom], self.size * self.cam.zoom * cos(radians(30)))
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.input[0]), [
            (lx(self, 240,1)+lx(self, 120,1))/2, (ly(self,240,1)+ly(self,120,1))/2
        ],[
            lx(self, 180,1.25),ly(self,180,1.25)
        ])

class PLUS(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def draw(self, mw, color=None):
        pygame.draw.line(mw, get_color(1) if color is None else color, [(self.x+self.cam.x)*self.cam.zoom, (self.y+self.cam.y)*self.cam.zoom], [lx(self, 0,1), ly(self,0,1)])

    def set_connection(self):
        self.out=[1]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1), ly_(self,0,1)]]

class Buffer(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0]
        self.input_pos_end=[None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos=[[lx_(self,0,1.5), ly_(self,0,1.5)]]
        self.input_pos=[[lx_(self,180,1.25),ly_(self,180,1.25)]]

    def update(self):
        self.out[0] = self.input[0]

    def draw(self, mw, color=[255, 255, 255]):
        p=[
            [lx(self, 240,1), ly(self,240,1)],
            [lx(self, 0  ,1), ly(self,0  ,1)],
            [lx(self, 120,1), ly(self,120,1)],
        ]
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self, 180,1.25),ly(self,180,1.25)
        ],[
            lx(self, 0,1.5),ly(self,0,1.5)
        ])
