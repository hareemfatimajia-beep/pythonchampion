import subprocess
import sys
import math
import time

# Auto-install pygame and PyOpenGL if missing
for pkg in ["pygame", "PyOpenGL"]:
    try:
        __import__("OpenGL" if pkg == "PyOpenGL" else pkg)
    except ImportError:
        print(f"Installing {pkg} for VS Code...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# --- INITIALIZE PYGAME & OPENGL ---
pygame.init()
WIDTH, HEIGHT = 1100, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
pygame.display.set_caption("3D Roblox Obby - Pure Python + OpenGL (No Ursina)")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22, bold=True)
big_font = pygame.font.SysFont("Arial", 48, bold=True)

# OpenGL 3D Perspective Setup
glEnable(GL_DEPTH_TEST)
glClearColor(0.53, 0.81, 0.92, 1.0)  # Roblox Sky Blue

# --- 3D CUBE RENDERER ---
CUBE_VERTICES = [
    (-0.5, -0.5, -0.5), (0.5, -0.5, -0.5), (0.5, 0.5, -0.5), (-0.5, 0.5, -0.5),
    (-0.5, -0.5,  0.5), (0.5, -0.5,  0.5), (0.5, 0.5,  0.5), (-0.5, 0.5,  0.5)
]

CUBE_FACES = [
    ((0, 1, 2, 3), 0.85),  # Back
    ((4, 5, 6, 7), 0.95),  # Front
    ((0, 4, 7, 3), 0.75),  # Left
    ((1, 5, 6, 2), 0.80),  # Right
    ((3, 2, 6, 7), 1.00),  # Top (brightest)
    ((0, 1, 5, 4), 0.60),  # Bottom (darkest)
]

CUBE_EDGES = [
    (0,1), (1,2), (2,3), (3,0),
    (4,5), (5,6), (6,7), (7,4),
    (0,4), (1,5), (2,6), (3,7)
]

def draw_box(x, y, z, w, h, d, color, rot_y=0, outline=True):
    glPushMatrix()
    glTranslatef(x, y, z)
    if rot_y != 0:
        glRotatef(rot_y, 0, 1, 0)
    glScalef(w, h, d)

    glBegin(GL_QUADS)
    for face, shade in CUBE_FACES:
        glColor3f(color[0] * shade, color[1] * shade, color[2] * shade)
        for idx in face:
            glVertex3fv(CUBE_VERTICES[idx])
    glEnd()

    if outline:
        glColor3f(0.1, 0.1, 0.1)
        glLineWidth(1.5)
        glBegin(GL_LINES)
        for edge in CUBE_EDGES:
            for idx in edge:
                glVertex3fv(CUBE_VERTICES[idx])
        glEnd()

    glPopMatrix()

# --- GAME OBJECTS ---
class Block:
    def __init__(self, x, y, z, w, h, d, color, btype="normal", move_range=0, move_speed=2.0, offset=0):
        self.start_x = x
        self.x, self.y, self.z = x, y, z
        self.w, self.h, self.d = w, h, d
        self.color = color
        self.btype = btype  # normal, lava, checkpoint, mover, finish
        self.move_range = move_range
        self.move_speed = move_speed
        self.offset = offset
        self.delta_x = 0

    def update(self, t):
        if self.btype == "mover":
            old_x = self.x
            self.x = self.start_x + math.sin(t * self.move_speed + self.offset) * self.move_range
            self.delta_x = self.x - old_x

    def draw(self):
        draw_box(self.x, self.y, self.z, self.w, self.h, self.d, self.color)

class Spinner:
    def __init__(self, x, y, z, length, speed=110):
        self.x, self.y, self.z = x, y, z
        self.length = length
        self.speed = speed
        self.angle = 0

    def update(self, dt):
        self.angle = (self.angle + self.speed * dt) % 360

    def draw(self):
        draw_box(self.x, self.y, self.z, 0.8, 1.4, 0.8, (0.3, 0.3, 0.3))
        draw_box(self.x, self.y + 0.2, self.z, self.length, 0.45, 0.45, (0.95, 0.1, 0.1), rot_y=self.angle)

    def check_hit(self, px, py, pz, pw, ph, pd):
        # Transform player pos into spinner's local rotated space
        rad = math.radians(-self.angle)
        dx = px - self.x
        dz = pz - self.z
        local_x = dx * math.cos(rad) - dz * math.sin(rad)
        local_z = dx * math.sin(rad) + dz * math.cos(rad)

        hit_x = abs(local_x) < (self.length / 2 + pw / 2)
        hit_y = abs((py + ph / 2) - (self.y + 0.2)) < (0.225 + ph / 2)
        hit_z = abs(local_z) < (0.225 + pd / 2)
        return hit_x and hit_y and hit_z

