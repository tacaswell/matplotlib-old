from distutils.core import setup
import sys,os


pixmaps = ['xpm/lrarrow.xpm', 'xpm/magnifux.xpm', 'xpm/magnifuy.xpm', 
           'xpm/magnify_x.xpm', 'xpm/magnify_y.xpm', 'xpm/recycle.xpm', 
           'xpm/udarrow.xpm']


setup(name="matplotlib",
      version= 0.1,
      description = "Matlab style plotting lib using pygtk",
      author = "John D. Hunter",
      author_email="jdhunter@ace.bsd.uchicago.edu",
#      url = "http://matplotlib.sourceforge.net/",
      long_description = """
      matplotlib strives to produce publication quality 2D graphics
      using matlab plotting for inspiration.  Although the main lib is
      object oriented, there is a functional matlab style interface
      for people coming from matlab.
      """,
      packages=['matplotlib'],
      platforms='any',
      data_files=[('share/pixmaps', pixmaps)],
      )
