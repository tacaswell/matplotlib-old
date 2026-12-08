from matplotlib.figure import Figure, Axes, Subplot
from Numeric import arange, sin, pi
import traceback

try:
    t = arange(0.0, 2.0, 0.1)
    s = sin(2.0*pi*t)
    f = Figure()
    a = Subplot(211)
    a.plot(t,s)
    f.add_axis(a)
    f.show()
except:
    traceback.print_exc()
