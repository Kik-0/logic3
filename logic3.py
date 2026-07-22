import pygame
from Block import *
from types_ import *
from math import cos, sin, radians
from copy import copy

pygame.init()

class Connection():
    def __init__(self, blockInput:Block, blockOut:Block, NInput, NOut):
        self.blockInput = blockInput
        self.blockOut = blockOut
        self.NInput = NInput
        self.NOut = NOut

    def draw(self, mw, color=[255, 255, 255]):
        zoom = camera.zoom;  cx = camera.x;  cy = camera.y
        op = self.blockOut.get_out_pos()[self.NOut]
        ip = self.blockInput.get_input_pos()[self.NInput]
        pygame.draw.line(mw, get_color(self.blockOut.out[self.NOut]),
                         ((op[0]+cx)*zoom, (op[1]+cy)*zoom),
                         ((ip[0]+cx)*zoom, (ip[1]+cy)*zoom))

    def update_connection_pos(self):
        if self.blockOut in objs:
            self.blockOut.update_connection_pos()
        if self.blockInput in objs:
            self.blockInput.update_connection_pos()

    def update_connection(self):
        if self.blockInput not in objs_set or self.blockOut not in objs_set:
            return
        if self.NInput < len(self.blockInput.input) and self.NOut < len(self.blockOut.out):
            self.blockInput.input[self.NInput] = self.blockOut.out[self.NOut]


mw = pygame.display.set_mode((100, 100), flags=20)
clock = pygame.time.Clock()
ClassListBlock = {
    pygame.K_1: NOT,
    pygame.K_2: AND,
    pygame.K_3: OR,
    pygame.K_4: XOR,
    pygame.K_5: XOR_plus,
    pygame.K_6: Button,
    pygame.K_7: LED,
    pygame.K_8: Button_pulse,
    pygame.K_9: XOR_sum,
    pygame.K_0: Buffer,
    pygame.K_EQUALS: PLUS,
}
NBlock = 0
objs: list[Block] = [NOT(0, 0, 0)]
objs_set: set = set(objs)          # O(1) membership — keep in sync with objs
camera = Camera()
connections: list[Connection] = []
pending_connection = None
font = pygame.font.SysFont("Arial Black", 16)
pygame.display.set_caption("Logic3")
_logo = ""
for i in __file__.split("\\")[:-1]: _logo += i + "\\"
try: pygame.display.set_icon(pygame.image.load(_logo + "logic3Logo64x64.png"))
except: print("Icon not found :(")
textHint = "1-9 (0, + or =) - Blocks\nleft click to create\nwasd - move\nq and e - rotate90\nr and t - rotate1\nControl + C/V - copy/paste\nControl + S/L/K - save/load/ecsport\nf - move Block\nshift - select multiple\nright click - select closest\nright click on connection - delete connection\no - stop Frames\np - next Frame\ni - int\nTAB - CLOLSE/OPEN HINT <--"
hint_lines = [font.render(line, True, (255, 255, 255)) for line in textHint.split("\n")]


def _add_obj(obj):
    objs.append(obj)
    objs_set.add(obj)

def _remove_obj(obj):
    objs.remove(obj)
    objs_set.discard(obj)

def cleanup_connections():
    global connections
    connections = [c for c in connections
                   if c.blockInput in objs_set and c.blockOut in objs_set]


