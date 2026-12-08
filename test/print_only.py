from matplotlib.matlab import *
from matplotlib.backends.backend_gtk import show_xvfb
fig = figure(1)
fig.set_do_plot(False)
plot([1,2,3])
fig.draw(fig)
savefig('test')
show_xvfb()
