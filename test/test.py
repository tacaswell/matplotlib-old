from matplotlib.matlab import *
t = array([0,1,2,3], Float)
plot(t, t, 'r--', t, t**2, 'bs', t, t**3, 'g^')
show()