class Coin:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z
        self.angle = 0
        self.collected = False

    def update(self, dt):
        self.angle = (self.angle + 140 * dt) % 360

    def draw(self):
        if not self.collected:
            draw_box(self.x, self.y, self.z, 0.6, 0.6, 0.15, (1.0, 0.84, 0.0), rot_y=self.angle)

# --- BUILD OBBY COURSE ---
blocks = [
    # Spawn Pad
    Block(0, 0, 0, 7, 1, 7, (0.2, 0.8, 0.2), "normal"),

    # Stage 1: Stepping Stones over Lava
    Block(0, -1, -14, 14, 0.5, 20, (1.0, 0.3, 0.0), "lava"),
    Block(0, 0.5, -7, 3, 0.8, 3, (0.9, 0.9, 0.9), "normal"),
    Block(-2.5, 1.0, -12, 2.6, 0.8, 2.6, (0.9, 0.9, 0.9), "normal"),
    Block(2.5, 1.5, -17, 2.6, 0.8, 2.6, (0.9, 0.9, 0.9), "normal"),
    Block(0, 2.0, -22, 3, 0.8, 3, (0.9, 0.9, 0.9), "normal"),

    # Checkpoint 1
    Block(0, 2.2, -28, 6, 0.8, 6, (0.0, 0.9, 0.9), "checkpoint"),

    # Stage 2: Spinning Kill-Brick Bridge
    Block(0, 2.2, -43, 6.5, 0.8, 22, (0.75, 0.75, 0.75), "normal"),

    # Checkpoint 2
    Block(0, 2.2, -58, 6, 0.8, 6, (0.0, 0.9, 0.9), "checkpoint"),

    # Stage 3: Moving Platforms
    Block(0, 2.6, -66, 3.5, 0.7, 3.5, (0.2, 0.6, 1.0), "mover", move_range=4.2, move_speed=2.2, offset=0),
    Block(0, 3.1, -74, 3.5, 0.7, 3.5, (0.2, 0.6, 1.0), "mover", move_range=4.2, move_speed=2.2, offset=2.1),
    Block(0, 3.6, -82, 3.5, 0.7, 3.5, (0.2, 0.6, 1.0), "mover", move_range=4.2, move_speed=2.2, offset=4.2),

    # Checkpoint 3
    Block(0, 4.0, -90, 6, 0.8, 6, (0.0, 0.9, 0.9), "checkpoint"),

    # Stage 4: Lava Hurdle Gauntlet
    Block(0, 4.0, -106, 5.5, 0.8, 24, (0.35, 0.35, 0.4), "normal"),
    Block(-1.4, 4.55, -99, 2.6, 0.35, 1.2, (1.0, 0.3, 0.0), "lava"),
    Block(1.4, 4.55, -105, 2.6, 0.35, 1.2, (1.0, 0.3, 0.0), "lava"),
    Block(0, 4.55, -112, 5.3, 0.35, 1.2, (1.0, 0.3, 0.0), "lava"),

    # Finish Line
    Block(0, 4.5, -124, 9, 1.0, 9, (1.0, 0.84, 0.0), "finish"),
]

spinners = [
    Spinner(0, 3.0, -38, length=7.5, speed=115),
    Spinner(0, 3.0, -48, length=7.5, speed=-135),
    Spinner(0, 4.8, -108, length=6.5, speed=150),
]

coins = [
    Coin(0, 1.5, -2),
    Coin(-2.5, 2.2, -12),
    Coin(0, 3.5, -43),
    Coin(0, 4.2, -74),
    Coin(0, 5.8, -112),
]

# --- PLAYER STATE ---
spawn_pos = [0.0, 2.0, 0.0]
px, py, pz = spawn_pos[0], spawn_pos[1], spawn_pos[2]
pw, ph, pd = 0.8, 2.0, 0.8
vel_y = 0.0
grounded = False
player_yaw = 180.0
cam_yaw = 0.0
cam_pitch = 18.0
walk_cycle = 0.0

score = 0
deaths = 0
won = False
start_time = time.time()

pygame.mouse.set_visible(False)
pygame.event.set_grab(True)
mouse_locked = True

