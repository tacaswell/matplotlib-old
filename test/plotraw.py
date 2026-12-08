# usage: python plotraw.py somefile.raw
import os, sys, math
import Image

fname = sys.argv[1]
s = file(fname).read()

#N = int(math.sqrt(len(s)/3))
M,N = 576, 432

im = Image.fromstring("RGBA", (M,N), s)

im.show()
