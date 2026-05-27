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
        pygame.draw.line(mw, get_color(self.blockOut.out[self.NOut]), [
            (self.blockOut.get_out_pos()[self.NOut][0] + camera.x) * camera.zoom,
            (self.blockOut.get_out_pos()[self.NOut][1] + camera.y) * camera.zoom
        ], [
            (self.blockInput.get_input_pos()[self.NInput][0] + camera.x) * camera.zoom,
            (self.blockInput.get_input_pos()[self.NInput][1] + camera.y) * camera.zoom
        ])
    def update_connection_pos(self):
        if self.blockOut in objs:
            self.blockOut.update_connection_pos()
        if self.blockInput in objs:
            self.blockInput.update_connection_pos()
    def update_connection(self):
        if self.blockInput not in objs or self.blockOut not in objs:
            return
        if self.NInput < len(self.blockInput.input) and self.NOut < len(self.blockOut.out):
            self.blockInput.input[self.NInput] = self.blockOut.out[self.NOut]

mw = pygame.display.set_mode((100, 100), flags=20)
clock = pygame.time.Clock()
ClassListBlock={
    pygame.K_1:NOT,
    pygame.K_2:AND,
    pygame.K_3:OR,
    pygame.K_4:XOR,
    pygame.K_5:XOR_plus,
    pygame.K_6:Button,
    pygame.K_7:LED,
    pygame.K_8:Button_pulse,
    pygame.K_0:Buffer,
    pygame.K_EQUALS:PLUS,
}
NBlock=0
objs:list[Block] = [NOT(0, 0, 0)]#[NOT(10, 10, 0, camera), AND(10, -20, 0, camera), OR(10, -50, 0, camera), Test(-30, 10 , 0, camera), Block(30, 10, 0, camera), Block(0, 0, 0, 1)]
camera=Camera()
connections:list[Connection] = []
pending_connection = None
font= pygame.font.SysFont("Arial Black", 16)
pygame.display.set_caption("Logic3")
_logo = ""
for i in __file__.split("\\")[:-1]: _logo += i + "\\"
try:pygame.display.set_icon(pygame.image.load(_logo + "logic3Logo64x64.png"))
except:print("Icon not found :(")
textHint = "1-7 (0, + or =) - Blocks\nleft click to create\nwasd - move\nq and e - rotate90\nr and t - rotate1\nControl + C/V - copy/paste\nControl + S/L/K - save/load/ecsport\nf - move Block\nshift - select multiple\nright click - select closest\nright click on connection - delete connection\no - stop Frames\np - next Frame\nTAB - CLOLSE/OPEN HINT <--"

def cleanup_connections():
    global connections
    connections = [c for c in connections if c.blockInput in objs and c.blockOut in objs]

