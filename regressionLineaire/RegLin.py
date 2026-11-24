import matplotlib.pyplot as plt
import numpy as np

### données expérimentales

X =[1.00,
    2.00,
    3.00,
    4.00,
    5.00,
    6.00,
    7.00,
    8.00,
    9.00]

Y =[9.43,
    11.00,
    14.12,
    16.22,
    19.78,
    23.00,
    24.82,
    28.34,
    30.29]

### incertitudes-types sur X et Y

uX = 0 # incertitude sur les mesures de X
uY = 0 # incertitude sur les mesures de Y

### régression linéaire Y = a*X + b

a,b = np.polyfit(X, Y, deg=1) # deg = 1 : on utilise un polynome de degré 1
print('a = ',a)
print('b = ',b)

### représentation graphique

plt.figure() # ouverture figure
plt.xlabel("x")
plt.ylabel("y")

xmin , xmax = 0 , 10 # étendue en abscisse de la figure
ymin , ymax = 0 , 40 # étendue en ordonnée de la figure
plt.xlim(xmin, xmax)
plt.ylim(ymin, ymax)

# tracé des mesures
plt.errorbar(X,Y,uX,uY,'.',label="mesures")

# tracé de la régression linéaire
Xreg = [xmin,xmax]
Yreg = [a*xmin+b,a*xmax+b]
plt.plot(Xreg,Yreg,label='régression linéaire')

plt.legend()
plt.grid()
plt.tight_layout()
plt.show()
