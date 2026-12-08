import matplotlib

backend = matplotlib.get_backend()
if backend=='Template':
    from backend_template import Figure, \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='GTK':
    from backend_gtk import Figure, FigureManager, \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='PS':
    from backend_ps import Figure, \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='GD':
    from backend_gd import Figure, \
         error_msg, draw_if_interactive, show, new_figure_manager
elif backend=='WX':
    from backend_wx import Figure, FigureManager, \
         error_msg, draw_if_interactive, show, new_figure_manager, Toolbar
else:
    raise ValueError, 'Unrecognized backend %s' % backend
    
