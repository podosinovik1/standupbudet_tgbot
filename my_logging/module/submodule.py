import logging



log = logging.getLogger('app.module').getChild('submodule')
def subfunc():
    try:
        res = 1/0
    except ZeroDivisionError as zde:
        log.error('%s', zde)


def to_test_push():
    pass