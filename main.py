import asyncio
import pygame
import random
import math
import copy

pygame.init()

WIDTH = 1300
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Soft Body Physics")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 50)
running = True

alpha = 5000
text = font.render("hello", True, (255, 255, 255)).convert_alpha()
text.set_alpha(alpha)

cam_x = 0
cam_y = 0
game_width = WIDTH
game_height = HEIGHT
gravity = 0.2
sim_speed = 3
particle_r = 10
drag_power = 0.25
sense_dist = 25
point_inr = -1
speed_cap = 100
shapes = []
polygon_inrange = -1
scenes = []
substeps = 8
collision_passes = 4
collision_dist = 5
adding_poly = 0
poly_points = []
cam_speed = 20
colors = [(155,155,155),(255,80,80),(80,180,255),(100,255,120),(255,220,70),(200,100,255)]
color_id = 0

class point:

    def __init__(self, x, y, fric, color, mass, elast, locked):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.fric = fric
        self.color = color
        self.mass = mass
        self.elasticity = elast
        self.locked = locked
        self.rotation = 0
        self.springs = []

    def draw(self, id, poly):
        global cam_x, cam_y, point_inr, polygon_inrange
        if id == point_inr and poly == polygon_inrange:
            pygame.draw.circle(screen, (255,255,255), (round(self.x + cam_x + (WIDTH / 2)),round((- self.y) + cam_y + (HEIGHT / 2))), particle_r+2)
        pygame.draw.circle(screen, self.color, (round(self.x + cam_x + (WIDTH / 2)),round((- self.y) + cam_y + (HEIGHT / 2))), particle_r)

    def bounce(self):
        if not -(game_width / 2 - particle_r) < self.x < (game_width / 2 - particle_r):
            self.x = (abs(self.x) / self.x) * (game_width / 2 - particle_r)
            self.vx *= -1 * self.elasticity
        if not -(game_height / 2 - particle_r) < self.y < (game_height / 2 - particle_r):
            self.y = (abs(self.y) / self.y) * (game_height / 2 - particle_r)
            self.vy *= -1 * self.elasticity

    def apply_velocity(self):
        if not self.locked == 1:
            self.vx *= (1 - self.fric) ** sim_speed
            self.vy *= (1 - self.fric) ** sim_speed
            cspeed = self.vx ** 2 + self.vy ** 2
            if cspeed > speed_cap ** 2:
                self.vx *= speed_cap / math.sqrt(cspeed)
                self.vy *= speed_cap / math.sqrt(cspeed)
            self.x += self.vx * sim_speed
            self.y += self.vy * sim_speed
            self.bounce()
            self.vy -= gravity * sim_speed
            self.x += random.uniform(-0.01, 0.01)
            self.y += random.uniform(-0.01, 0.01)
        else:
            self.vx = 0
            self.vy = 0

    def drag_point(self):
        if self.locked != 1:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_x = mouse_x - cam_x - WIDTH/2
            world_y = -(mouse_y - cam_y - HEIGHT/2)
            dx = world_x - self.x
            dy = world_y - self.y
            self.vx += dx * drag_power
            self.vy += dy * drag_power
        else:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            world_x = mouse_x - cam_x - WIDTH/2
            world_y = -(mouse_y - cam_y - HEIGHT/2)
            self.x = world_x
            self.y = world_y

    def in_range(self, id):
        global point_inr, sense_dist
        mouse_x, mouse_y = pygame.mouse.get_pos()
        world_x = mouse_x - cam_x - WIDTH/2
        world_y = -(mouse_y - cam_y - HEIGHT/2)
        dist = (world_x-self.x)**2 + (world_y-self.y)**2
        return dist**0.5

    def lock(self):
        if self.locked == 1:
            self.locked = 0
        else:
            self.locked = 1

    def calculate_rotation(self):
        sx = 0
        sy = 0

        for s in self.springs:
            if s.start is self:
                angle = math.atan2(s.end.y-self.y, s.end.x-self.x)
                target = s.tangle
            else:
                angle = math.atan2(s.start.y-self.y, s.start.x-self.x)
                target = s.tangle + math.pi

            difference = (angle-target+math.pi) % (2*math.pi) - math.pi
            sx += math.cos(difference)
            sy += math.sin(difference)

        if self.springs:
            self.rotation = math.atan2(sy, sx)

class spring:
    def __init__(self, start, end, stiffness, dampening, target_lenght):
        self.start = start
        self.end = end
        self.stiff = stiffness
        self.damp = dampening
        self.tlenght = target_lenght
        self.tangle = math.atan2(end.y-start.y, end.x-start.x)
        self.start.springs.append(self)
        self.end.springs.append(self)
        self.rot_stiff = stiffness * 0.1

    def draw(self):
        pygame.draw.line(screen, (255,255,255), (self.start.x+cam_x+(WIDTH/2),-self.start.y+cam_y+(HEIGHT/2)), (self.end.x+cam_x+(WIDTH/2),-self.end.y+cam_y+(HEIGHT/2)), 3)

    def calculate(self):
        dx = self.end.x-self.start.x
        dy = self.end.y-self.start.y
        dist = math.sqrt(dx*dx+dy*dy)

        if dist == 0:
            return

        nx = dx/dist
        ny = dy/dist

        relative_velocity = (self.end.vx-self.start.vx)*nx + (self.end.vy-self.start.vy)*ny

        force = (dist-self.tlenght)*self.stiff + relative_velocity*self.damp

        fx = nx*force
        fy = ny*force

        if not self.start.locked:
            self.start.vx += fx/self.start.mass*sim_speed
            self.start.vy += fy/self.start.mass*sim_speed

        if not self.end.locked:
            self.end.vx -= fx/self.end.mass*sim_speed
            self.end.vy -= fy/self.end.mass*sim_speed

