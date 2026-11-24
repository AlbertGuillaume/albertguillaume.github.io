import matplotlib.pyplot as plt
import numpy as np

### données expériementales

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

uX = 0.1 # incertitude sur les mesures de X
uY = 0.5 # incertitude sur les mesures de Y

### détermination de u(a) et u(b) par la méthode de MonteCarlo

plt.figure() # ouverture figure
ax1 = plt.subplot(2,2,(1,2))
ax2 = plt.subplot(2,2,3)
ax3 = plt.subplot(2,2,4)

ax1.grid()
ax1.set_title("1000 régressions linéaires")

N = 1000 # nombre de régressions linéaires a effectuer

amc,bmc = [],[]

for i in range(N):

    # génération de points alétoires
    X_mc = [np.random.normal(X[i],uX) for i in range(len(X))]
    Y_mc = [np.random.normal(Y[i],uY) for i in range(len(Y))]
    ax1.plot(X_mc,Y_mc,'b.')

    # régression linéaire
    a,b = np.polyfit(X_mc,Y_mc,deg=1)
    ax1.plot([X[0],X[-1]],[a*X[0]+b,a*X[-1]+b],'r-')

    # stockage des N résultat dans des listes
    amc.append(a)
    bmc.append(b)

### histogrammes de a et b
ax2.set_title("histogramme des valeurs de a")
ax3.set_title("histogramme des valeurs de b")

ax2.hist(amc,edgecolor='k',bins='rice')
ax3.hist(bmc,edgecolor='k',bins='rice')

### calcul de l'incertitude-type sur a et b
ua = np.std(amc)
ub = np.std(bmc)

print('incertitude-type sur a :u(a) =',ua)
print('incertitude-type sur b :u(b) =',ub)

### représentation graphique
plt.tight_layout()
plt.show()

