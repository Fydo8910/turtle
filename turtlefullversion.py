import turtle as t
import math
import colorsys
import time

W, H = 1100, 1100
BG = "black"

UPDATE_EVERY = 2
SPEED_DELAY = 0.001

RAYS = 360
DISK_RAYS = 90
RING1_TEETH = 1900
RING2_TEETH = 1300
RING3_TEETH = 900

SPIRAL_STEPS = 11000
TAIL_STEPS = 5200

R1 = 380
AMP1 = 70
FREQ1 = 19
TOOTH1 = 34

R2 = 300
AMP2 = 55
FREQ2 = 15
TOOTH2 = 30

R3 = 235
AMP3 = 38
FREQ3 = 12
TOOTH3 = 26

S_DT = 0.053
S_SCALE = 0.22
T_DT = 0.082
T_SCALE = 0.18

RED = (1.0, 0.18, 0.18)
CYAN = (0.18, 1.0, 1.0)

GLITCH = True
GLITCH_SHIFT = 4.0

BTN_W, BTN_H = 210, 55
BTN_X, BTN_Y = -W // 2 + 30, H // 2 - 90

screen = t.Screen()
screen.setup(W, H)
screen.bgcolor(BG)
screen.title("ULTRA HYPNO PLUS — klikni RESTART | 1/2/3 | R | +/- | G | ESC")
screen.colormode(1.0)

pen = t.Turtle(visible=False)
pen.speed(0)
pen.penup()
pen.width(2)

arrow = t.Turtle(visible=True)
arrow.shape("classic")
arrow.color("white")
arrow.shapesize(1.1, 1.1, 1.0)
arrow.speed(0)
arrow.penup()

ui = t.Turtle(visible=False)
ui.speed(0)
ui.penup()
ui.pencolor("white")

btn = t.Turtle(visible=False)
btn.speed(0)
btn.penup()

screen.tracer(0, 0)

mode = 1
request_restart = False
drawing = False


def glitch_col(i):
    return RED if (i % 2 == 0) else CYAN


def heading_from(dx, dy):
    return math.degrees(math.atan2(dy, dx)) if (dx != 0 or dy != 0) else 0


def update_tick(i):
    if i % UPDATE_EVERY == 0:
        screen.update()
        if SPEED_DELAY > 0:
            time.sleep(SPEED_DELAY)


def clear_all():
    pen.clear()
    arrow.penup()
    arrow.goto(0, 0)
    arrow.setheading(0)
    screen.update()


def set_delay(delta):
    global SPEED_DELAY
    SPEED_DELAY = max(0.0, SPEED_DELAY + delta)
    draw_hud()


def toggle_glitch():
    global GLITCH
    GLITCH = not GLITCH
    draw_hud()


def draw_segment(x, y, i, w=2.0, hsv=None):
    pen.width(w)

    if hsv is None:
        pen.pencolor(*glitch_col(i))
        pen.goto(x, y)
        return

    rr, gg, bb = colorsys.hsv_to_rgb(hsv, 1.0, 1.0)
    if GLITCH and (i % 3 != 0):
        pen.pencolor(*CYAN)
        pen.goto(x + GLITCH_SHIFT, y)
        pen.pencolor(*RED)
        pen.goto(x - GLITCH_SHIFT, y)
        pen.pencolor(rr, gg, bb)
        pen.goto(x, y)
    else:
        pen.pencolor(rr, gg, bb)
        pen.goto(x, y)


def move_arrow(x, y, px, py):
    arrow.goto(x, y)
    arrow.setheading(heading_from(x - px, y - py))


def draw_button():
    btn.clear()
    btn.penup()
    btn.goto(BTN_X, BTN_Y)

    btn.fillcolor("#1c1c1c")
    btn.pencolor("#ffffff")
    btn.pensize(2)
    btn.begin_fill()
    btn.pendown()
    btn.goto(BTN_X + BTN_W, BTN_Y)
    btn.goto(BTN_X + BTN_W, BTN_Y - BTN_H)
    btn.goto(BTN_X, BTN_Y - BTN_H)
    btn.goto(BTN_X, BTN_Y)
    btn.end_fill()
    btn.penup()

    btn.goto(BTN_X + BTN_W / 2, BTN_Y - BTN_H / 2 - 10)
    btn.pencolor("white")
    btn.write("RESTART", align="center", font=("Consolas", 18, "bold"))


