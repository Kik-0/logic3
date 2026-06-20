import pygame
from types_ import Camera, get_color
from math import cos, sin, radians, sqrt

# ── Pre-computed angle constants (computed once at import, never again) ──────
_COS = {}  # degrees -> cos(radians(deg))
_SIN = {}
def _precompute():
    for d in range(0, 360, 1):
        r = radians(d)
        _COS[d] = cos(r)
        _SIN[d] = sin(r)
_precompute()

def _cos(deg):
    d = int(deg) % 360
    if d not in _COS:
        _COS[d] = cos(radians(d))
        _SIN[d] = sin(radians(d))
    return _COS[d]

def _sin(deg):
    d = int(deg) % 360
    if d not in _SIN:
        _COS[d] = cos(radians(d))
        _SIN[d] = sin(radians(d))
    return _SIN[d]

# Module-level constants
_COS30 = cos(radians(30))
_SQRT3_2 = sqrt(3) / 2  # == cos(30°)

# ── Coordinate helpers using cached trig ─────────────────────────────────────
# Screen-space (zoom applied)
def lx(s, a, l):
    return s.cam.zoom * ((s.x + s.cam.x) + (s.size * l) * _cos(s.a + a))
def ly(s, a, l):
    return s.cam.zoom * ((s.y + s.cam.y) + (s.size * l) * _sin(s.a + a))
# World-space
def lx_(s, a, l):
    return s.x + (s.size * l) * _cos(s.a + a)
def ly_(s, a, l):
    return s.y + (s.size * l) * _sin(s.a + a)

# ── Helper: world→screen in one shot (avoids repeating the formula) ──────────
def ws(s, wx, wy):
    """world pos -> screen pos"""
    return ((wx + s.cam.x) * s.cam.zoom, (wy + s.cam.y) * s.cam.zoom)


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
        rect = pygame.Rect((self.x + self.cam.x) * self.cam.zoom,
                           (self.y + self.cam.y) * self.cam.zoom,
                           self.size * self.cam.zoom,
                           self.size * self.cam.zoom)
        pygame.draw.rect(mw, color, rect)

    def set_connection(self): ...
    def update(self): pass

    def get_input_pos(self):  return self.input_pos
    def get_out_pos(self):    return self.out_pos
    def get_input(self):      return self.input
    def get_out(self):        return self.out

    def update_connection_pos(self): ...

    def is_clicked(self, world_x, world_y):
        dx = world_x - self.x
        dy = world_y - self.y
        return dx*dx + dy*dy <= self.size * self.size   # no sqrt needed


# ── Shared helpers for the "triangle" gate family ────────────────────────────
def _tri_input_pos(s):
    """Return the two input world-positions for AND/OR/XOR/NOT-style gates."""
    a = s.a
    sz = s.size
    ca180 = _cos(a + 180)
    sa180 = _sin(a + 180)

    x120 = lx_(s, 120, 1);  y120 = ly_(s, 120, 1)
    x240 = lx_(s, 240, 1);  y240 = ly_(s, 240, 1)
    dx = x240 - x120;  dy = y240 - y120

    bump_x = sz * ca180
    bump_y = sz * sa180
    return [
        [dx/3  + x120 + bump_x, dy/3  + y120 + bump_y],
        [dx*2/3 + x120 + bump_x, dy*2/3 + y120 + bump_y],
    ]

def _draw_input_stubs(s, mw, scale=1.0):
    """Draw the two coloured input stub lines for AND/OR/XOR family."""
    a = s.a
    sz = s.size
    zoom = s.cam.zoom
    cx = s.cam.x;  cy = s.cam.y

    ca180 = _cos(a + 180);  sa180 = _sin(a + 180)
    x120 = lx_(s, 120, 1);  y120 = ly_(s, 120, 1)
    x240 = lx_(s, 240, 1);  y240 = ly_(s, 240, 1)
    dx = x240 - x120;  dy = y240 - y120

    for i, frac in enumerate((1/3, 2/3)):
        mid_x = dx*frac + x120
        mid_y = dy*frac + y120
        end_x = mid_x + sz * scale * ca180
        end_y = mid_y + sz * scale * sa180
        pygame.draw.line(mw, get_color(s.input[i]),
                         ((mid_x + cx)*zoom, (mid_y + cy)*zoom),
                         ((end_x + cx)*zoom, (end_y + cy)*zoom))

