from transforms import Bound1D, Bound2D, Transform, bound2d_all,\
     identity, logwarn, pow10, Centimeter, Dots, Inches, Millimeter,\
     Points, TransformSize, RRef

from lines import Line2D
from artist import DPI

bbox = Bound2D(10, 10, 490, 490)
xlim = bbox.x
ylim = bbox.y

dpi = DPI(300)

def get_pts_transform(offset, transOffset=Transform()):
    if offset is None:
        offset = xlim.get_refmin()

    pts = Points( dpi)
    dots =  Dots( dpi)
    return TransformSize(pts, dots, offset, transOffset)

offset = xlim.get_refmax()
xtrans = get_pts_transform(offset)
size = 4
line = Line2D( dpi, bbox, (1-size,1), (loc, loc),
               transx = xtrans)

print line.transx(line.get_xdata())