# --- COLLISION CHECK ---
def aabb_overlap(ax, ay, az, aw, ah, ad, bx, by, bz, bw, bh, bd):
    return (abs(ax - bx) * 2 < (aw + bw)) and \
           (abs(ay - by) * 2 < (ah + bh)) and \
           (abs(az - bz) * 2 < (ad + bd))

def respawn():
    global px, py, pz, vel_y, deaths
    deaths += 1
    px, py, pz = spawn_pos[0], spawn_pos[1], spawn_pos[2]
    vel_y = 0.0

# --- DRAW BLOCKY ROBLOX AVATAR ---
def draw_avatar(x, y, z, yaw, walk_t, moving):
    glPushMatrix()
    glTranslatef(x, y, z)
    glRotatef(yaw, 0, 1, 0)

    swing = math.sin(walk_t * 12) * 32 if moving else 0

    # Legs (Green)
    for side in (-0.22, 0.22):
        glPushMatrix()
        glTranslatef(side, 0.85, 0)
        glRotatef(swing if side < 0 else -swing, 1, 0, 0)
        draw_box(0, -0.42, 0, 0.38, 0.85, 0.38, (0.1, 0.7, 0.1))
        glPopMatrix()

    # Torso (Blue)
    draw_box(0, 1.35, 0, 0.85, 0.95, 0.45, (0.1, 0.4, 0.9))

    # Arms (Yellow)
    for side in (-0.63, 0.63):
        glPushMatrix()
        glTranslatef(side, 1.75, 0)
        glRotatef(-swing if side < 0 else swing, 1, 0, 0)
        draw_box(0, -0.42, 0, 0.35, 0.9, 0.35, (1.0, 0.85, 0.1))
        glPopMatrix()

    # Head (Yellow) + Eyes
    draw_box(0, 2.15, 0, 0.55, 0.55, 0.55, (1.0, 0.85, 0.1))
    draw_box(-0.12, 2.20, 0.28, 0.08, 0.08, 0.02, (0.05, 0.05, 0.05), outline=False)
    draw_box(0.12, 2.20, 0.28, 0.08, 0.08, 0.02, (0.05, 0.05, 0.05), outline=False)

    glPopMatrix()

