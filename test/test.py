from matplotlib.matlab import *

N = 12000
n=zeros(N)
n[::2]=1
plot(n)

#savefig('test')
show()