def _draw_input_stubs_xor(s, mw):
    """XOR/XOR_plus variant: stub goes from 0.1 offset to 1.0 offset."""
    a = s.a
    sz = s.size
    zoom = s.cam.zoom
    cx = s.cam.x;  cy = s.cam.y

    ca180 = _cos(a + 180);  sa180 = _sin(a + 180)
    x120 = lx_(s, 120, 1);  y120 = ly_(s, 120, 1)
    x240 = lx_(s, 240, 1);  y240 = ly_(s, 240, 1)
    dx = x240 - x120;  dy = y240 - y120

    for i, frac in enumerate((1/3, 2/3)):
        mid_x = dx*frac + x120
        mid_y = dy*frac + y120
        near_x = mid_x + sz * 0.1 * ca180
        near_y = mid_y + sz * 0.1 * sa180
        far_x  = mid_x + sz * 1.0 * ca180
        far_y  = mid_y + sz * 1.0 * sa180
        pygame.draw.line(mw, get_color(s.input[i]),
                         ((near_x + cx)*zoom, (near_y + cy)*zoom),
                         ((far_x  + cx)*zoom, (far_y  + cy)*zoom))

def _or_rect(s, base_angle_offset):
    """Build the arc Rect for OR/XOR family.  base_angle_offset 0 → 120°-vertex, 1 → 240°-vertex."""
    sz = s.size
    zoom = s.cam.zoom
    cx = s.cam.x;  cy = s.cam.y
    r = (sz*sz - (sz/2)**2) ** 0.5  # == sz * sqrt(3)/2 ≈ sz * 0.866

    if base_angle_offset == 0:
        bx = lx_(s, 120, 1);  by = ly_(s, 120, 1)
    else:
        bx = lx_(s, 240, 1);  by = ly_(s, 240, 1)

    return pygame.Rect(
        zoom*(bx + cx) - r*2*zoom,
        zoom*(by + cy) - r*2*zoom,
        r*4*zoom, r*4*zoom
    )


class Test(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 0,   1), ly(self, 0,   1)],
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),   ly(self, 0, 1)),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))
        _draw_input_stubs(self, mw)
        for i in self.out_pos:
            pygame.draw.rect(mw, [255, 0, 0],
                             pygame.Rect([(i[0]+self.cam.x)*self.cam.zoom-1,
                                          (i[1]+self.cam.y)*self.cam.zoom-1], [3, 3]))
        for i in self.input_pos:
            pygame.draw.rect(mw, [255, 255, 0],
                             pygame.Rect([(i[0]+self.cam.x)*self.cam.zoom-1,
                                          (i[1]+self.cam.y)*self.cam.zoom-1], [3, 3]))


class AND(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def update(self):
        self.out[0] = min(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        sz = self.size;  zoom = self.cam.zoom
        c30 = _COS30
        p = [
            [lx(self,  90, c30), ly(self,  90, c30)],
            [lx(self, 120, 1),   ly(self, 120, 1)],
            [lx(self, 240, 1),   ly(self, 240, 1)],
            [lx(self, -90, c30), ly(self, -90, c30)],
        ]
        rect = pygame.Rect(
            (self.x + self.cam.x - sz*c30)*zoom,
            (self.y + self.cam.y - sz*c30)*zoom,
            sz*zoom*2*c30, sz*zoom*2*c30)
        pygame.draw.arc(mw, color, rect,
                        radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, c30),  ly(self, 0, c30)),
                         (lx(self, 0, 1.5),  ly(self, 0, 1.5)))
        _draw_input_stubs(self, mw)


class OR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def update(self):
        self.out[0] = max(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        rect1 = _or_rect(self, 0)
        rect2 = _or_rect(self, 1)
        a = self.a
        pygame.draw.arc(mw, color, rect1, radians((a-30)*-1),   radians((a-(60+30))*-1))
        pygame.draw.arc(mw, color, rect2, radians((a+90)*-1),   radians((a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),   ly(self, 0, 1)),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))
        _draw_input_stubs(self, mw)


