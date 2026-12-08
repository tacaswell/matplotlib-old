"""
Tick locating and formatting
============================

This module contains classes to support completely configurable tick
locating and formatting.  Although the locators know nothing about
major or minor ticks, they are used by the Axis class to support major
and minor tick locating and formatting.  Generic tick locators and
formatters are provided, as well as domain specific custom locators an
formatters.


Tick locating
-------------

The Locator class is the base class for all tick locators.  The
locators handle autoscaling of the view limits based on the data
limits, and choosing the tick locations.  The most generally useful
tick locator is MultipleLocator.  You initialize this with a base, eg
10, and it picks axis limits and ticks that are multiples of your
base.  The class AutoLocator contains a MultipleLocator instance, and
dynamically updates it based upon the data and zoom limits.  This
should provide much more intelligent automatic tick locations both in
figure creation and in navigation than in prior versions of
matplotlib.

The basic generic  locators are

  * NullLocator     - No ticks

  * LinearLocator   - evenly spaced ticks from min to max

  * LogLocator      - logarithmically ticks from min to max

  * MultipleLocator - ticks and range are a multiple of base;
                      either integer or float
  
  * AutoLocator     - choose a MultipleLocator and dyamically reassign
                      it for intelligent ticking during navigation
  
There are a number of locators specialized for date locations

  * MinuteLocator  - locate minutes that are a multiple of base

  * HourLocator    - locate hours that are a multiple of base

  * DayLocator     - locate a given hour each day

  * WeekdayLocator - locate a given weekday each week

  * MonthLocator   - locate months that are multiples of base

  * YearLocator    - locate years that are multiples of base

You can define your own locator by deriving from Locator.  You must
override the __call__ method, which returns a sequence of locations,
and you will probably want to override the autoscale method to set the
view limits from the data limits.

If you want to override the default locator, use one of the above or a
custom locator and pass it to the x or y axis instance.  The relevant
methods are::

  ax.xaxis.set_major_locator( xmajorLocator )
  ax.xaxis.set_minor_locator( xminorLocator )
  ax.yaxis.set_major_locator( ymajorLocator )
  ax.yaxis.set_minor_locator( yminorLocator )

The default minor locator is the NullLocator, eg no minor ticks on by
default.  

Tick formatting
---------------

Tick formatting is controlled by classes derived from Formatter.  The
formatter operates on a single tick value and returns a string to the
axis.

  * NullFormatter      - no labels on the ticks

  * FixedFormatter     - set the strings manually for the labels

  * FuncFormatter      - user defined function sets the labels

  * FormatStrFormatter - use a sprintf format string

  * ScalarFormatter    - default formatter for scalars; autopick the fmt string

  * LogFormatter       - formatter for log axes

  * DateFormatter      - use an strftime string to format the date

You can derive your own formatter from the Formatter base class by
simply overriding the __call__ method.  The formatter class has access
to the axis view, data and display limits as attributes.

To control the major and minor tick label formats, use one of the
following methods::

  ax.xaxis.set_major_formatter( xmajorFormatter )
  ax.xaxis.set_minor_formatter( xminorFormatter )
  ax.yaxis.set_major_formatter( ymajorFormatter )
  ax.yaxis.set_minor_formatter( yminorFormatter )

See examples/major_minor_demo1.py for an example of setting major an
minor ticks.  See the matplotlib.dates module for more information and
examples of using date locators and formatters.

DEVELOPERS NOTE

If you are implementing your own class or modifying one of these, it
is critical that you use viewlim, datalim and displaylim in READ ONLY
MODE so multiple axes can share the same locator w/o side effects!


"""


from __future__ import division
import sys, os, re, time, math
from dates import EpochConverter, SEC_PER_HOUR, SEC_PER_DAY, SEC_PER_WEEK, \
     SEC_PER_MIN
from mlab import linspace
from numerix import arange, array, asarray, ones, zeros, \
     nonzero, take, Float, log10, logical_and

class Formatter:
    """
    Convert the tick location to a string
    """
    viewlim = None
    datalim = None
    displaylim = None

    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'
        raise NotImplementedError('Derived must overide')

    def set_lim(self, viewlim, datalim, displaylim):
        'set the view, data and display limits of the axis'
        self.viewlim = viewlim
        self.displaylim = displaylim
        self.datalim = datalim

class NullFormatter(Formatter):
    'Always return the empty string'
    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'        
        return ''

