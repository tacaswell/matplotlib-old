
import gd
from _matplotlibc import gd_to_gtkdrawable

im = gd.image((200, 200))

print gd_to_gtkdrawable(im)
