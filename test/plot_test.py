from matplotlib.matlab import *
from Numeric import arange, sin, pi

t = arange(0.0, 1.0, 0.03)
s = sin(2*pi*t)

x = arange(20)
y = absolute(randn(20))

bar(x,y)
show()
