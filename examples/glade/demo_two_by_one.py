from __future__ import division
import gtk
from gladewrapper import MainWindow
from matplotlib.figure import Subplot
from Numeric import arange, sin, pi, array


t = arange(0.0,50.0, 0.01)
xlim = array([0,10])

a1 = Subplot(211)
a1.plot(t, sin(2*0.32*pi*t) * sin(2*2.44*pi*t) )
a1.set_xlim(xlim)

a2 = Subplot(212)
a2.plot(t, sin(2*1.23*pi*t) * sin(2*5.29*pi*t) )
a2.set_xlim(xlim)

# for 2x2: array([[a1, a2], [a3, a4]])
geometry = array([[a1, a2]])

m = MainWindow(axisGeometry=geometry)
gtk.mainloop ()