class shape:
    def __init__(self, type, op1, op2, x, y):
        self.lines = []
        self.points = []
        self.outside_points = []
        self.outside_lines = []

        if type == 1:
            for i in range(op1):
                p = point(random.randint(round(-game_width/2)+x, round(game_width/2)+x), y, 0.02, (155,155,155), 1, 0.7, 0)
                self.points.append(p)
                for i2 in range(len(self.points)-1):
                    self.lines.append(spring(p, self.points[i2], 0.4, 0.05, 100))

        elif type == 3:
            self.points = [point(px,py,0.02,(155,155,155),1,0.7,0) for px,py in op1]
            for i in range(len(self.points)):
                self.lines.append(spring(self.points[i],self.points[(i+1)%len(self.points)],0.4,0.05,math.sqrt((self.points[i].x-self.points[(i+1)%len(self.points)].x)**2+(self.points[i].y-self.points[(i+1)%len(self.points)].y)**2)))
            self.outside_points = self.points
            self.outside_lines = [(self.points[i],self.points[(i+1)%len(self.points)]) for i in range(len(self.points))]

        elif type == 2:
            dif = 25
            for i in range(op1):
                for i2 in range(op2):
                    self.points.append(point((i*dif)-((op1-1)*(dif/2))+x, i2*dif-((op2-1)*(dif/2))+y, 0.02, (155,155,155), 1, 0, 0))

            for id, i in enumerate(self.points):
                for i2 in self.points[id+1:]:
                    dist = (i.x-i2.x)**2 + (i.y-i2.y)**2
                    if dist <= (2*dif-1)**2:
                        self.lines.append(spring(i, i2, 0.25, 0.05, dist**0.5))

            outside_ids = set()

            for i in range(op1-1):
                a = i*op2
                b = (i+1)*op2
                self.outside_lines.append((self.points[a],self.points[b]))
                outside_ids.add(a)
                outside_ids.add(b)

                a = i*op2+op2-1
                b = (i+1)*op2+op2-1
                self.outside_lines.append((self.points[a],self.points[b]))
                outside_ids.add(a)
                outside_ids.add(b)

            for i in range(op2-1):
                a = i
                b = i+1
                self.outside_lines.append((self.points[a],self.points[b]))
                outside_ids.add(a)
                outside_ids.add(b)

                a = (op1-1)*op2+i
                b = (op1-1)*op2+i+1
                self.outside_lines.append((self.points[a],self.points[b]))
                outside_ids.add(a)
                outside_ids.add(b)

            self.outside_points = [self.points[i] for i in outside_ids]

    def draw_self(self, sid):
        global point_inr, polygon_inrange
        for i in self.lines:
            i.draw()
        for id, i in enumerate(self.points):
            i.draw(id, sid)
        if point_inr != -1 and polygon_inrange == sid:
            self.points[point_inr].draw(point_inr, sid)

    def calc(self):
        for i in self.points:
            i.calculate_rotation()
        for i in self.lines:
            i.calculate()
        for i in self.points:
            i.apply_velocity()

    def inrange(self, sid):
        global point_inr, polygon_inrange
        dists = []
        for i in self.points:
            dists.append(i.in_range(sid))
        if self.points == []:
            return
        mindist = min(dists)
        if mindist <= sense_dist:
            polygon_inrange = sid
            point_inr = dists.index(mindist)

    def lockpoint(self, point):
        self.points[point].lock()

    def delete_point(self):
        global point_inr
        p = self.points[point_inr]

        for id in range(len(self.lines)-1,-1,-1):
            if self.lines[id].start is p or self.lines[id].end is p:
                self.lines.pop(id)

        self.outside_points = [i for i in self.outside_points if i is not p]
        self.outside_lines = [i for i in self.outside_lines if i[0] is not p and i[1] is not p]

        self.points.pop(point_inr)
        point_inr = -1

def collide_point_line(p, a, b):
    if p.locked:
        return

    dx = b.x-a.x
    dy = b.y-a.y
    length = dx*dx+dy*dy

    if length == 0:
        return

    t = ((p.x-a.x)*dx+(p.y-a.y)*dy)/length
    t = max(0,min(1,t))

    closest_x = a.x+t*dx
    closest_y = a.y+t*dy

    px = p.x-closest_x
    py = p.y-closest_y
    dist = math.sqrt(px*px+py*py)

    if dist < collision_dist:
        if dist == 0:
            nx = -dy/math.sqrt(length)
            ny = dx/math.sqrt(length)
            if p.vx*nx+p.vy*ny > 0:
                nx = -nx
                ny = -ny
        else:
            nx = px/dist
            ny = py/dist

        overlap = collision_dist-dist

        p.x += nx*overlap
        p.y += ny*overlap

        velocity = p.vx*nx+p.vy*ny

        if velocity < 0:
            p.vx -= velocity*nx
            p.vy -= velocity*ny

