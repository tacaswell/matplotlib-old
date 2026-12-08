from matplotlib.backend_bases import GraphicsContextBase
from matplotlib.backends._backend_agg import Font, RendererAgg

fontname = '/usr/local/share/matplotlib/Vera.ttf'
font = Font(fontname, 10, 0)

print font.textsize("Hi mom")

gc = GraphicsContextBase()
width, height = 200, 200
renderer = RendererAgg(width, height, 72)
renderer.draw_rectangle(gc, None, 10, 10, 100, 100)

r,g,b = 1,0,0
color = renderer.rgb(int(r*255),int(g*255),int(b*255))
renderer.draw_text(font, 20, 20, color, "Hi Mom")
renderer.write_png('test.png')