class FixedFormatter(Formatter):
    'Return fixed strings for tick labels'
    def __init__(self, seq):
        """
        seq is a sequence of strings.  For positions i<len(seq) return
        seq[i] regardless of x.  Otherwise return ''
        """
        self.seq = seq
        
    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'        
        if pos>=len(self.seq): return ''
        else: return self.seq[pos]

class FuncFormatter(Formatter):
    """
    User defined function for formatting
    """
    def __init__(self, func):
        self.func = func

    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'                
        return self.func(x, pos)


class FormatStrFormatter(Formatter):
    """
    Use a format string to format the tick
    """
    def __init__(self, fmt):
        self.fmt = fmt

    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'
        return self.fmt % x

class ScalarFormatter(Formatter):
    """
    Tick location is a plain old number.  If viewlim is set, the
    formatter will use %d, %1.#f or %1.ef as appropriate.  If it is
    not set, the formatter will do str conversion
    """
    _zerorgx = re.compile('^(.*?)\.?0+(e[+-]\d+)?$')        


    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'        
        if self.viewlim is None: return str(x)
        d = abs(self.viewlim.interval())

        return self.pprint_val(x,d)

    def pprint_val(self, x, d):
        #if the number is not too big and it's an int, format it as an
        #int
        if abs(x)<1e4 and x==int(x): return '%d' % x

        # if the value is just a fraction off an int, use the int
        if abs(x-int(x))<0.0001*d: return '%d' % int(x + 0.5)

        # use exponential formatting for really big or small numbers,
        # else use float

        if d < 1e-2: fmt = '%1.2e'
        elif d < 1e-1: fmt = '%1.3f'
        elif d > 1e5: fmt = '%1.3e'
        elif d > 10 : fmt = '%1.1f'
        elif d > 1 : fmt = '%1.2f'
        else: fmt = '%1.3f'
        s =  fmt % x
        #print d, fmt, x, s
        # strip trailing zeros, remove '+', and handle exponential formatting
        m = self._zerorgx.match(s)
        if m:
            s = m.group(1)
            if m.group(2) is not None: s += m.group(2)
        s = s.replace('+', '')
        return s

class LogFormatter(ScalarFormatter):
    """
    Format values for log axis; only label decades
    """

    def __call__(self, x, pos):
        'Return the format for tick val x at position pos'        
        if self.viewlim is None: return str(x)
        d = abs(self.viewlim.interval())

        # only label the decades
        fx = log10(x)
        isdecade = abs(fx-int(fx))<1e-10
        if not isdecade: return ''
        else:
            return self.pprint_val(x,d)
    


class DateFormatter(Formatter):
    """
    Tick location is seconds since the epoch.  Use a strftime format
    string
    """

    def __init__(self, fmt):
        """
        fmt is an strftime format string
        """
        self.fmt = fmt

    def __call__(self, x, pos):
        return time.strftime(self.fmt, time.localtime(x))



class Locator:
    """
    Determine the tick locations
    """
    viewlim = None
    datalim = None
    displaylim = None

    def __call__(self):
        'Return the locations of the ticks'
        raise NotImplementedError('Derived must override')

    def autoscale(self):
        'Try to choose the view limits intelligently'
        return None

    def set_lim(self, viewlim, datalim, displaylim):
        'set the view, data and display limits of the axis'
        self.viewlim = viewlim
        self.datalim = datalim
        self.displaylim = displaylim        


    def pan(self, numsteps):
        'Pan numticks (can be positive or negative)'
        ticks = self()
        numticks = len(ticks)

        if numticks>2:
            step = numsteps*abs(ticks[0]-ticks[1])
        else:            
            step = numsteps*self.viewlim.interval()/6
        self.viewlim.shift(step)

    def zoom(self, direction):
        "Zoom in/out on axis; if direction is >0 zoom in, else zoom out"
        vmin, vmax = self.viewlim.bounds()
        interval = self.viewlim.interval()
        step = 0.1*interval*direction
        self.viewlim.set_min(vmin + step)
        self.viewlim.set_max(vmax - step)



class FixedLocator(Locator):
    """
    Tick locations are fixed
    """

    def __init__(self, locs):
        self.locs = locs

    def __call__(self):
        'Return the locations of the ticks'
        return self.locs

class NullLocator(Locator):
    """
    No ticks
    """

    def __call__(self):
        'Return the locations of the ticks'
        return []

