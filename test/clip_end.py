from matplotlib.matlab import *
xvals = arange(0.0, 1.0, 0.1)
plot(xvals, [sin(x) for x in xvals])
set(gca(), 'xlim', [0, 1])
show()
