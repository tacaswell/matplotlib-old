from matplotlib.matlab import *
from matplotlib.backends.backend_gtk import show_xvfb
N = 50000
x = rand(N)
y = rand(N)
plot(x, y, ',')
show_xvfb()
