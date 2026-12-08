from matplotlib.matlab import *
from Numeric import arange, sin, pi

t = arange(0.0, 2.0, 0.01)
s = sin(2*pi*t)
plot(t, s)
xlabel('time (s)')
title('About as simple as it gets, folks')
show()
