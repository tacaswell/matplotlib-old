from matplotlib.matlab import *

x = arange(7)
y = arange(5)
Nx = len(x)
Ny = len(y)

X, Y = meshgrid(x,y)
print X.shape
Z = rand( Nx, Ny)
#pcolor(X, Y, Z)
pcolor(Z)

show()
