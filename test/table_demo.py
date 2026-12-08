from artist import Artist
from lines import Line2D
        
from matplotlib.matlab import *

t = arange(0.0, 1.0, 0.002)
s = sin(2*2*pi*t)
l = plot(t, s)

xlabel('time (s)')
ylabel('voltage (mV)')
t = title('About as simple as it gets, folks')