class XOR(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def update(self):
        i0, i1 = self.input
        if i0 == i1:          self.out[0] = 0
        elif i0 == 0:         self.out[0] = i1
        elif i1 == 0:         self.out[0] = i0
        else:                 self.out[0] = 1

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        a = self.a;  sz = self.size
        zoom = self.cam.zoom;  cx = self.cam.x;  cy = self.cam.y
        ca180 = _cos(a+180);  sa180 = _sin(a+180)
        p2 = [
            [zoom*((lx_(self,120,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,120,1)+cy) + sz*0.1*sa180)],
            [zoom*((lx_(self,240,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,240,1)+cy) + sz*0.1*sa180)],
        ]
        rect1 = _or_rect(self, 0)
        rect2 = _or_rect(self, 1)
        pygame.draw.arc(mw, color, rect1, radians((a-30)*-1),   radians((a-(60+30))*-1))
        pygame.draw.arc(mw, color, rect2, radians((a+90)*-1),   radians((a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),   ly(self, 0, 1)),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))
        _draw_input_stubs_xor(self, mw)


class XOR_plus(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def update(self):
        self.out[0] = 0 if self.input[0] == self.input[1] else self.input[0] + self.input[1]

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        a = self.a;  sz = self.size
        zoom = self.cam.zoom;  cx = self.cam.x;  cy = self.cam.y
        ca180 = _cos(a+180);  sa180 = _sin(a+180)
        p2 = [
            [zoom*((lx_(self,120,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,120,1)+cy) + sz*0.1*sa180)],
            [zoom*((lx_(self,240,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,240,1)+cy) + sz*0.1*sa180)],
        ]
        rect1 = _or_rect(self, 0)
        rect2 = _or_rect(self, 1)
        pygame.draw.arc(mw, color, rect1, radians((a-30)*-1),   radians((a-(60+30))*-1))
        pygame.draw.arc(mw, color, rect2, radians((a+90)*-1),   radians((a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),   ly(self, 0, 1)),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))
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
        _draw_input_stubs_xor(self, mw)


class XOR_sum(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0, 0]
        self.input_pos_end = [None, None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]
        self.input_pos = _tri_input_pos(self)

    def update(self):
        if self.input[0] == self.input[1] == 0:self.out[0] = 0
        elif self.input[0] == self.input[1]:self.out[0] = 1 if sum(self.input) < 0 else -1
        else:self.out[0]=sum(self.input)

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        a = self.a;  sz = self.size
        zoom = self.cam.zoom;  cx = self.cam.x;  cy = self.cam.y
        ca180 = _cos(a+180);  sa180 = _sin(a+180)
        p2 = [
            [zoom*((lx_(self,120,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,120,1)+cy) + sz*0.1*sa180)],
            [zoom*((lx_(self,240,1)+cx) + sz*0.1*ca180),
             zoom*((ly_(self,240,1)+cy) + sz*0.1*sa180)],
        ]
        rect1 = _or_rect(self, 0)
        rect2 = _or_rect(self, 1)
        pygame.draw.arc(mw, color, rect1, radians((a-30)*-1),   radians((a-(60+30))*-1))
        pygame.draw.arc(mw, color, rect2, radians((a+90)*-1),   radians((a-(60)+90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.lines(mw, color, 0, p2)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),   ly(self, 0, 1)),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))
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
        pygame.draw.line(mw, get_color(self.out[0]), [
            lx(self,-45,.2),ly(self,-45,.2)
        ],[
            lx(self, 45,.2),ly(self,45,.2)
        ])
        _draw_input_stubs_xor(self, mw)

class NOT(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0]
        self.input_pos_end = [None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos   = [[lx_(self, 0,   1.5), ly_(self, 0,   1.5)]]
        self.input_pos = [[lx_(self, 180, 1.25), ly_(self, 180, 1.25)]]

    def update(self):
        self.out[0] = self.input[0] * -1

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 0,   1), ly(self, 0,   1)],
            [lx(self, 120, 1), ly(self, 120, 1)],
            [lx(self, 240, 1), ly(self, 240, 1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 0, 1),    ly(self, 0, 1)),
                         (lx(self, 0, 1.5),  ly(self, 0, 1.5)))
        pygame.draw.line(mw, get_color(self.input[0]),
                         ((lx(self,240,1)+lx(self,120,1))/2,
                          (ly(self,240,1)+ly(self,120,1))/2),
                         (lx(self, 180, 1.25), ly(self, 180, 1.25)))


