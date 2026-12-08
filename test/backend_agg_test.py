import matplotlib
matplotlib.use('Agg')
from matplotlib.matlab import *

plot([1,2,3])
savefig('agg.raw')



