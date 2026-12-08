import pygtk
pygtk.require('2.0')
import gtk

def expose_event(widget, event):

    def repeat(*args):
        print 'drawing', repeat.cnt
        repeat.cnt += 1
        imgBack = widget.window.get_image(10, 10, 50, 50)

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

