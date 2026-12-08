import time

import logging

log = logging.getLogger('app').getChild('module')

from .submodule import subfunc

def counter():
    counter = 0
    while True:
        counter += 1
        log.info("Executing counter. Counter = %s", str(counter))
        subfunc()
        time.sleep(3)