class Button(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, -45, 1), ly(self, -45, 1)],
            [lx(self,  45, 1), ly(self,  45, 1)],
            [lx(self, 135, 1), ly(self, 135, 1)],
            [lx(self, 225, 1), ly(self, 225, 1)],
        ]
        pygame.draw.lines(mw, color, 1, p)
        mid_x = (lx_(self,-45,1)+lx_(self,45,1))/2
        mid_y = (ly_(self,-45,1)+ly_(self,45,1))/2
        pygame.draw.line(mw, get_color(self.out[0]),
                         ((mid_x+self.cam.x)*self.cam.zoom,
                          (mid_y+self.cam.y)*self.cam.zoom),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))


class Button_pulse(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1.5), ly_(self, 0, 1.5)]]

    def draw(self, mw, color=[255, 255, 255]):
        corners = [(lx(self,a,1), ly(self,a,1)) for a in (-45, 45, 135, 225)]
        pygame.draw.lines(mw, color, 1, corners)
        pygame.draw.lines(mw, color, 1,
                          [corners[0], corners[2], corners[1], corners[3]])
        mid_x = (lx_(self,-45,1)+lx_(self,45,1))/2
        mid_y = (ly_(self,-45,1)+ly_(self,45,1))/2
        pygame.draw.line(mw, get_color(self.out[0]),
                         ((mid_x+self.cam.x)*self.cam.zoom,
                          (mid_y+self.cam.y)*self.cam.zoom),
                         (lx(self, 0, 1.5), ly(self, 0, 1.5)))

    def update(self): self.out[0] = 0


class LED(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.input = [0]
        self.input_pos_end = [None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.input_pos = [[lx_(self, 180, 1.25), ly_(self, 180, 1.25)]]

    def draw(self, mw, color=[255, 255, 255]):
        sz = self.size;  zoom = self.cam.zoom
        c30 = _COS30
        p = [
            [lx(self,  90, c30), ly(self,  90, c30)],
            [lx(self, 120, 1),   ly(self, 120, 1)],
            [lx(self, 240, 1),   ly(self, 240, 1)],
            [lx(self, -90, c30), ly(self, -90, c30)],
        ]
        rect = pygame.Rect(
            (self.x+self.cam.x - sz*c30)*zoom,
            (self.y+self.cam.y - sz*c30)*zoom,
            sz*zoom*2*c30, sz*zoom*2*c30)
        pygame.draw.circle(mw, get_color(self.input[0]),
                           ((self.x+self.cam.x)*zoom, (self.y+self.cam.y)*zoom),
                           sz*zoom*c30)
        pygame.draw.arc(mw, color, rect,
                        radians((self.a+90)*-1), radians((self.a-90)*-1))
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.input[0]),
                         ((lx(self,240,1)+lx(self,120,1))/2,
                          (ly(self,240,1)+ly(self,120,1))/2),
                         (lx(self, 180, 1.25), ly(self, 180, 1.25)))


class PLUS(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def draw(self, mw, color=None):
        pygame.draw.line(mw,
                         get_color(1) if color is None else color,
                         ((self.x+self.cam.x)*self.cam.zoom,
                          (self.y+self.cam.y)*self.cam.zoom),
                         (lx(self, 0, 1), ly(self, 0, 1)))

    def set_connection(self):
        self.out = [1]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos = [[lx_(self, 0, 1), ly_(self, 0, 1)]]


class Buffer(Block):
    def __init__(self, x, y, a, size=10):
        super().__init__(x, y, a, size)

    def set_connection(self):
        self.out = [0]
        self.input = [0]
        self.input_pos_end = [None]
        self.update_connection_pos()

    def update_connection_pos(self):
        self.out_pos   = [[lx_(self, 0,   1.5),  ly_(self, 0,   1.5)]]
        self.input_pos = [[lx_(self, 180, 1.25), ly_(self, 180, 1.25)]]

    def update(self):
        self.out[0] = self.input[0]

    def draw(self, mw, color=[255, 255, 255]):
        p = [
            [lx(self, 240, 1), ly(self, 240, 1)],
            [lx(self, 0,   1), ly(self, 0,   1)],
            [lx(self, 120, 1), ly(self, 120, 1)],
        ]
        pygame.draw.lines(mw, color, 0, p)
        pygame.draw.line(mw, get_color(self.out[0]),
                         (lx(self, 180, 1.25), ly(self, 180, 1.25)),
                         (lx(self, 0,   1.5),  ly(self, 0,   1.5)))
