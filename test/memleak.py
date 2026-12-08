import pygtk
pygtk.require('2.0')
import gtk
import pango

def draw_rotated(widget, gc, layout):
    
    gdrawable = widget.window
    inkRect, logicalRect = layout.get_pixel_extents()
    rect = logicalRect
    w, h = int(rect[2]), int(rect[3])

    x, y = 50, 50
    imgBack = gdrawable.get_image(x, y, h, w)
    return
    pixmap = gtk.gdk.Pixmap(widget.window, w, h)

    imageHoriz = gtk.gdk.Image(type=0,
                               visual=pixmap.get_visual(),
                               width=w, height=h)
    imageHoriz.set_colormap(imgBack.get_colormap())
    for i in range(w):
        for j in range(h):
            imageHoriz.put_pixel(i, j, imgBack.get_pixel(j,w-i-1) )




    pixmap.draw_image(gc, imageHoriz, 0, 0, 0, 0, w, h)

    pixmap.draw_layout(gc, x=0, y=0, layout=layout)
    imageIn = pixmap.get_image(x=0, y=0, width=w, height=h)
    imageOut = gtk.gdk.Image(type=0,
                             visual=pixmap.get_visual(),
                             width=h, height=w)
    imageOut.set_colormap(imageIn.get_colormap())
    for i in range(w):
        for j in range(h):
            imageOut.put_pixel(j, i, imageIn.get_pixel(w-i-1,j) )


    pixbuf = gtk.gdk.Pixbuf(colorspace=gtk.gdk.COLORSPACE_RGB,
                            has_alpha=0, bits_per_sample=8,
                            width=h, height=w)
    pixbuf.get_from_image(src=imageOut, cmap=imageIn.get_colormap(),
                          src_x=0, src_y=0, dest_x=0, dest_y=0,
                          width=h, height=w)

    pixbuf.render_to_drawable(
        gdrawable, gc, 0, 0, x, y, h, w, 0, 0, 0)


def draw(widget, gc):
    widget.window.draw_rectangle(gc, gtk.TRUE, 10, 10, 200, 200)

def expose_event(widget, event):

    cmap = widget.window.get_colormap()
    green = cmap.alloc_color(0, 65025, 0)
    black = cmap.alloc_color(0, 0, 0) 
    gc = widget.window.new_gc()
    gc.set_foreground(green)
    context = widget.create_pango_context()
    layout  = widget.create_pango_layout("Hi Mom!")
    desc = pango.FontDescription('Sans 14')
    layout.set_font_description(desc)

    def repeat(*args):
        print 'drawing', repeat.cnt
        gc.set_foreground(black)
        draw(widget, gc)

        repeat.cnt += 1
        gc.set_foreground(green)
        draw_rotated(widget, gc, layout)
        return gtk.TRUE
    repeat.cnt = 0
    gtk.timeout_add(20, repeat)
        
    return gtk.TRUE


    
win = gtk.Window()
win.show()
win.connect('delete_event', gtk.mainquit)


da = gtk.DrawingArea()
da.show()
da.set_size_request(300,300)
da.connect('expose_event', expose_event)

win.add(da)

gtk.mainloop()

