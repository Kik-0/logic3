import pygame
from math import cos, sin, radians

pygame.init()

class Camera():
    def __init__(self):
        self.zoom = 1.0
        self.x = 0
        self.y = 0

class Block():
    def __init__(self, x, y, a, camera: Camera, size=10):
        self.x = x
        self.y = y
        self.a = a
        self.size = size
        camera = camera
        self.input = []
        self.out = []
        self.input_poz = []
        self.input_poz_end = []
        self.out_poz = []
        self.set_connection()

    def draw(self, color=[255, 255, 255]):
        # Отрисовка с учетом смещения камеры и зума
        rect = pygame.Rect((self.x + camera.x) * camera.zoom,
                           (self.y + camera.y) * camera.zoom,
                           self.size * camera.zoom, 
                           self.size * camera.zoom)
        pygame.draw.rect(mw, color, rect)

    def set_connection(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))

    def updeit(self):
        pass

    def get_input_poz(self):
        return self.input_poz
    def get_out_poz(self):
        return self.out_poz
    def get_input(self):
        return self.input
    def get_out(self):
        return self.out

    def updeit_connection_poz(self):...

    def is_clicked(self, world_x, world_y):
        return ((world_x - self.x) ** 2 + (world_y - self.y) ** 2) ** 0.5 <= self.size

class Connection():
    def __init__(self, blockInput:Block, blockOut:Block, NInput, NOut):
        self.blockInput = blockInput
        self.blockOut = blockOut
        self.NInput = NInput
        self.NOut = NOut
    def draw(self, color=[255, 255, 255]):
        pygame.draw.line(mw, get_color(self.blockOut.out[self.NOut]), [
            (self.blockOut.get_out_poz()[self.NOut][0] + camera.x) * camera.zoom,
            (self.blockOut.get_out_poz()[self.NOut][1] + camera.y) * camera.zoom
        ], [
            (self.blockInput.get_input_poz()[self.NInput][0] + camera.x) * camera.zoom,
            (self.blockInput.get_input_poz()[self.NInput][1] + camera.y) * camera.zoom
        ])
    def updeit_connection_poz(self):
        if self.blockOut in objs:
            self.blockOut.updeit_connection_poz()
        if self.blockInput in objs:
            self.blockInput.updeit_connection_poz()
    def updeit_connection(self):
        if self.blockInput not in objs or self.blockOut not in objs:
            return
        if self.NInput < len(self.blockInput.input) and self.NOut < len(self.blockOut.out):
            self.blockInput.input[self.NInput] = self.blockOut.out[self.NOut]

