from matplotlib.matlab import *
x = [1,2,3,4,5]
y = [3,4,5,3,4]

colors = ['r', 'g', 'y', 'k', 'c']
subplot(211)
bar(x,y,color='b')

subplot(212)
bar(x,y,color=colors)

show()