# --- RENDER 2D HUD OVERLAY IN OPENGL ---
def draw_hud(elapsed):
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, HEIGHT, 0, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glDisable(GL_DEPTH_TEST)

    lines = [
        f"Coins: {score}/{len(coins)}",
        f"Falls: {deaths}",
        f"Time: {elapsed:.1f}s",
        "WASD: Move | Space: Jump | Mouse: Camera | ESC: Toggle Mouse"
    ]
    for i, text in enumerate(lines):
        y_pos = 15 + i * 28 if i < 3 else HEIGHT - 35
        surf = font.render(text, True, (255, 255, 255))
        data = pygame.image.tostring(surf, "RGBA", True)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glRasterPos2f(15, y_pos + surf.get_height())
        glDrawPixels(surf.get_width(), surf.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, data)
        glDisable(GL_BLEND)

    if won:
        win_surf = big_font.render("OBBY COMPLETED! Press R to Restart", True, (255, 225, 0))
        win_data = pygame.image.tostring(win_surf, "RGBA", True)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glRasterPos2f(WIDTH // 2 - win_surf.get_width() // 2, HEIGHT // 2)
        glDrawPixels(win_surf.get_width(), win_surf.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, win_data)
        glDisable(GL_BLEND)

    glEnable(GL_DEPTH_TEST)
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

# --- MAIN GAME LOOP ---
running = True
while running:
    dt = min(clock.tick(60) / 1000.0, 0.05)
    now = time.time()
    elapsed = now - start_time if not won else final_time

    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        elif event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                mouse_locked = not mouse_locked
                pygame.mouse.set_visible(not mouse_locked)
                pygame.event.set_grab(mouse_locked)
            elif event.key == K_SPACE and grounded and not won:
                vel_y = 11.5
                grounded = False
            elif event.key == K_r and won:
                # Reset game
                spawn_pos = [0.0, 2.0, 0.0]
                px, py, pz = spawn_pos[:]
                score, deaths, won = 0, 0, False
                start_time = time.time()
                for c in coins: c.collected = False
                for b in blocks:
                    if b.btype == "checkpoint": b.color = (0.0, 0.9, 0.9)
        elif event.type == MOUSEMOTION and mouse_locked:
            mx, my = event.rel
            cam_yaw -= mx * 0.25
            cam_pitch = max(-15, min(65, cam_pitch + my * 0.2))

    # Update Moving Platforms & Spinners
    for b in blocks:
        b.update(now)
    for s in spinners:
        s.update(dt)
    for c in coins:
        c.update(dt)

    # Player Movement Relative to Camera
    keys = pygame.key.get_pressed()
    move_x, move_z = 0.0, 0.0
    rad = math.radians(cam_yaw)
    forward_x, forward_z = -math.sin(rad), -math.cos(rad)
    right_x, right_z = math.cos(rad), -math.sin(rad)

    if not won:
        if keys[K_w]:
            move_x += forward_x; move_z += forward_z
        if keys[K_s]:
            move_x -= forward_x; move_z -= forward_z
        if keys[K_d]:
            move_x += right_x; move_z += right_z
        if keys[K_a]:
            move_x -= right_x; move_z -= right_z

    length = math.hypot(move_x, move_z)
    is_moving = length > 0
    if is_moving:
        move_x /= length
        move_z /= length
        player_yaw = math.degrees(math.atan2(move_x, move_z))
        walk_cycle += dt

    speed = 8.5
    # Horizontal X Move & Collision
    px += move_x * speed * dt
    for b in blocks:
        if aabb_overlap(px, py + ph/2, pz, pw, ph, pd, b.x, b.y, b.z, b.w, b.h, b.d):
            if b.btype == "lava":
                respawn()
            elif b.btype == "normal" or b.btype == "mover":
                if move_x > 0: px = b.x - b.w/2 - pw/2
                elif move_x < 0: px = b.x + b.w/2 + pw/2

    # Horizontal Z Move & Collision
    pz += move_z * speed * dt
    for b in blocks:
        if aabb_overlap(px, py + ph/2, pz, pw, ph, pd, b.x, b.y, b.z, b.w, b.h, b.d):
            if b.btype == "lava":
                respawn()
            elif b.btype == "normal" or b.btype == "mover":
                if move_z > 0: pz = b.z - b.d/2 - pd/2
                elif move_z < 0: pz = b.z + b.d/2 + pd/2

    # Gravity & Vertical Y Move
    vel_y -= 28.0 * dt
    py += vel_y * dt
    grounded = False

    for b in blocks:
        if aabb_overlap(px, py + ph/2, pz, pw, ph, pd, b.x, b.y, b.z, b.w, b.h, b.d):
            if b.btype == "lava":
                respawn()
                break
            elif b.btype == "checkpoint":
                if spawn_pos != [b.x, b.y + b.h/2 + 0.5, b.z]:
                    spawn_pos = [b.x, b.y + b.h/2 + 0.5, b.z]
                    b.color = (0.2, 1.0, 0.2)
            elif b.btype == "finish" and not won:
                won = True
                final_time = now - start_time

            if vel_y <= 0:
                py = b.y + b.h / 2
                vel_y = 0
                grounded = True
                if b.btype == "mover":
                    px += b.delta_x
            elif vel_y > 0:
                py = b.y - b.h / 2 - ph
                vel_y = 0

    # Check Spinners & Coins & Void
    for s in spinners:
        if s.check_hit(px, py, pz, pw, ph, pd):
            respawn()

    for c in coins:
        if not c.collected and math.dist((px, py + 1, pz), (c.x, c.y, c.z)) < 1.3:
            c.collected = True
            score += 1

    if py < -12:
        respawn()

    # --- RENDER 3D SCENE ---
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, WIDTH / HEIGHT, 0.1, 250.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Orbiting Third-Person Camera
    cam_dist = 8.5
    rad_yaw = math.radians(cam_yaw)
    rad_pitch = math.radians(cam_pitch)
    cam_x = px + cam_dist * math.sin(rad_yaw) * math.cos(rad_pitch)
    cam_y = py + 1.8 + cam_dist * math.sin(rad_pitch)
    cam_z = pz + cam_dist * math.cos(rad_yaw) * math.cos(rad_pitch)

    gluLookAt(cam_x, cam_y, cam_z, px, py + 1.3, pz, 0, 1, 0)

    for b in blocks:
        b.draw()
    for s in spinners:
        s.draw()
    for c in coins:
        c.draw()

    draw_avatar(px, py, pz, player_yaw, walk_cycle, is_moving)
    draw_hud(elapsed)

    pygame.display.flip()

pygame.quit()
