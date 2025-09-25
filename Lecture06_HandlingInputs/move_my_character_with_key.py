from pico2d import *

open_canvas()
character = load_image('animation_sheet.png')
grass = load_image('TUK_GROUND.png')

sprite_width = 800
sprite_height = 400
x = 800 // 2
dir = 0
frame = 0

action = (
((0, 0, 100, 100), (100, 0, 100, 100), (200, 0, 100, 100), (300, 0, 100, 100),(400, 0, 100, 100), (500, 0, 100, 100), (600, 0, 100, 100), (700, 0, 100, 100),
(0, 100, 100, 100), (100, 100, 100, 100), (200, 100, 100, 100), (300, 100, 100, 100), (400, 100, 100, 100), (500, 100, 100, 100), (600, 100, 100, 100), (700, 100, 100, 100),
(0, 200, 100, 100), (100, 200, 100, 100), (200, 200, 100, 100), (300, 200, 100, 100), (400, 200, 100, 100), (500, 200, 100, 100), (600, 200, 100, 100), (700, 200, 100, 100),
(0, 300, 100, 100), (100, 300, 100, 100), (200, 300, 100, 100), (300, 300, 100, 100), (400, 300, 100, 100), (500, 300, 100, 100), (600, 300, 100, 100), (700, 300, 100, 100))
)

running = True
def handle_events():
    global running
    global dir

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir += 1
            elif event.key == SDLK_LEFT:
                dir -= 1
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir -= 1
            elif event.key == SDLK_LEFT:
                dir += 1
    pass



close_canvas()