def draw_hud():
    ui.clear()
    ui.penup()

    status = f"MODE: {mode}   DELAY: {SPEED_DELAY:.3f}   GLITCH: {'ON' if GLITCH else 'OFF'}"
    legend = "Keys: 1/2/3 = mode | R = restart | +/- = speed | G = glitch | ESC = quit"
    symbols = "★ ✦ ✧  ⟡ ⟣ ⟢  ☄  ⚡  ☀  ❖  ⌁  ⌘"

    ui.goto(-W // 2 + 30, H // 2 - 40)
    ui.write(status, align="left", font=("Consolas", 14, "bold"))

    ui.goto(-W // 2 + 30, H // 2 - 65)
    ui.write(legend, align="left", font=("Consolas", 11, "normal"))

    ui.goto(-W // 2 + 30, H // 2 - 120)
    ui.write(symbols, align="left", font=("Consolas", 14, "normal"))

    screen.title("ULTRA HYPNO PLUS — klikni RESTART | 1/2/3 | R | +/- | G | ESC")
    screen.update()


def in_button(x, y):
    return (BTN_X <= x <= BTN_X + BTN_W) and (BTN_Y - BTN_H <= y <= BTN_Y)


def on_click(x, y):
    if in_button(x, y):
        restart()


def draw_outer_rays():
    pen.width(2)
    for i in range(RAYS):
        ang = i * 360.0 / RAYS
        pen.penup()
        pen.goto(0, 0)
        pen.setheading(ang)
        pen.pencolor(*glitch_col(i))
        pen.pendown()
        pen.forward(310)
        update_tick(i)


def draw_center_disk():
    pen.penup()
    pen.goto(0, -105)
    pen.pencolor((0.07, 0.07, 0.07))
    pen.fillcolor((0.07, 0.07, 0.07))
    pen.pendown()
    pen.begin_fill()
    pen.circle(105)
    pen.end_fill()
    pen.penup()

    for i in range(DISK_RAYS):
        ang = i * 360.0 / DISK_RAYS
        pen.penup()
        pen.goto(0, 0)
        pen.setheading(ang)
        pen.pendown()
        pen.pencolor(*glitch_col(i))
        pen.width(3 if i % 2 == 0 else 2)
        pen.forward(240)
        update_tick(i)


def draw_teeth_ring(R0, AMP, FREQ, TEETH, tooth_len, tooth_w, phase=0.0):
    for i in range(TEETH):
        a = phase + i * 2 * math.pi / TEETH
        rr = R0 + AMP * math.sin(FREQ * a)
        x = rr * math.cos(a)
        y = rr * math.sin(a)

        pen.penup()
        pen.goto(x, y)
        pen.setheading(math.degrees(a))
        pen.pencolor(*glitch_col(i))
        pen.width(tooth_w if (i % 3) else tooth_w + 1)
        pen.pendown()
        pen.forward(tooth_len)
        update_tick(i)


def spiral_point(i):
    if mode == 1:
        th = i * S_DT
        r = 0.55 * i
    elif mode == 2:
        th = i * (S_DT * 0.83)
        r = 10.0 * math.exp(0.00105 * i)
    else:
        th = i * (S_DT * 0.90)
        r = 18.0 * math.sqrt(i) + 55.0 * math.sin(i * 0.017)

    x = r * math.cos(th)
    y = r * math.sin(th)
    return x * S_SCALE, y * S_SCALE


def tail_point(i):
    th = i * T_DT + 1.2
    r = 0.42 * i + 70.0 * math.sin(i * 0.028)
    x = r * math.cos(th)
    y = r * math.sin(th)
    return x * T_SCALE * 0.16, y * T_SCALE * 0.16


def draw_main_spiral_with_arrow():
    x0, y0 = spiral_point(0)
    pen.penup()
    pen.goto(x0, y0)
    pen.pendown()
    arrow.penup()
    arrow.goto(x0, y0)
    arrow.setheading(0)

    px, py = x0, y0
    for i in range(1, SPIRAL_STEPS + 1):
        x, y = spiral_point(i)
        h = (i / SPIRAL_STEPS) % 1.0
        w = 1.4 + 2.0 * (0.5 + 0.5 * math.sin(i * 0.018))
        draw_segment(x, y, i, w=w, hsv=h)

        move_arrow(x, y, px, py)
        px, py = x, y
        update_tick(i)


def draw_tail_swirl():
    x0, y0 = tail_point(0)
    pen.penup()
    pen.goto(x0, y0)
    pen.pendown()
    for i in range(1, TAIL_STEPS + 1):
        x, y = tail_point(i)
        if i % 9 == 0:
            pen.pencolor(*glitch_col(i))
        else:
            h = (i / TAIL_STEPS + 0.35) % 1.0
            pen.pencolor(*colorsys.hsv_to_rgb(h, 1.0, 1.0))
        pen.width(1)
        pen.goto(x, y)
        update_tick(i)


def draw_all():
    global request_restart, drawing
    drawing = True
    request_restart = False

    clear_all()
    draw_hud()
    draw_button()

    draw_outer_rays()
    if request_restart:
        drawing = False
        return

    draw_teeth_ring(R1, AMP1, FREQ1, RING1_TEETH, TOOTH1, 3, phase=0.00)
    if request_restart:
        drawing = False
        return

    draw_teeth_ring(R2, AMP2, FREQ2, RING2_TEETH, TOOTH2, 3, phase=0.55)
    if request_restart:
        drawing = False
        return

    draw_teeth_ring(R3, AMP3, FREQ3, RING3_TEETH, TOOTH3, 2, phase=1.10)
    if request_restart:
        drawing = False
        return

    draw_center_disk()
    if request_restart:
        drawing = False
        return

    draw_main_spiral_with_arrow()
    if request_restart:
        drawing = False
        return

    draw_tail_swirl()
    drawing = False
    screen.update()


def set_mode(m):
    global mode, request_restart
    mode = m
    request_restart = True
    draw_hud()
    draw_all()


def restart():
    global request_restart
    request_restart = True
    draw_all()


def quit_app():
    t.bye()


screen.listen()
screen.onkey(lambda: set_mode(1), "1")
screen.onkey(lambda: set_mode(2), "2")
screen.onkey(lambda: set_mode(3), "3")
screen.onkey(restart, "r")
screen.onkey(restart, "R")
screen.onkey(lambda: set_delay(-0.001), "+")
screen.onkey(lambda: set_delay(-0.001), "=")
screen.onkey(lambda: set_delay(+0.001), "-")
screen.onkey(toggle_glitch, "g")
screen.onkey(toggle_glitch, "G")
screen.onkey(quit_app, "Escape")
screen.onscreenclick(on_click, 1)

draw_button()
draw_hud()
draw_all()
t.done()