def main():
    global pending_connection, mw, hint_lines, objs_set
    ClassBlock = Test
    selection = False
    selected_port = None
    target_objs: list[Block] = []
    copy_objs: list[Block] = []
    copy_connections: list[Connection] = []
    IntPoz=False
    stopFrames = nextFrames = True
    _f11 = False

    size = mw.get_size()
    _ms = None

    # Centre of selected objects — recomputed only when target_objs changes
    cx_sel = cy_sel = 0.0

    def _recalc_centre():
        nonlocal cx_sel, cy_sel
        if target_objs:
            cx_sel = sum(j.x for j in target_objs) / len(target_objs)
            cy_sel = sum(j.y for j in target_objs) / len(target_objs)
        else:
            cx_sel = cy_sel = 0.0

    while 1:
        x, y = cx_sel, cy_sel   # use cached centre

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.DROPFILE:
                _ecsport = keys[pygame.K_k]
                _lenObj = len(objs)
                try:
                    with open(event.file, "r") as f:
                        lines = f.readlines()
                        if not _ecsport:
                            objs.clear()
                            objs_set.clear()
                            connections.clear()
                        target_objs.clear()
                        for line in lines:
                            parts = line.split()
                            if parts[0] == "Connection":
                                _, blockInputIndex, blockOutIndex, input_index, output_index = parts
                                if not _ecsport:
                                    connections.append(Connection(objs[int(blockInputIndex)], objs[int(blockOutIndex)], int(input_index), int(output_index)))
                                else:
                                    connections.append(Connection(objs[int(blockInputIndex)+_lenObj], objs[int(blockOutIndex)+_lenObj], int(input_index), int(output_index)))
                            else:
                                class_name, lx2, ly2, la, lsize = parts
                                cls = globals()[class_name]
                                new_b = cls(float(lx2), float(ly2), float(la), float(lsize))
                                _add_obj(new_b)
                                if _ecsport: target_objs.append(new_b)
                        _recalc_centre()
                except Exception as e:
                    print("Error loading file:", e)
                    mw.blit(font.render("Error loading file:"+str(e)+":(", True, (255,0,0), (0,0,0)), (0,0))
                    pygame.display.update()
                    pygame.time.wait(1000)
                size = mw.get_size()

            if event.type == pygame.WINDOWRESIZED:
                size = mw.get_size()

            if event.type == pygame.KEYDOWN:
                ClassBlock = ClassBlock if ClassListBlock.get(event.key) is None else ClassListBlock.get(event.key)

                if event.key == pygame.K_e:
                    for i in target_objs:
                        i.a -= 90
                        i.x, i.y = (
                            (i.x-x)*cos(radians(-90)) - (i.y-y)*sin(radians(-90)) + x,
                            (i.x-x)*sin(radians(-90)) + (i.y-y)*cos(radians(-90)) + y,
                        )
                    _recalc_centre()

                if event.key == pygame.K_q:
                    for i in target_objs:
                        if i.a % 90 != 0: i.a = 0
                        i.a += 90
                        i.x, i.y = (
                            (i.x-x)*cos(radians(90)) - (i.y-y)*sin(radians(90)) + x,
                            (i.x-x)*sin(radians(90)) + (i.y-y)*cos(radians(90)) + y,
                        )
                    _recalc_centre()

                if event.key == pygame.K_v and len(target_objs) != 0:
                    cx2 = cy2 = 0.0
                    for i in copy_objs:
                        cx2 += i.x;  cy2 += i.y
                    if copy_objs:
                        cx2 /= len(copy_objs);  cy2 /= len(copy_objs)

                    Mx, My = pygame.mouse.get_pos()
                    new_objs = []
                    for i in copy_objs:
                        _ = copy(i)
                        new_objs.append(_)
                        _.x = (Mx/camera.zoom - camera.x) + (_.x - cx2)
                        _.y = (My/camera.zoom - camera.y) + (_.y - cy2)
                        _.set_connection()
                        _add_obj(_)
                        target_objs.append(_)

                    for c in copy_connections:
                        _ = copy(c)
                        _.blockInput = new_objs[copy_objs.index(c.blockInput)]
                        _.blockOut   = new_objs[copy_objs.index(c.blockOut)]
                        connections.append(_)
                    cleanup_connections()
                    _recalc_centre()

                if event.key == pygame.K_TAB:
                    global textHint
                    if textHint != "": textHint = ""
                    else: textHint = "1-9 (0, + or =) - Blocks\nleft click to create\nwasd - move\nq and e - rotate90\nr and t - rotate1\nControl + C/V - copy/paste\nControl + S/L/K - save/load/ecsport\nf - move Block\nshift - select multiple\nright click - select closest\nright click on connection - delete connection\no - stop Frames\np - next Frame\ni - int\nTAB - clolse/open hint"
                    hint_lines = [font.render(line, True, (255, 255, 255)) for line in textHint.split("\n")]

                if event.key == pygame.K_LSHIFT:
                    selection = True
                    startX, startY = pygame.mouse.get_pos()

                if event.key == pygame.K_o: stopFrames = not stopFrames
                if event.key == pygame.K_p: nextFrames = True
                if event.key == pygame.K_i: IntPoz = not IntPoz

                if event.key == pygame.K_F11:
                    from pyautogui import size as screenSize
                    _f11 = not _f11
                    if _f11: mw = pygame.display.set_mode(screenSize(), flags=pygame.FULLSCREEN)
                    else:    mw = pygame.display.set_mode(screenSize(), flags=20)
                    size = mw.get_size()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LSHIFT:
                    endX, endY = pygame.mouse.get_pos()
                    startX = startX/camera.zoom - camera.x
                    startY = startY/camera.zoom - camera.y
                    endX   = endX/camera.zoom   - camera.x
                    endY   = endY/camera.zoom   - camera.y
                    selection = False
                    target_set = set(target_objs)
                    for i in objs:
                        if (min(endX,startX) < i.x < max(endX,startX) and
                                min(endY,startY) < i.y < max(endY,startY) and
                                i not in target_set):
                            target_objs.append(i)
                    _recalc_centre()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                old_zoom = camera.zoom

                if event.button == 4: camera.zoom *= 1.1
                if event.button == 5: camera.zoom /= 1.1

                if event.button == 1:
                    world_mouse_x = mouse_x/camera.zoom - camera.x
                    world_mouse_y = mouse_y/camera.zoom - camera.y

                    _ = selected_port is None
                    selected_port = None
                    min_dist2 = 25   # 5² — use squared distance, no sqrt

                    for i in objs:
                        for n, j in enumerate(i.get_out_pos()):
                            if j is not None:
                                d2 = (j[0]-world_mouse_x)**2 + (j[1]-world_mouse_y)**2
                                if d2 < min_dist2:
                                    min_dist2 = d2
                                    selected_port = ("out", i, n)
                        for n, j in enumerate(i.get_input_pos()):
                            if j is not None:
                                d2 = (j[0]-world_mouse_x)**2 + (j[1]-world_mouse_y)**2
                                if d2 < min_dist2:
                                    min_dist2 = d2
                                    selected_port = ("in", i, n)

                    if selected_port is not None:
                        direction, obj, port_index = selected_port
                        if direction == "out":
                            pending_connection = selected_port
                        elif direction == "in" and pending_connection is not None:
                            _, src_obj, src_index = pending_connection
                            connections.append(Connection(obj, src_obj, port_index, src_index))
                            pending_connection = None
                    elif _:
                        clicked_button = None
                        for obj in objs:
                            if isinstance(obj, Button) and obj.is_clicked(world_mouse_x, world_mouse_y):
                                clicked_button = obj
                                break
                            elif isinstance(obj, Button_pulse) and obj.is_clicked(world_mouse_x, world_mouse_y):
                                clicked_button = obj
                                break
                        if clicked_button is not None:
                            clicked_button.out[0] = {0:1, 1:-1, -1:0}[clicked_button.out[0]]
                        else:
                            new_b = ClassBlock((event.pos[0]/camera.zoom)-camera.x,
                                               (event.pos[1]/camera.zoom)-camera.y, 0, camera)
                            _add_obj(new_b)
                            target_objs.append(new_b)
                            _recalc_centre()

                if event.button == 3:
                    world_mouse_x = mouse_x/camera.zoom - camera.x
                    world_mouse_y = mouse_y/camera.zoom - camera.y

                    try: target_objs = [objs[0]]
                    except: break

                    min_dist2 = (target_objs[0].x-world_mouse_x)**2 + (target_objs[0].y-world_mouse_y)**2
                    for i in objs:
                        d2 = (i.x-world_mouse_x)**2 + (i.y-world_mouse_y)**2
                        if d2 < min_dist2:
                            min_dist2 = d2
                            target_objs[0] = i
                    _recalc_centre()

                    for i in connections:
                        A = i.blockInput.get_input_pos()[i.NInput]
                        B = i.blockOut.get_out_pos()[i.NOut]
                        dx = A[0]-B[0];  dy = A[1]-B[1]
                        denom = dx*dx + dy*dy
                        if denom == 0: continue
                        t = ((world_mouse_x-A[0])*dx + (world_mouse_y-A[1])*dy) / denom
                        t = max(-1, min(t, 0))
                        px = A[0]+t*dx;  py = A[1]+t*dy
                        if ((world_mouse_x-px)**2 + (world_mouse_y-py)**2)*0.5 < 1:
                            connections.remove(i)
                            break

                if old_zoom != camera.zoom:
                    camera.x -= (mouse_x/old_zoom - mouse_x/camera.zoom)
                    camera.y -= (mouse_y/old_zoom - mouse_y/camera.zoom)

        keys = pygame.key.get_pressed()
        move_speed = 10/camera.zoom

        if keys[pygame.K_w]: camera.y += move_speed
        if keys[pygame.K_s]: camera.y -= move_speed
        if keys[pygame.K_a]: camera.x += move_speed
        if keys[pygame.K_d]: camera.x -= move_speed

        mw.fill((0, 0, 0))

        textBlock = font.render(f"{ClassBlock.__name__} {len(objs)} {'' if stopFrames else 'stop'} {_ms} {"int" if IntPoz else ''}", True, (255, 255, 255))
        mw.blit(textBlock, (0, size[1]-textBlock.get_height()))
        current_y = size[1] - textBlock.get_height()
        for textHintLine in reversed(hint_lines):
            current_y -= textHintLine.get_height()
            mw.blit(textHintLine, (0, current_y))

        if selection:
            endX, endY = pygame.mouse.get_pos()
            pygame.draw.lines(mw, [0, 0, 255], 1,
                              [[startX,startY],[endX,startY],[endX,endY],[startX,endY]])

        for i in connections: i.draw(mw)
        for i in objs:        i.draw(mw)

        if selected_port is not None:
            port_type, port_obj, port_index = selected_port
            port_pos = (port_obj.get_out_pos() if port_type == "out"
                        else port_obj.get_input_pos())[port_index]
            mouse_x, mouse_y = pygame.mouse.get_pos()
            pygame.draw.line(mw, [255, 255, 255],
                             [(port_pos[0]+camera.x)*camera.zoom,
                              (port_pos[1]+camera.y)*camera.zoom],
                             [mouse_x, mouse_y])

        if nextFrames or stopFrames:
            for i in connections: i.update_connection()
            for i in objs:        i.update()

        moved = False
        for i in target_objs:
            i.draw(mw, color=[0, 0, 255])
            if keys[pygame.K_r]:
                i.a -= 1
                i.x, i.y = (
                    (i.x-x)*cos(radians(-1)) - (i.y-y)*sin(radians(-1)) + x,
                    (i.x-x)*sin(radians(-1)) + (i.y-y)*cos(radians(-1)) + y,
                )
                moved = True
            if keys[pygame.K_t]:
                i.a += 1
                i.x, i.y = (
                    (i.x-x)*cos(radians(1)) - (i.y-y)*sin(radians(1)) + x,
                    (i.x-x)*sin(radians(1)) + (i.y-y)*cos(radians(1)) + y,
                )
                moved = True
            if keys[pygame.K_f]:
                Mx, My = pygame.mouse.get_pos()
                i.x = (Mx/camera.zoom - camera.x) + (i.x - x)
                i.y = (My/camera.zoom - camera.y) + (i.y - y)
                moved = True
            if keys[pygame.K_g]:
                Mx, My = pygame.mouse.get_pos()
                Mx = Mx/camera.zoom - camera.x
                My = My/camera.zoom - camera.y
                i.size = ((x-Mx)**2 + (y-My)**2)**0.5
            if keys[pygame.K_x]:
                _remove_obj(i)
            if IntPoz:
                i.x=int(i.x)
                i.y=int(i.y)
                i.a=int(i.a)
                i.size=int(i.size)
            i.update_connection_pos()

        if moved:
            _recalc_centre()

        if keys[pygame.K_x]:
            target_objs = []
            cleanup_connections()

        if keys[pygame.K_c] and keys[pygame.K_LCTRL]:
            copy_objs = copy(target_objs)
            target_set = set(target_objs)
            copy_connections = [c for c in connections
                                if c.blockInput in target_set and c.blockOut in target_set]

        if keys[pygame.K_s] and keys[pygame.K_LCTRL]:
            input_text = Terminal(pygame, mw, font, clock)
            try:
                with open(input_text+".txt", "w") as f:
                    for obj in objs:
                        f.write(f"{obj.__class__.__name__} {obj.x} {obj.y} {obj.a} {obj.size}\n")
                    for conn in connections:
                        f.write(f"Connection {objs.index(conn.blockInput)} {objs.index(conn.blockOut)} {conn.NInput} {conn.NOut}\n")
            except Exception as e:
                print("Error saving file:", e)
                mw.blit(font.render("Error saving file:"+str(e)+":(", True, (255,0,0), (0,0,0)), (0,0))
                pygame.display.update()
                pygame.time.wait(1000)
            size = mw.get_size()

        if (keys[pygame.K_l] and keys[pygame.K_LCTRL]) or (keys[pygame.K_k] and keys[pygame.K_LCTRL]):
            _ecsport = keys[pygame.K_k]
            _lenObj = len(objs)
            input_text = Terminal(pygame, mw, font, clock)
            try:
                with open(input_text+".txt", "r") as f:
                    lines = f.readlines()
                    if not _ecsport:
                        objs.clear()
                        objs_set.clear()
                        connections.clear()
                    target_objs.clear()
                    for line in lines:
                        parts = line.split()
                        if parts[0] == "Connection":
                            _, blockInputIndex, blockOutIndex, input_index, output_index = parts
                            if not _ecsport:
                                connections.append(Connection(objs[int(blockInputIndex)], objs[int(blockOutIndex)], int(input_index), int(output_index)))
                            else:
                                connections.append(Connection(objs[int(blockInputIndex)+_lenObj], objs[int(blockOutIndex)+_lenObj], int(input_index), int(output_index)))
                        else:
                            class_name, lx2, ly2, la, lsize = parts
                            cls = globals()[class_name]
                            new_b = cls(float(lx2), float(ly2), float(la), float(lsize))
                            _add_obj(new_b)
                            if _ecsport: target_objs.append(new_b)
                    _recalc_centre()
            except Exception as e:
                print("Error loading file:", e)
                mw.blit(font.render("Error loading file:"+str(e)+":(", True, (255,0,0), (0,0,0)), (0,0))
                pygame.display.update()
                pygame.time.wait(1000)
            size = mw.get_size()

        pygame.display.update()
        nextFrames = False
        _ms = clock.tick(255)

def _getfile():
    from sys import argv as sys_argv
    try:
        for i in sys_argv[1:]:
            try:
                with open(i, "r") as f:
                    lines = f.readlines()
                    objs.clear()
                    objs_set.clear()
                    connections.clear()
                    for line in lines:
                        parts = line.split()
                        if parts[0] == "Connection":
                            _, blockInputIndex, blockOutIndex, input_index, output_index = parts
                            connections.append(Connection(objs[int(blockInputIndex)], objs[int(blockOutIndex)], int(input_index), int(output_index)))
                        else:
                            class_name, lx2, ly2, la, lsize = parts
                            cls = globals()[class_name]
                            new_b = cls(float(lx2), float(ly2), float(la), float(lsize))
                            _add_obj(new_b)
                break
            except Exception as e:pass
    except:pass

if __name__ == "__main__":
    _getfile()
    main()