def collide_all():
    for i in range(len(shapes)):
        for i2 in range(i+1,len(shapes)):
            s1 = shapes[i]
            s2 = shapes[i2]

            for p in s1.outside_points:
                for line in s2.outside_lines:
                    collide_point_line(p,line[0],line[1])

            for p in s2.outside_points:
                for line in s1.outside_lines:
                    collide_point_line(p,line[0],line[1])

scenes = [[shape(2,15,5,-300,0)]]

def draw_polygon(points):
    if len(points) < 3:
        return
    shapes.append(shape(3,points,0,0,0))

def draw_all():
    global shapes
    for id, i in enumerate(shapes):
        i.draw_self(id)

def all_inrange():
    global point_inr, polygon_inrange
    point_inr = -1
    polygon_inrange = -1
    for id, i in enumerate(shapes):
        i.inrange(id)

def calc_all():
    global shapes
    for i in shapes:
        i.calc()

def draw_add():
    for i in range(15):
        for i2 in range(5):
            pygame.draw.circle(screen, (255,255,255), (round(mouse),round((- self.y) + cam_y + (HEIGHT / 2))), particle_r)
def lock_point():
    shapes[polygon_inrange].lockpoint(point_inr)

shapes = copy.deepcopy(scenes[0])

async def main():
    global running, dt, polygon_inrange, sim_speed, alpha, text, adding_poly

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    cam_x += cam_speed
                if event.key == pygame.K_RIGHT:
                    cam_x -= cam_speed
                if event.key == pygame.K_UP:
                    cam_y += cam_speed
                if event.key == pygame.K_DOWN:
                    cam_y -= cam_speed
                if event.key == pygame.K_c:
                    if polygon_inrange != -1:
                        color_id = (color_id+1)%len(colors)
                        for p in shapes[polygon_inrange].points:
                            p.color = colors[color_id]
                if event.key == pygame.K_RETURN and adding_poly == 1:
                    if len(poly_points) >= 3:
                        draw_polygon(poly_points)
                        text = font.render("Polygon Added", True, (255,255,255)).convert_alpha()
                    else:
                        text = font.render("Need 3 Points", True, (255,255,255)).convert_alpha()
                    adding_poly = 0
                    poly_points = []
                    alpha = 500
                if event.key == pygame.K_ESCAPE and adding_poly == 1:
                    adding_poly = 0
                    poly_points = []
                    alpha = 500
                    text = font.render("Polygon Cancelled", True, (255,255,255)).convert_alpha()
                if event.key == pygame.K_l and pygame.mouse.get_pressed()[0]:
                    if point_inr == -1:
                        all_inrange()
                    if point_inr != -1:
                        lock_point()

                if event.key == pygame.K_BACKSPACE and pygame.mouse.get_pressed()[0]:
                    if polygon_inrange != -1 and point_inr != -1:
                        shapes[polygon_inrange].delete_point()

                if event.key == pygame.K_a:
                    alpha = 500
                    adding_poly = 1
                    poly_points = []
                    text = font.render("Click points then press ENTER", True, (255,255,255)).convert_alpha()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if adding_poly == 1:
                        mx,my = pygame.mouse.get_pos()
                        poly_points.append((mx-cam_x-WIDTH/2,-(my-cam_y-HEIGHT/2)))
                    else:
                        all_inrange()

        screen.fill((0,0,0))

        sim_speed = 1/substeps

        for i in range(substeps):
            calc_all()
            for i2 in range(collision_passes):
                collide_all()

        sim_speed = 1

        if not (pygame.mouse.get_pressed()[0] and point_inr != -1):
            all_inrange()
        else:
            if polygon_inrange != -1 and point_inr != -1:
                shapes[polygon_inrange].points[point_inr].drag_point()

        draw_all()
        border = pygame.Rect(round(-game_width/2+cam_x+WIDTH/2),round(-game_height/2+cam_y+HEIGHT/2),game_width,game_height)
        pygame.draw.rect(screen,(100,100,100),border,4)
        if adding_poly == 1:
            if len(poly_points) > 0:
                draw_points = [(round(x+cam_x+WIDTH/2),round(-y+cam_y+HEIGHT/2)) for x,y in poly_points]
                for i in range(len(draw_points)-1):
                    pygame.draw.line(screen,(255,255,255),draw_points[i],draw_points[i+1],2)
                mx,my = pygame.mouse.get_pos()
                pygame.draw.line(screen,(255,255,255),draw_points[-1],(mx,my),2)
                for p in draw_points:
                    pygame.draw.circle(screen,(255,255,255),p,5)
        alpha -= 5
        text.set_alpha(alpha)
        screen.blit(text, (0,0))
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())