def main():
    global pending_connection, mw
    ClassBlock=Test
    selection=False
    selected_port=None
    target_objs:list[Block]=[]
    copy_objs:list[Block]=[]
    copy_connections:list[Connection]=[]
    stopFrames=nextFrames=True
    _f11=False

    size = mw.get_size()
    while 1:
        x=y=0
        for j in target_objs:
            x+=j.x
            y+=j.y
        try:
            x=x/len(target_objs)
            y=y/len(target_objs)
        except:pass

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.WINDOWRESIZED:
                size = mw.get_size()

            if event.type == pygame.KEYDOWN:
                #print(event.key)
                ClassBlock=ClassBlock if ClassListBlock.get(event.key) == None else ClassListBlock.get(event.key)

                if event.key == pygame.K_e:
                    for i in target_objs:
                        i.a-=90
                        i.x, i.y = ((i.x - x) * cos(radians(-90)) - (i.y - y) * sin(radians(-90))), \
                                ((i.x - x) * sin(radians(-90)) + (i.y - y) * cos(radians(-90)))
                        i.x, i.y = i.x+x, i.y+y

                if event.key == pygame.K_q:
                    for i in target_objs:
                        if i.a % 90 != 0:i.a=0
                        i.a+=90
                        i.x, i.y = ((i.x - x) * cos(radians(90)) - (i.y - y) * sin(radians(90))), \
                                ((i.x - x) * sin(radians(90)) + (i.y - y) * cos(radians(90)))
                        i.x, i.y = i.x+x, i.y+y

                if event.key == pygame.K_v and len(target_objs) != 0:
                    x=y=0
                    for i in copy_objs:
                        x += i.x
                        y += i.y
                    try:
                        x /= len(copy_objs)
                        y /= len(copy_objs)
                    except:pass

                    Mx, My=pygame.mouse.get_pos()
                    __=[]
                    for i in copy_objs:
                        _=copy(i)
                        __+=[_]
                        _.x = (Mx / camera.zoom - camera.x) + (_.x - x)
                        _.y = (My / camera.zoom - camera.y) + (_.y - y)
                        _.set_connection()
                        objs.append(_)
                        target_objs.append(_)

                    for c in copy_connections:
                        _=copy(c)
                        _.blockInput = __[copy_objs.index(c.blockInput)]
                        _.blockOut = __[copy_objs.index(c.blockOut)]
                        connections.append(_)

                if event.key == pygame.K_TAB:
                    global textHint
                    if textHint != "":textHint = ""
                    else:textHint = "1-7 (0, + or =) - Blocks\nleft click to create\nwasd - move\nq and e - rotate90\nr and t - rotate1\nControl + C/V - copy/paste\nControl + S/L/K - save/load/ecsport\nf - move Block\nshift - select multiple\nright click - select closest\nright click on connection - delete connection\no - stop Frames\np - next Frame\nTAB - clolse/open hint"

                if event.key == pygame.K_LSHIFT:
                    selection=True
                    startX, startY=pygame.mouse.get_pos()

                if event.key == pygame.K_o:stopFrames=not stopFrames
                if event.key == pygame.K_p:nextFrames=True

                if event.key == pygame.K_F11:
                    from pyautogui import size as screenSize
                    _f11=not _f11
                    if _f11:mw=pygame.display.set_mode(screenSize(), flags=pygame.FULLSCREEN)
                    else:mw=pygame.display.set_mode(screenSize(), flags=20)
                    size = mw.get_size()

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
                        for n, j in enumerate(i.get_out_pos()):
                            if j is not None:
                                dist = ((j[0] - world_mouse_x)**2 + (j[1] - world_mouse_y)**2)**0.5
                                if dist < min_dist:
                                    min_dist = dist
                                    selected_port = ("out", i, n)
                        for n, j in enumerate(i.get_input_pos()):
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
                            clicked_button.out[0] = {
                                0: 1,
                                1: -1,
                                -1: 0
                            }[clicked_button.out[0]]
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

                    for i in connections:
                        A=i.blockInput.get_input_pos()[i.NInput]
                        B=i.blockOut.get_out_pos()[i.NOut]
                        dx=A[0]-B[0]
                        dy=A[1]-B[1]
                        t=((world_mouse_x-A[0])*dx+(world_mouse_y-A[1])*dy) / (dx**2+dy**2)
                        t=max(-1,min(t,0))
                        px=A[0]+t*dx
                        py=A[1]+t*dy
                        pygame.draw.line(mw, [0, 0, 255] if (((world_mouse_x-px)**2+(world_mouse_y-py)**2)*.5)>1 else [255, 0, 255], [(world_mouse_x+camera.x)*camera.zoom, (world_mouse_y+camera.y)*camera.zoom], [(px+camera.x)*camera.zoom, (py+camera.y)*camera.zoom])
                        if (((world_mouse_x-px)**2+(world_mouse_y-py)**2)*.5)<1:
                            connections.remove(i)
                            break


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

        textBlock = font.render(f"{ClassBlock.__name__} {len(objs)} {'' if stopFrames else "stop"}", True, (255, 255, 255))
        mw.blit(textBlock, (0, size[1]-textBlock.get_height()))
        for i, line in enumerate(textHint.split("\n")):
            textHintLine = font.render(line, True, (255, 255, 255))
            mw.blit(textHintLine, (0, size[1]-textBlock.get_height()-(len(textHint.split("\n"))-i)*textHintLine.get_height()))

        if selection:
            endX, endY= pygame.mouse.get_pos()
            pygame.draw.lines(mw, [0, 0, 255], 1, [[startX, startY], [endX, startY], [endX, endY], [startX, endY]])

        cleanup_connections()
        for i in connections:i.draw(mw)
        for i in objs:i.draw(mw)
        if selected_port is not None:
            port_type, port_obj, port_index = selected_port
            if port_type == "out":
                port_pos = port_obj.get_out_pos()[port_index]
            else:
                port_pos = port_obj.get_input_pos()[port_index]
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_mouse_x = mouse_x / camera.zoom - camera.x
            world_mouse_y = mouse_y / camera.zoom - camera.y
            pygame.draw.line(mw, [255, 255, 255], [(port_pos[0] + camera.x) * camera.zoom, (port_pos[1] + camera.y) * camera.zoom], [mouse_x, mouse_y])

        if nextFrames or stopFrames:
            for i in connections:i.update_connection()
            for i in objs:i.update()

        for i in target_objs:
            i.draw(mw, color=[0, 0, 255])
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
            i.update_connection_pos()
        if keys[pygame.K_x]:
            target_objs=[]
            cleanup_connections()

        if keys[pygame.K_c] and keys[pygame.K_LCTRL]:
            copy_objs = copy(target_objs)
            copy_connections = [c for c in connections if c.blockInput in target_objs and c.blockOut in target_objs]

        if keys[pygame.K_s] and keys[pygame.K_LCTRL]:
            input_text = Terminal(pygame, mw, font, clock)
            try:
                with open(input_text+".txt", "w") as f:
                    for obj in objs:
                        f.write(f"{obj.__class__.__name__} {obj.x} {obj.y} {obj.a} {obj.size}\n")
                    for conn in connections:
                        f.write(f"Connection {objs.index(conn.blockInput)} {objs.index(conn.blockOut)} {conn.NInput} {conn.NOut}\n")
            except Exception as e:
                print("Error loading file:", e)
                mw.blit(font.render("Error loading file:"+str(e)+":(", True, (255, 0, 0), (0, 0, 0)), (0, 0))
                pygame.display.update()
                pygame.time.wait(1000)
            size = mw.get_size()

        if keys[pygame.K_l] and keys[pygame.K_LCTRL] or keys[pygame.K_k] and keys[pygame.K_LCTRL]:
            _ecsport=keys[pygame.K_k]# and keys[pygame.K_LCTRL]
            _lenObj=len(objs)
            input_text = Terminal(pygame, mw, font, clock)
            try:
                with open(input_text+".txt", "r") as f:
                    lines = f.readlines()
                    if not _ecsport:
                        objs.clear()
                        connections.clear()
                    target_objs.clear()
                    for line in lines:
                        parts = line.split()
                        if parts[0] == "Connection":
                            _, blockInputIndex, blockOutIndex, input_index, output_index = parts
                            if not _ecsport:connections.append(Connection(objs[int(blockInputIndex)], objs[int(blockOutIndex)], int(input_index), int(output_index)))
                            else:connections.append(Connection(objs[int(blockInputIndex)+_lenObj], objs[int(blockOutIndex)+_lenObj], int(input_index), int(output_index)))
                        else:
                            class_name, x, y, a, size = parts
                            cls = globals()[class_name]
                            objs.append(cls(float(x), float(y), float(a), float(size)))
                            if _ecsport:target_objs.append(objs[-1])
            except Exception as e:
                print("Error loading file:", e)
                mw.blit(font.render("Error loading file:"+str(e)+":(", True, (255, 0, 0), (0, 0, 0)), (0, 0))
                pygame.display.update()
                pygame.time.wait(1000)
            size = mw.get_size()

        pygame.display.update()
        nextFrames=False
        clock.tick(255)

if __name__ == "__main__":
    main()
