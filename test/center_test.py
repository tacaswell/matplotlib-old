from matplotlib.matlab import *

x = arange(0.0, 2.0, 0.1)
y = sin(2*pi*x)
l = plot(x, y, 'o', x, y, 's')
set(l, 'markersize', 10)

savefig('center_test', dpi=300)
show()
