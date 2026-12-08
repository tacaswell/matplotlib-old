import matplotlib

backend = matplotlib.get_backend()

def draw_if_interactive():  pass
def show(): pass

if backend=='Template':
    from backend_template import \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='GTK':
    from backend_gtk import  \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='GTKGD':
    from backend_gtkgd import \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='PS':
    from backend_ps import  error_msg, new_figure_manager
elif backend=='GD':
    from backend_gd import error_msg, new_figure_manager
elif backend=='WX':
    from backend_wx import \
         error_msg, draw_if_interactive, show, new_figure_manager, Toolbar
else:
    raise ValueError, 'Unrecognized backend %s' % backend
    
