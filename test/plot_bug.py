from matplotlib.matlab import *
bins = arange(0.0, 1.0, 0.01)
mu = rand(len(bins))
sigma = rand(len(bins))

plot(bins, mu, bins, mu+sigma, '--')
show()
