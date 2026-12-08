from matplotlib.matlab import *

x = linspace(0, 2.0, 20)
y = sin(2*pi*x)
plot(x, y, 'o')
#axis([0, 2, -1, 1])
#set(gca(), 'xlim', [0, 2])
show()