class LinearLocator(Locator):
    """
    Determine the tick locations

    The first time this function is called it will try and set the
    number of ticks to make a nice tick partitioning.  Thereafter the
    number of ticks will be fixed so that interactive navigation will
    be nice
    """
    

    def __init__(self, numticks = None, presets=None):
        """
        Use presets to set locs based on lom.  A dict mapping vmin, vmax->locs
        """
        self.numticks = numticks
        if presets is None:
            self.presets = {}            
        else:
            self.presets = presets
    def __call__(self):
        'Return the locations of the ticks'

        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')

        
        vmin, vmax = self.viewlim.bounds()
        if vmax<vmin:
            vmin, vmax = vmax, vmin

        if self.presets.has_key((vmin, vmax)):
            return self.presets[(vmin, vmax)]

        if self.numticks is None:
            self._set_numticks()
            


        if self.numticks==0: return []
        ticklocs = linspace(vmin, vmax, self.numticks)
        #print 'linear', ticklocs
        return ticklocs


    def _set_numticks(self):
        self.numticks = 11  # todo; be smart here; this is just for dev

    def autoscale(self):
        'Try to choose the view limits intelligently'

        if self.viewlim is None: return
        if self.datalim is None: return
        
        vmin, vmax = self.datalim.bounds()
        if vmin is None or vmax is None: return
        if vmax<vmin:
            vmin, vmax = vmax, vmin

        if vmin==vmax:
            vmin-=1
            vmax+=1
        try:
            (exponent, remainder) = divmod(math.log10(vmax - vmin), 1)
        except OverflowError:
            print >>sys.stderr, 'Overflow error in autoscale', vmin, vmax
            return
        if remainder < 0.5:
            exponent -= 1
        scale = 10**(-exponent)
        vmin = math.floor(scale*vmin)/scale
        vmax = math.ceil(scale*vmax)/scale

        return vmin, vmax


def closeto(x,y):
    if abs(x-y)<1e-10: return True
    else: return False

class Base:
    'this solution has some hacks to deal with floating point inaccuracies'
    def __init__(self, base):
        assert(base>0)
        self.base = base

    def lt(self, x):
        'return the largest multiple of base < x'
        d,m = divmod(x, self.base)
        if m==0: return (d-1)*self.base
        else: return d*self.base

    def le(self, x):
        'return the largest multiple of base <= x'
        d,m = divmod(x, self.base)
        if closeto(m, self.base):
            #looks like floating point error
            return (d+1)*self.base
        else:
            return d*self.base

    def gt(self, x):
        'return the largest multiple of base > x'
        d,m = divmod(x, self.base)
        if closeto(m, self.base):
            #looks like floating point error
            return (d+2)*self.base
        else:
            return (d+1)*self.base



    def ge(self, x):
        'return the largest multiple of base >= x'
        d,m = divmod(x, self.base)
        if m==0: return x
        return (d+1)*self.base

    def get_base(self):
        return self.base
    
class MultipleLocator(Locator):
    """
    Set a tick on every integer that is multiple of base in the
    viewlim
    """

    def __init__(self, base=1.0):
        self.base = Base(base)
        
    def __call__(self):
        'Return the locations of the ticks'

        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')
        
        
        vmin, vmax = self.viewlim.bounds()
        if vmax<vmin:
            vmin, vmax = vmax, vmin

        vmin = self.base.ge(vmin)
        locs =  arange(vmin, vmax+0.001*self.base.get_base(), self.base.get_base())

        return locs

    def autoscale(self):
        """
        Set the view limits to the nearest multiples of base that
        contain the data
        """

        if self.viewlim is None or self.datalim is None: return
        
        dmin, dmax = self.datalim.bounds()
        vmin = self.base.le(dmin)
        vmax = self.base.ge(dmax)        
        if vmin==vmax:
            vmin -=1
            vmax +=1

        return vmin, vmax







def decade_down(x):
    'floor x to the nearest lower decade'
    lx = math.floor(math.log10(x))
    return 10**lx

def decade_up(x):
    'ceil x to the nearest higher decade'
    lx = math.ceil(math.log10(x))
    return 10**lx

class LogLocator(Locator):
    """
    Determine the tick locations for log axes
    """

    def __call__(self):
        'Return the locations of the ticks'
        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')

        vmin, vmax = self.viewlim.bounds()
        vmin = log10(vmin)
        vmax = log10(vmax)

        if vmax<vmin:
            vmin, vmax = vmax, vmin
        ticklocs = []
        for decadeStart in 10.0**arange(math.floor(vmin),math.ceil(vmax)):
            ticklocs.append(decadeStart)
            ticklocs.extend( arange(2,10)*decadeStart )
            ticklocs.append(10*decadeStart)
        ticklocs = array(ticklocs)
        ind = nonzero(logical_and(ticklocs>=10.0**vmin ,
                                  ticklocs<=10.0**vmax))
        ticklocs = take(ticklocs,ind)
        return ticklocs



    def autoscale(self):
        'Try to choose the view limits intelligently'

        if self.viewlim is None: return
        if self.datalim is None: return
        
        vmin, vmax = self.datalim.bounds()
        if vmax<vmin:
            vmin, vmax = vmax, vmin
        
        if vmin==vmax:
            vmin = decade_down(vmin)
            vmax = decade_up(vmax)

        return vmin, vmax

