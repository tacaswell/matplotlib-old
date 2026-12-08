from matplotlib.matlab import *

t = arange(0.0, 2.0, 0.05)
s = sin(2*pi*t)
plot(t,s, '-.')
grid(True)
savefig('dash_test', dpi=72)
show()
