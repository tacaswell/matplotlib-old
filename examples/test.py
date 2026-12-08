import pylab as p

p.imshow(p.rand(5,3))
p.colorbar()
p.savefig('test.svg')
p.show()