class AutoLocator(Locator):
    """
    On autoscale this class picks the best MultipleLocator to set the
    view limits and the tick locs.  

    """
    def __init__(self):
        self._locator = LinearLocator()

    def __call__(self):
        'Return the locations of the ticks'
        d = self.viewlim.interval()
        self._locator = self.get_locator(d)
        return self._locator()

    def autoscale(self):
        'Try to choose the view limits intelligently'

        if self.viewlim is None: return
        if self.datalim is None: return

        d = abs(self.datalim.interval())
        self._locator = self.get_locator(d)
        return self._locator.autoscale()

    def get_locator(self, d):
        'pick the best locator based on a distance'
        d = abs(d)
        if d<=0:
            locator = MultipleLocator(0.2)
        else:

            ld = log10(d)
            fld = math.floor(ld)
            base = 10**fld

            #if ld==fld:  base = 10**(fld-1)
            #else:        base = 10**fld

            if   d >= 5*base : ticksize = base
            elif d >= 2*base : ticksize = base/2.0
            else             : ticksize = base/5.0
            #print 'base, ticksize, d', base, ticksize, d, self.viewlim

            #print self.datalim, d, ticksize
            locator = MultipleLocator(ticksize)

        locator.set_lim(self.viewlim, self.datalim, self.displaylim)
        return locator
    
    def set_lim(self, viewlim, datalim, displaylim):
        'set the view, data and display limits of the axis'
        Locator.set_lim(self, viewlim, datalim, displaylim)
        self._locator.set_lim(viewlim, datalim, displaylim)


### Date locators matplotlib assumes dates are plotted as seconds
# since the epoch, gmtime, and provides helper functions and classes
# to make these plots.  The datetime are used to make ticks, eg, every
# day, every hour, and so on.
###

class MonthLocator(Locator):
    """
    Make ticks on jan 1st of each year that is a multiple of base
    """
    epochConverter = EpochConverter()
    def __init__(self, base=1):
        'mark years that are multiple of base'
        self.base = Base(base)

    def __call__(self):
        'Return the locations of the ticks'

        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')

        vmin, vmax = self.viewlim.bounds()
        if vmax<vmin:
            vmin, vmax = vmax, vmin

        y,m,d = self.epochConverter.ymd(vmin)

        t = self.epochConverter.floor_month(vmin)
        ticks = []
        while t<vmax:
            y,m,d = self.epochConverter.ymd(t)

            if t>=vmin and m%self.base.get_base()==0:
                ticks.append(t)
            t = self.epochConverter.add_month(t, direction=1)

            
        return ticks

    def autoscale(self):
        """
        Set the view limits to the nearest multiples of base that
        contain the data
        """
        
        if self.viewlim is None or self.datalim is None:
            return
        
        dmin, dmax = self.datalim.bounds()
        if dmin is None or dmax is None:
            return
        dmin = self.epochConverter.floor_month(dmin)
        while 1:
            y,m,d = self.epochConverter.ymd(dmin)
            if m%self.base.get_base()==0: break
            dmin = self.epochConverter.add_month(dmin, -1)


        dmax = self.epochConverter.ceil_month(dmax)
        while 1:
            y,m,d = self.epochConverter.ymd(dmax)
            if m%self.base.get_base()==0: break
            dmax = self.epochConverter.add_month(dmax, 1)
        


        return dmin, dmax



class YearLocator(Locator):
    """
    Make ticks on jan 1st of each year that is a multiple of base
    """
    epochConverter = EpochConverter()

    def __init__(self, base=1):
        'mark years that are multiple of base'
        self.base = Base(base)

    def __call__(self):
        'Return the locations of the ticks'

        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')

        vmin, vmax = self.viewlim.bounds()
        if vmax<vmin:
            vmin, vmax = vmax, vmin

        t = self.epochConverter.floor_year(vmin)

        ticks = []
        while t<=vmax:
            if t>=vmin: ticks.append(t)
            for i in range(self.base.get_base()):
                t = self.epochConverter.add_year(t)
            
            
        return ticks

    def autoscale(self):
        """
        Set the view limits to the nearest multiples of base that
        contain the data
        """
        
        if self.viewlim is None or self.datalim is None: return
        
        dmin, dmax = self.datalim.bounds()
        year, month, day = self.epochConverter.ymd(dmin)
        ymin = self.base.le(year)
        vmin = self.epochConverter.ymdhms_to_epoch(
            int(ymin), 1, 1, 0, 0, 0)


        year, month, day = self.epochConverter.ymd(dmax)
        ymax = self.base.gt(year)
        vmax = self.epochConverter.ymdhms_to_epoch(
            int(ymax), 1, 1, 0, 0, 0)



        return vmin, vmax


