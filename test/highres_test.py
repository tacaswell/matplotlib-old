from matplotlib.matlab import *

t = arange(0.0, 2.0, 0.05)
s = sin(2*pi*t)
plot(t,s, '-')
xlabel('time (s)')
ylabel('volts')
grid(True)
savefig('highres_test', dpi=300)
show()