class Test(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_poz_end=[None, None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_poz=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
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
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        for i in self.out_poz:
            pygame.draw.rect(mw, [255, 0, 0], pygame.Rect([(i[0] + camera.x)*camera.zoom-1, (i[1] + camera.y)*camera.zoom-1], [3, 3]))
        for i in self.input_poz:
            pygame.draw.rect(mw, [255, 255, 0], pygame.Rect([(i[0] + camera.x)*camera.zoom-1, (i[1] + camera.y)*camera.zoom-1], [3, 3]))
        if self.input[0] == 1:
            print("testA")

class AND(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_poz_end=[None, None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_poz=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def updeit(self):
        self.out[0] = min(self.input)

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(90 ,cos(radians(30))), ly(90 ,cos(radians(30)))],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
            [lx(-90 ,cos(radians(30))), ly(-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + camera.x - self.size * cos(radians(30))) * camera.zoom,
                          (self.y + camera.y - self.size * cos(radians(30))) * camera.zoom,
                          self.size * camera.zoom * 2 * cos(radians(30)), 
                          self.size * camera.zoom * 2 * cos(radians(30)))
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
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class OR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_poz_end=[None, None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_poz=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def updeit(self):
        self.out[0] = max(self.input)

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        rect = pygame.Rect((camera.zoom*(lx_(120,1) + camera.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * camera.zoom,
                          (camera.zoom*(ly_(120,1) + camera.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * camera.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((camera.zoom*(lx_(240,1) + camera.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * camera.zoom,
                          (camera.zoom*(ly_(240,1) + camera.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * camera.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4)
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
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            ((lx(240,1)-lx(120,1))/3*2)+lx(120,1), ((ly(240,1)-ly(120,1))/3*2)+ly(120,1)
        ],[
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class XOR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0, 0]
        self.input_poz_end=[None, None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_poz=[[((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + self.size*sin(radians(self.a + 180))],
                        
                        [((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + self.size*cos(radians(self.a + 180)),
                         ((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + self.size*sin(radians(self.a + 180))]]

    def updeit(self):
        if self.input[0] == self.input[1]:
            self.out[0] = 0
        elif self.input[0] == 0:
            self.out[0] = self.input[1]
        elif self.input[1] == 0:
            self.out[0] = self.input[0]
        else:
            self.out[0] = 1

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
        ]
        p2=[
            [camera.zoom*((lx_(120,1) + camera.x) + (self.size * 0.1) * cos(radians(self.a + 180))), camera.zoom*((ly_(120,1) + camera.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
            [camera.zoom*((lx_(240,1) + camera.x) + (self.size * 0.1) * cos(radians(self.a + 180))), camera.zoom*((ly_(240,1) + camera.y) + (self.size * 0.1) * sin(radians(self.a + 180)))],
        ]
        rect = pygame.Rect((camera.zoom*(lx_(120,1) + camera.x))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * camera.zoom,
                          (camera.zoom*(ly_(120,1) + camera.y))-((((self.size**2)-((self.size/2)**2))**.5) * 2) * camera.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a-30)*-1), radians((self.a-(60+30))*-1))
        rect = pygame.Rect((camera.zoom*(lx_(240,1) + camera.x))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * camera.zoom,
                          (camera.zoom*(ly_(240,1) + camera.y))-((((self.size**2)-((self.size/2)**2))**.5)* 2) * camera.zoom,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4,
                          (((self.size**2)-((self.size/2)**2))**.5) * camera.zoom * 4)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(0, 1),ly(0, 1)
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

        pygame.draw.line(mw, get_color(self.input[0]), [
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + camera.x) + (self.size * .1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + camera.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])
        pygame.draw.line(mw, get_color(self.input[1]), [
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + camera.x) + (self.size * .1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + camera.y) + (self.size * .1) * sin(radians(self.a + 180)))
        ],[
            camera.zoom*((((lx_(240,1)-lx_(120,1))/3*2)+lx_(120,1) + camera.x) + (self.size * 1) * cos(radians(self.a + 180))),
            camera.zoom*((((ly_(240,1)-ly_(120,1))/3*2)+ly_(120,1) + camera.y) + (self.size * 1) * sin(radians(self.a + 180)))
        ])

class NOT(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)
    def set_connection(self):
        self.out=[0]
        self.input=[0]
        self.input_poz_end=[None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]
        self.input_poz=[[lx_(180,1.25),ly_(180,1.25)]]

    def updeit(self):
        self.out[0] = 0 if self.input[0] == 1 else 1

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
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
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.out_poz=[[lx_(0,1.5), ly_(0,1.5)]]

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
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
            (((lx_(-45,1)+lx_(45,1))/2+camera.x)*camera.zoom), ((ly_(-45,1)+ly_(45,1))/2+camera.y)*camera.zoom
        ],[
            lx(0,1.5),ly(0,1.5)
        ])

class LED(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.input=[0]
        self.input_poz_end=[None]
        self.updeit_connection_poz()

    def updeit_connection_poz(self):
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        self.input_poz=[[lx_(180,1.25),ly_(180,1.25)]]

    def draw(self, color=[255, 255, 255]):
        # lx --> lambda x
        lx=lambda a, l:camera.zoom*((self.x + camera.x) + (self.size * l) * cos(radians(self.a + a)))
        ly=lambda a, l:camera.zoom*((self.y + camera.y) + (self.size * l) * sin(radians(self.a + a)))
        lx_=lambda a, l:(self.x + (self.size * l) * cos(radians(self.a + a)))
        ly_=lambda a, l:(self.y + (self.size * l) * sin(radians(self.a + a)))
        p=[
            [lx(90 ,cos(radians(30))), ly(90 ,cos(radians(30)))],
            [lx(120,1), ly(120,1)],
            [lx(240,1), ly(240,1)],
            [lx(-90 ,cos(radians(30))), ly(-90 ,cos(radians(30)))],
        ]
        rect = pygame.Rect((self.x + camera.x - self.size * cos(radians(30))) * camera.zoom,
                          (self.y + camera.y - self.size * cos(radians(30))) * camera.zoom,
                          self.size * camera.zoom * 2 * cos(radians(30)), 
                          self.size * camera.zoom * 2 * cos(radians(30)))
        pygame.draw.rect(mw, get_color(self.input[0]), rect)
        pygame.draw.arc(mw, color, rect, radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.input[0]), [
            (lx(240,1)+lx(120,1))/2, (ly(240,1)+ly(120,1))/2
        ],[
            lx(180,1.25),ly(180,1.25)
        ])

сolor_plus=[255, 255, 0]
сolor_minus=[255, 0, 0]
сolor_zero=[0, 0, 255]
def get_color(value):
    if value == 1:
        return сolor_plus
    elif value == 0:
        return сolor_zero
    elif value == -1:
        return сolor_minus
    return [255, 255, 255]

mw = pygame.display.set_mode((100, 100), flags=20)
clock = pygame.time.Clock()
camera = Camera()
ClassListBlock={
    pygame.K_1:NOT,
    pygame.K_2:AND,
    pygame.K_3:OR,
    pygame.K_4:XOR,
    pygame.K_5:Button,
    pygame.K_6:LED
}
NBlock=0
objs:list[Block] = [NOT(10, 10, 0)]#[NOT(10, 10, 0, camera), AND(10, -20, 0, camera), OR(10, -50, 0, camera), Test(-30, 10 , 0, camera), Block(30, 10, 0, camera), Block(0, 0, 0, 1)]
connections:list[Connection] = []
pending_connection = None

def cleanup_connections():
    global connections
    connections = [c for c in connections if c.blockInput in objs and c.blockOut in objs]


def main():
    global pending_connection
    ClassBlock=Test
    selection=False
    selected_port=None
    target_objs:Block=[]
    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                ClassBlock=ClassBlock if ClassListBlock.get(event.key) == None else ClassListBlock.get(event.key)
                if event.key == pygame.K_e:
                    for i in target_objs:
                        if i.a % 90 != 0:i.a=0
                        i.a-=90
                        i.x, i.y = ((i.x - x) * cos(radians(-90)) - (i.y - y) * sin(radians(-90))), \
                                ((i.x - x) * sin(radians(-90)) + (i.y - y) * cos(radians(-90)))
                        i.x, i.y = i.x+x, i.y+y
                if event.key == pygame.K_q:
                    for i in target_objs:
                        i.a+=90
                        i.x, i.y = ((i.x - x) * cos(radians(90)) - (i.y - y) * sin(radians(90))), \
                                ((i.x - x) * sin(radians(90)) + (i.y - y) * cos(radians(90)))
                        i.x, i.y = i.x+x, i.y+y
                if event.key == pygame.K_LSHIFT:
                    selection=True
                    startX, startY=pygame.mouse.get_pos()
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LSHIFT:
                    endX, endY=pygame.mouse.get_pos()
                    startX = startX / camera.zoom - camera.x
                    startY = startY / camera.zoom - camera.y
                    endX = endX / camera.zoom - camera.x
                    endY = endY / camera.zoom - camera.y
                    selection=False
                    for i in objs:
                        if (min(endX, startX) < i.x and i.x < max(endX, startX)) and (min(endY, startY) < i.y and i.y < max(endY, startY)) and not i in target_objs:
                            target_objs.append(i)

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                old_zoom = camera.zoom

                # Определяем направление зума
                if event.button == 4: # Zoom In
                    camera.zoom *= 1.1
                if event.button == 5: # Zoom Out
                    camera.zoom /= 1.1

                if event.button == 1:
                    world_mouse_x = mouse_x / camera.zoom - camera.x
                    world_mouse_y = mouse_y / camera.zoom - camera.y

                    _=selected_port==None
                    selected_port = None
                    min_dist = 5

                    for i in objs:
                        for n, j in enumerate(i.get_out_poz()):
                            if j is not None:
                                dist = ((j[0] - world_mouse_x)**2 + (j[1] - world_mouse_y)**2)**0.5
                                if dist < min_dist:
                                    min_dist = dist
                                    selected_port = ("out", i, n)
                        for n, j in enumerate(i.get_input_poz()):
                            if j is not None:
                                dist = ((j[0] - world_mouse_x)**2 + (j[1] - world_mouse_y)**2)**0.5
                                if dist < min_dist:
                                    min_dist = dist
                                    selected_port = ("in", i, n)

                    if selected_port is not None:
                        direction, obj, port_index = selected_port
                        if direction == "out":
                            pending_connection = selected_port
                        elif direction == "in" and pending_connection is not None:
                            _, src_obj, src_index = pending_connection
                            if obj is not src_obj:
                                connections.append(Connection(obj, src_obj, port_index, src_index))
                            pending_connection = None
                    elif _:
                        clicked_button = None
                        for obj in objs:
                            if isinstance(obj, Button) and obj.is_clicked(world_mouse_x, world_mouse_y):
                                clicked_button = obj
                                break
                        if clicked_button is not None:
                            clicked_button.out[0] = 0 if clicked_button.out[0] == 1 else 1
                        else:
                            _=ClassBlock((event.pos[0]/camera.zoom)-camera.x, (event.pos[1]/camera.zoom)-camera.y, 0, camera)
                            objs.append(_)
                            target_objs.append(_)
                if event.button == 3:
                    # Преобразуем координаты мыши в мировые координаты один раз
                    world_mouse_x = mouse_x / camera.zoom - camera.x
                    world_mouse_y = mouse_y / camera.zoom - camera.y

                    try:target_objs = [objs[0]]
                    except:break
                    min_dist = ((target_objs[0].x - world_mouse_x)**2 + (target_objs[0].y - world_mouse_y)**2)**0.5

                    for i in objs:
                        # Считаем расстояние до текущего объекта
                        dist = ((i.x - world_mouse_x)**2 + (i.y - world_mouse_y)**2)**0.5
                        
                        # Если это расстояние меньше того, что мы уже находили
                        if dist < min_dist:
                            min_dist = dist
                            target_objs[0] = i

                # Рассчитываем изменение координат, чтобы зум шел в точку курсора
                # Формула: смещение = точка_мыши * (1/старый_зум - 1/новый_зум)
                if old_zoom != camera.zoom:
                    camera.x -= (mouse_x / old_zoom - mouse_x / camera.zoom)
                    camera.y -= (mouse_y / old_zoom - mouse_y / camera.zoom)

        keys = pygame.key.get_pressed()
        move_speed = 10 / camera.zoom # Скорость зависит от зума

        if keys[pygame.K_w]: camera.y += move_speed
        if keys[pygame.K_s]: camera.y -= move_speed
        if keys[pygame.K_a]: camera.x += move_speed
        if keys[pygame.K_d]: camera.x -= move_speed

        mw.fill((0, 0, 0))

        if selection:
            endX, endY= pygame.mouse.get_pos()
            pygame.draw.lines(mw, [0, 0, 255], 1, [[startX, startY], [endX, startY], [endX, endY], [startX, endY]])

        cleanup_connections()
        for i in connections:i.draw()
        for i in objs:i.draw()
        if selected_port is not None:
            port_type, port_obj, port_index = selected_port
            if port_type == "out":
                port_pos = port_obj.get_out_poz()[port_index]
            else:
                port_pos = port_obj.get_input_poz()[port_index]
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_mouse_x = mouse_x / camera.zoom - camera.x
            world_mouse_y = mouse_y / camera.zoom - camera.y
            pygame.draw.line(mw, [255, 255, 255], [(port_pos[0] + camera.x) * camera.zoom, (port_pos[1] + camera.y) * camera.zoom], [mouse_x, mouse_y])

        for i in connections:i.updeit_connection()
        for i in objs:i.updeit()

        x=y=0
        for j in target_objs:
            x+=j.x
            y+=j.y
        try:
            x=x/len(target_objs)
            y=y/len(target_objs)
        except:pass
        for i in target_objs:
            i.draw(color=[0, 0, 255])
            if keys[pygame.K_r]:
                i.a-=1
                i.x, i.y = ((i.x - x) * cos(radians(-1)) - (i.y - y) * sin(radians(-1))), \
                           ((i.x - x) * sin(radians(-1)) + (i.y - y) * cos(radians(-1)))
                i.x, i.y = i.x+x, i.y+y
            if keys[pygame.K_t]:
                i.a+=1
                i.x, i.y = ((i.x - x) * cos(radians(1)) - (i.y - y) * sin(radians(1))), \
                           ((i.x - x) * sin(radians(1)) + (i.y - y) * cos(radians(1)))
                i.x, i.y = i.x+x, i.y+y
            if keys[pygame.K_f]:
                Mx, My=pygame.mouse.get_pos()
                i.x = (Mx / camera.zoom - camera.x) + (i.x - x)
                i.y = (My / camera.zoom - camera.y) + (i.y - y)
            if keys[pygame.K_g]:
                Mx, My=pygame.mouse.get_pos()
                Mx = Mx / camera.zoom - camera.x
                My = My / camera.zoom - camera.y
                i.size=((x - Mx)**2 + (y - My)**2)**0.5
            if keys[pygame.K_x]:
                objs.remove(i)
            i.updeit_connection_poz()
        if keys[pygame.K_x]:
            target_objs=[]
            cleanup_connections()

        pygame.display.update()
        clock.tick(255)

if __name__ == "__main__":
    main()
