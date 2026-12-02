import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

a = 0.1

### champ 1

x,y = 1,1 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = +a*x
    vy = +a*y
    return vx,vy

### champ 2

x,y = 1,1 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = -a*x
    vy = -a*y
    return vx,vy

### champ 3

x,y = 0,4 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = +a*x
    vy = -a*y
    return vx,vy

### champ 4

x,y = 1,1 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = +a*y
    vy = +a*x
    return vx,vy

### champ 5

x,y = 1,3 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = +a*y
    vy = -a*x
    return vx,vy

### champ 6

x,y = 1,3 # centre de la particule à t=0
taille = 1 # taille de la particule

def v(x,y):
    vx = -a*y
    vy = +a*x
    return vx,vy

### exo tuyère

# x,y = 1,1 # centre de la particule à t=0
# taille = 1 # taille de la particule
#
# def v(x,y):
#     L = 6
#     v0 = 1
#     vx = v0/L*(L+x)
#     vy = -v0/L*y
#     return vx,vy

### initialisation figure

X = np.linspace(-5,5,11)
Y = np.linspace(-5,5,11)

fig  = plt.figure(figsize = (6,6))
ax = plt.gca()
ax.set_aspect("equal")
plt.xlim(-6,6)
plt.ylim(-6,6)
ax.set_xticks(range(-6,7,1))
ax.set_yticks(range(-6,7,1))

### tracé du champ des vitesses

for i in X :
    for j in Y :
        if (x,y)!=(0,0):
            vx,vy = v(i,j)
            if (vx,vy) != (0,0):
                plt.arrow(i,j,vx,vy,
                    length_includes_head=False,
                    head_width=0.2,
                    head_length=0.2,
                    )

### dessin particule

x1,y1 = x-taille/2,y-taille/2
x2,y2 = x-taille/2,y+taille/2
x3,y3 = x+taille/2,y+taille/2
x4,y4 = x+taille/2,y-taille/2

xPart = [x1,x2,x3,x4,x1]
yPart = [y1,y2,y3,y4,y1]
particule, = ax.plot(xPart, yPart,'bo-')

### animation

def init():
    particule.set_data(xPart, yPart)
    return particule,

def animate(i):
    dt = 0.05
    global x1, x2, x3, x4
    global y1, y2, y3, y4
    global xPart, yPart

    # if i%10==0 : # ajout perso
    # print(i)

    vx1,vy1 = v(x1,y1)
    x1 = x1 + vx1*dt
    y1 = y1 + vy1*dt

    vx2,vy2 = v(x2,y2)
    x2 = x2 + vx2*dt
    y2 = y2 + vy2*dt

    vx3,vy3 = v(x3,y3)
    x3 = x3 + vx3*dt
    y3 = y3 + vy3*dt

    vx4,vy4 = v(x4,y4)
    x4 = x4 + vx4*dt
    y4 = y4 + vy4*dt

    xPart = [x1,x2,x3,x4,x1]
    yPart = [y1,y2,y3,y4,y1]

    particule.set_data(xPart, yPart)
    return particule,

anim = animation.FuncAnimation(
                fig,
                animate,
                init_func=init,
                frames=10,
                interval=20,# en ms
                blit=True
                )

plt.grid()
plt.tight_layout()
plt.show()
