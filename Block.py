import pygame
from progect.types_ import Camera, get_color
from math import cos, sin, radians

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

    def set_connection(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))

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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(0  ,1), ly(0  ,1)],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0,1),ly(0,1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(240,1)-lx(120,1))/3)+lx(120,1), ((ly(240,1)-ly(120,1))/3)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = min(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(90 ,cos(radians(30))), ly(90 ,cos(radians(30)))],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
            [lx(-90 ,cos(radians(30))), ly(-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + self.cam.x - self.size * cos(radians(30))) * self.cam.zoom,
                          (self.y + self.cam.y - self.size * cos(radians(30))) * self.cam.zoom,
                          self.size * self.cam.zoom * 2 * cos(radians(30)), 
                          self.size * self.cam.zoom * 2 * cos(radians(30)))
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, cos(radians(30))),ly(0, cos(radians(30)))
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(240,1)-lx(120,1))/3)+lx(120,1), ((ly(240,1)-ly(120,1))/3)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = max(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, 1),ly(0, 1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            ((lx(240,1)-lx(120,1))/3)+lx(120,1), ((ly(240,1)-ly(120,1))/3)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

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
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        p2=[
            [self.cam.zoom*((lx_(120,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(120,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
            [self.cam.zoom*((lx_(240,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(240,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, 1),ly(0, 1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def update(self):
        self.out[0] = 0 if self.input[0] == self.input[1] else self.input[0] + self.input[1]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        p2=[
            [self.cam.zoom*((lx_(120,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(120,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
            [self.cam.zoom*((lx_(240,1) + self.cam.x) + (self.size * 0.1) * cos(radians(self.a + 180))), self.cam.zoom*((ly_(240,1) + self.cam.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
        ]
        rect = pygame.Rect((self.cam.zoom*(lx_(120,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(120,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((self.cam.zoom*(lx_(240,1) + self.cam.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (self.cam.zoom*(ly_(240,1) + self.cam.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * self.cam.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * self.cam.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, 1),ly(0, 1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * .1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            self.cam.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.cam.x) + (self.size * 1) * cos(radians(self.a + 180))),
            self.cam.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.cam.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, -.3),ly(0, -.3)
        ],[
            lx(0,.3),ly(0,.3)
        ])
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(90, -.3),ly(90, -.3)
        ],[
            lx(90,.3),ly(90,.3)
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[lx_(180,1.25),ly_(180,1.25)]]

    def update(self):
        self.out[0] = self.input[0] * -1

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(0  ,1), ly(0  ,1)],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0,1),ly(0,1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])
        pygame.draw.line(mw, get_color(self.input[0]), [
            (lx(240,1)+lx(120,1))/2, (ly(240,1)+ly(120,1))/2
        ],[
            lx(180,1.25),ly(180,1.25)
        ])

class Button(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.update_connection_pos()

    def update_connection_pos(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(-45  ,1), ly(-45  ,1)],
            [lx(45,1), ly(45,1)],
            [lx(135,1),ly(135,1)],
            [lx(225,1),ly(225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            (((lx_(-45,1)+lx_(45,1))/2+self.cam.x)*self.cam.zoom), ((ly_(-45,1)+ly_(45,1))/2+self.cam.y)*self.cam.zoom
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

class Button_pulse(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.update_connection_pos()

    def update_connection_pos(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(-45  ,1), ly(-45  ,1)],
            [lx(45,1), ly(45,1)],
            [lx(135,1),ly(135,1)],
            [lx(225,1),ly(225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        p=[
            [lx(-45  ,1), ly(-45  ,1)],
            [lx(135,1),ly(135,1)],
            [lx(45,1), ly(45,1)],
            [lx(225,1),ly(225,1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            (((lx_(-45,1)+lx_(45,1))/2+self.cam.x)*self.cam.zoom), ((ly_(-45,1)+ly_(45,1))/2+self.cam.y)*self.cam.zoom
        ],[
            lx(0,1.5),ly(0,1.5)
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
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.input_pos=[[lx_(180,1.25),ly_(180,1.25)]]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(90 ,cos(radians(30))), ly(90 ,cos(radians(30)))],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
            [lx(-90 ,cos(radians(30))), ly(-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + self.cam.x - self.size * cos(radians(30))) * self.cam.zoom,
                          (self.y + self.cam.y - self.size * cos(radians(30))) * self.cam.zoom,
                          self.size * self.cam.zoom * 2 * cos(radians(30)), 
                          self.size * self.cam.zoom * 2 * cos(radians(30)))
        pygame.draw.circle(mw, get_color(self.input[0]), [(self.x + self.cam.x) * self.cam.zoom, (self.y + self.cam.y) * self.cam.zoom], self.size * self.cam.zoom * cos(radians(30)))
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.input[0]), [
            (lx(240,1)+lx(120,1))/2, (ly(240,1)+ly(120,1))/2
        ],[
            lx(180,1.25),ly(180,1.25)
        ])

class PLUS(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def draw(self, mw, color=None):
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        pygame.draw.line(mw, get_color(1) if color is None else color, [(self.x+self.cam.x)*self.cam.zoom, (self.y+self.cam.y)*self.cam.zoom], [lx(0,1), ly(0,1)])

    def set_connection(self):
        self.out=[1]
        self.update_connection_pos()

    def update_connection_pos(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1), ly_(0,1)]]

class Buffer(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0]
        self.input_pos_end=[None]
        self.update_connection_pos()

    def update_connection_pos(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_pos=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_pos=[[lx_(180,1.25),ly_(180,1.25)]]

    def update(self):
        self.out[0] = self.input[0]

    def draw(self, mw, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:self.cam.zoom*((self.x + self.cam.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:self.cam.zoom*((self.y + self.cam.y) + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(240,1), ly(240,1)],
            [lx(0  ,1), ly(0  ,1)],
            [lx(120,1), ly(120,1)],
        ]
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(180,1.25),ly(180,1.25)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])
