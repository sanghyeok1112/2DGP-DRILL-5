from pico2d import *

canvas_width = 1280
canvas_height = 1024
open_canvas(canvas_width, canvas_height)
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
    global right_left_dir, top_down_dir, last_dir

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                right_left_dir = 1
            elif event.key == SDLK_LEFT:
                right_left_dir = -1
            elif event.key == SDLK_UP:
                top_down_dir = 1
            elif event.key == SDLK_DOWN:
                top_down_dir = -1
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT or event.key == SDLK_LEFT:
                right_left_dir = 0
            elif event.key == SDLK_UP or event.key == SDLK_DOWN:
                top_down_dir = 0
    pass


def is_touching_wall(x, y):
    if x < 50 or x > 1230:
        return True
    if y < 50 or y > 974:
        return True
    return False

running = True
x = 800 // 2
y = 400 // 2
frame = 0
right_left_dir = 0
top_down_dir = 0
last_dir = 1

while running:
    clear_canvas()
    grass.draw(640, 512)

    if right_left_dir != 0:
        next_x = x + right_left_dir * 10
        if is_touching_wall(next_x, y) == False:
            x = next_x

    if top_down_dir != 0:
        next_y = y + top_down_dir * 10
        if is_touching_wall(x, next_y) == False:
            y = next_y

    if right_left_dir < 0:
        character.clip_draw(*action[frame], x, y)
        last_dir = -1

    elif right_left_dir > 0:
        character.clip_draw(*action[frame + 8], x, y)
        last_dir = 1

    elif top_down_dir < 0:
        character.clip_draw(*action[frame], x, y)
        last_dir = -1

    elif top_down_dir > 0:
        character.clip_draw(*action[frame + 8], x, y)
        last_dir = 1

    elif right_left_dir == 0:
        if last_dir == -1:
            character.clip_draw(*action[frame + 16], x, y)
        elif last_dir == 1:
            character.clip_draw(*action[frame + 24], x, y)

    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()
#Drill #5 제출 - 2022182020 서상혁 - 캐릭터 상하좌우 이동 애니메이션(최대 3점)