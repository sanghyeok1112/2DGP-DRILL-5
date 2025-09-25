from pico2d import *

open_canvas()
character = load_image('animation_sheet.png')
grass = load_image('TUK_GROUND.png')

action = (
    # Left Running 1-8
((0, 0, 100, 100), (100, 0, 100, 100), (200, 0, 100, 100), (300, 0, 100, 100),(400, 0, 100, 100), (500, 0, 100, 100), (600, 0, 100, 100), (700, 0, 100, 100),
    # Right Running 9 - 16
(0, 100, 100, 100), (100, 100, 100, 100), (200, 100, 100, 100), (300, 100, 100, 100), (400, 100, 100, 100), (500, 100, 100, 100), (600, 100, 100, 100), (700, 100, 100, 100),
    # Left Idle 17 - 24
(0, 200, 100, 100), (100, 200, 100, 100), (200, 200, 100, 100), (300, 200, 100, 100), (400, 200, 100, 100), (500, 200, 100, 100), (600, 200, 100, 100), (700, 200, 100, 100),
    # Right Idle 25 - 32
(0, 300, 100, 100), (100, 300, 100, 100), (200, 300, 100, 100), (300, 300, 100, 100), (400, 300, 100, 100), (500, 300, 100, 100), (600, 300, 100, 100), (700, 300, 100, 100))
)

def handle_events():
    global running
    global dir, last_dir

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
                dir += -1
            elif event.key == SDLK_LEFT:
                dir += 1

    pass

running = True
x = 800 // 2
frame = 0
dir = 0
last_dir = 1

while running:
    clear_canvas()
    grass.draw(400, 30)
    if dir < 0:
        character.clip_draw(*action[frame], x, 90)
        last_dir = -1
    elif dir > 0:
        character.clip_draw(*action[frame + 8], x, 90)
        last_dir = 1
    elif dir == 0:
        if last_dir == -1:
            character.clip_draw(*action[frame + 16], x, 90)
        elif last_dir == 1:
            character.clip_draw(*action[frame + 24], x, 90)

    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    x += dir * 5
    delay(0.05)

close_canvas()