class MinuteLocator(MultipleLocator):
    """
    Make ticks on minutes which are multiples of base
    """
    
    def __init__(self, base):
        MultipleLocator.__init__(self, base*SEC_PER_MIN)

class HourLocator(MultipleLocator):
    """
    Make ticks on hours which are multiples of base
    """
    
    def __init__(self, base):
        MultipleLocator.__init__(self, base*SEC_PER_HOUR)

class DayLocator(MultipleLocator):
    """
    Make ticks at a given hour each day; default midnight
    """
    
    def __init__(self, hour=0):
        MultipleLocator.__init__(self, SEC_PER_DAY)        
        self.hour = hour

    def __call__(self):
        'Return the locations of the ticks'
        locs = MultipleLocator.__call__(self)
        return asarray(locs) + self.hour*SEC_PER_HOUR

class WeekdayLocator(Locator):

    def __init__(self, day):
        """
        Use ticks on weekdays that match day numbered from monday =0.
        matplotlib.dates defines constants MONDAY thru SUNDAY
        """
        self.day = day
        self.epochConverter = EpochConverter()

    def __call__(self):

        day = self.day

        if self.viewlim is None:
            raise RuntimeError('You must first set the viewlim range')
        dmin, dmax = self.viewlim.bounds()

        #print self.epochConverter.strftime('%Y-%b-%d',dmin), self.epochConverter.strftime('%Y-%b-%d',dmax)
        t = dmin
        # find the first weekday>dmin
        while 1:
            thisday = self.epochConverter.day_of_week(t)
            if thisday==day: break
            t += SEC_PER_DAY

        
        ticks = []
        while t<=dmax:
            t = self.epochConverter.floor_day(t)
            if t>=dmin: ticks.append(t)
            t +=  SEC_PER_WEEK

        return ticks
        

    def autoscale(self):
        """
        Set the view limits to the nearest days that are on the
        specified day that contains the data
        """

        if self.viewlim is None or self.datalim is None: return
        
        dmin, dmax = self.datalim.bounds()
        if dmin is None or dmax is None: return
        # find the first weekday <= tmin
        dmin = self.epochConverter.floor_day(dmin)
        day = self.epochConverter.day_of_week(dmin) 
        offset = ((dmin-day)%7)*SEC_PER_DAY
        dmin -= offset

        # find the first weekday >= tmax
        dmax = self.epochConverter.ceil_day(dmax)
        day= self.epochConverter.day_of_week(dmax) 
        offset = ((day-dmax)%7)*SEC_PER_DAY
        dmax += offset


        return dmin, dmax        

    def get_ticklocs(self):
        'return the tick locations in seconds since epoch'
        if self.ticks is None:
            raise RuntimeError('You must first set the tlim')
        return self.ticks
        
class Ticker:
    locator = NullLocator()
    formatter = NullFormatter()

    def get_locs(self):
        'get the locations of the ticks'
        return self.locator()

    def get_labels(self):
        'get the tick labels as list of strings'
        return [self.formatter(val) for val in self.get_locs()]

    def get_numticks(self):
        'get the number of ticks'        
        return len(self.get_locs())

    def set_lim(self, viewlim, datalim, displaylim):
        'set the view, data and display limits of the axis'
        self.locator.set_lim(viewlim, datalim, displaylim)
        self.formatter.set_lim(viewlim, datalim, displaylim)
    
class LinearTicker(Ticker):
    'linear ticks'        
    def __init__(self):
        self.locator = LinearLocator()
        self.formatter = ScalarFormatter()

class AutoTicker(Ticker):
    'best linear ticks'        
    def __init__(self):
        self.locator = AutoLocator()
        self.formatter = ScalarFormatter()

class LogTicker(Ticker):
    'log ticks'    
    def __init__(self):
        self.locator = LogLocator()
        self.formatter = LogFormatter()

class NullTicker(Ticker):
    'no ticks'
    def __init__(self):
        self.locator = NullLocator()
        self.formatter = NullFormatter()



