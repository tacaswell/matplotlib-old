    from matplotlib.matlab import *

    mu, sigma = 100, 15
    x = mu + sigma*randn(10000)

    n, bins, patches = hist(x, 200, normed=1)
    set(patches, 'edgecolor', 'b')
    savefig('histogram_demo',dpi=72)
    show()
