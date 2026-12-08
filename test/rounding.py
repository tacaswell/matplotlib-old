from matplotlib.matlab import *

xx = arange(0.002, 0.0101, 0.001)
print xx
# an instance of yy = rand(9), so all values are between 0 and 1
yy = [  5.94692328e-04,   1.62328354e-01,   7.56822907e-01,   2.28180047e-02,
        3.23820274e-01,   3.93120900e-01,   6.41332889e-01,   1.22474302e-02,
        5.03485402e-01]
subplot(211)
plot(xx, yy)
subplot(212)
plot(xx, yy)
autoaxis = axis()
print autoaxis
axis(autoaxis)
show()
