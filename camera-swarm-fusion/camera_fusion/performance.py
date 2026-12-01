import csv
import psutil
import time
from collections import namedtuple, OrderedDict

# File should already exist
class PerformanceProfiler:
    def perf_profile(file):
        # Tuple fields
        tup = namedtuple("tup", '''ts_epoch user system idle nice cpu_percent total
        available percent used free active inactive wired bytes_sent bytes_recv 
        packets_sent packets_recv errin errout dropin dropout''')
        
        # Open CSV Writer
        with open(file, "a") as f:
            w = csv.writer(f)
            # Gets ms since epoch, CPU times, CPU usage percentage since last call,
            # memory information, and network information
            ts_epoch = round(time.time() * 1000)
            cputimes = psutil.cpu_times()
            cpuper = psutil.cpu_percent(interval=0)
            mem = psutil.virtual_memory()
            net = psutil.net_io_counters()

            # Generates namedtuple of system info
            res = tup(ts_epoch, *cputimes, cpuper, *mem, *net)
            
            # Converts to list for no forseeable reason other than you can't iterate
            # over a namedtuple for some reason?
            resList = []
            resList.extend(res)
            
            # Writes to row of CSV
            w.writerow(resList)
        
