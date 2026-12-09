class ProgramClosedException(Exception):
    """Used to exit the program. Duct-tape solution?"""
    pass

class RequiresProcessException(Exception):
    """For stuff"""
    pass
class RequiresNetException(Exception):
    """When the user is not logged in to the net but attempts to send data."""
    pass
class InvalidNetCredentialsException(Exception):
    pass
class RequiresWaitException(Exception): pass