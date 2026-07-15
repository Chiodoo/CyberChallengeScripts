# Source - https://stackoverflow.com/a/601168
# Posted by Josh Lee, modified by community. See post 'Timeline' for change history
# Retrieved 2026-04-09, License - CC BY-SA 3.0

from contextlib import contextmanager

class TimeoutException(Exception): pass

@contextmanager
def time_limit(seconds):
    def signal_handler(signum, frame):
        raise TimeoutException("Timed out!")
    signal.signal(signal.SIGALRM, signal_handler) # type: ignore
    signal.alarm(seconds) # type: ignore
    try:
        yield
    finally:
        signal.alarm(0) # type: ignore