from matplotlib.matlab import *

x = 100 + 15*randn(10000)
    
hist(x, 200)
xlabel('Smarts')
title('Distribution of IQ; mean=100, std=15')
show()
