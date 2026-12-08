"""
Poor man's unit tests.  Run all of these without error before release
"""
import sys, os

defaultBackend = 'GTK'
files = (
    ('arctest.py', None),
    ('simple_plot.py', None),
    ('axes_demo.py', None),
    ('histogram_demo.py', None),
    ('mri_with_eeg.py', None),
    ('barchart_demo.py', None),
    ('bar_stacked.py', None),
    ('color_demo.py', None),
    ('figtext.py', None),
    ('legend_demo.py', None),
    ('legend_demo2.py', None),
    ('pcolor_demo.py', None),
    ('text_themes.py', None),
    ('log_demo.py', None),
    ('log_test.py', None),
    ('scatter_demo.py', None),
    ('scatter_demo2.py', None),
    ('mri_demo.py', None),
    ('mri_with_eeg.py', None),
    ('multiple_figs_demo.py', None),
    ('psd_demo.py',  None),
    ('csd_demo.py', None),
    ('stock_demo.py', None),
    ('text_handles.py', None),

    ('anim.py', 'GTK'),
    ('dynamic_demo.py', 'GTK'),
    ('embedding_in_gtk.py', 'GTK'),
    ('embedding_in_gtk2.py', 'GTK'),
    ('mpl_with_glade.py', 'GTK'),
    ('system_monitor.py', 'GTK'),
    ('xvfb_demo.py', 'GTK'),
    ('wx_demo.py', 'WX'),
    ('embedding_in_wx.py', 'WX'),
    ('gdtest.py', 'GD'),
    ('pstest.py', 'PS'),
    )

for fname, backend in files:
    if backend is None: backend = defaultBackend
    print 'testing', fname
    os.system('python %s -d%s' % (fname, backend))
