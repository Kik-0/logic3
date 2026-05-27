class Singleton(object):
    _instances = {}

    def __new__ (cls, *args, **kwargs):
        if cls not in cls._instances:
            cls. _instances [cls] = super(Singleton, cls).__new__(cls, *args, **kwargs)
        return cls._instances[cls]

class Camera(Singleton):
    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.zoom = 1.0
        self.x = 0
        self.y = 0
        self._initialized = True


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


def Terminal(pygame, mw, font, clock, _format = ".txt") -> str:
    from os import listdir
    _=1
    input_text=_input_text=""
    for i in __file__.split("\\")[:-1]: input_text += i + "\\"
    print(input_text)
    text = font.render(">"+input_text+_format+" ", True, (255, 255, 255), (0, 0, 0))
    mw.blit(text, (0, 0))
    pygame.display.update()
    while _:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    _=0
                    break
                if event.key != pygame.K_BACKSPACE:
                    input_text += event.unicode
                else:
                    input_text = input_text[:-1]
                text = font.render(">"+input_text+_format+" ", True, (255, 255, 255), (0, 0, 0))
                mw.blit(text, (0, 0))
                try:
                    dir=listdir(input_text)
                except:
                    _input_text=""
                    for i in input_text.split("\\")[:-1]: _input_text += i + "\\"
                    try:dir=listdir(_input_text)
                    except:dir=[]
                n=1
                for i in dir:
                    if input_text in _input_text+i:
                        text = font.render(" "+_input_text+i+" ", True, (255, 255, 255), (0, 0, 0))
                        if text.get_height() * n+1 >= mw.get_height():break
                        mw.blit(text, (0, text.get_height() * n))
                        n+=1
                        del dir[dir.index(i)]
                for i in dir:
                    text = font.render(" "+_input_text+i+" ", True, (255, 255, 255), (0, 0, 0))
                    if text.get_height() * n+1 >= mw.get_height():break
                    mw.blit(text, (0, text.get_height() * n))
                    n+=1
                mw.blit(font.render("="*10, True, (255, 255, 255), (0, 0, 0)), (0, text.get_height() * n))
                pygame.display.update()
                mw.fill((0, 0, 0), (0, 0, mw.get_width(), text.get_height() * n+text.get_height()))
        clock.tick(255)
    return input_text

if __name__ == "__main__":
    a = Camera()
    b = Camera()
    print(a, b, a is b)
    a.zoom = 2.0
    print(a.__dict__, b.__dict__)
    Camera()
    print(a.__dict__, b.__dict__)
