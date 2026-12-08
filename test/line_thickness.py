from matplotlib.matlab import *

t = arange(0.0, 2.0, 0.01)
s = sin(2*pi*t)

l = plot(t, s)
set(l, 'linewidth', 3)
#set(l, 'antialiased', False)

grid(True)
xlabel('time')
ylabel('volts')
title('hi mom')
savefig('line_thickness', dpi=300)
show()

