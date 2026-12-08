from matplotlib.matlab import *

def raster(trains):
    for (train, ind) in zip(trains, range(len(trains))):
        vlines(train, ind, ind+0.95) 
