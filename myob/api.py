from .endpoints import ENDPOINTS
from .managers import Manager


class Myob:
    """An ORM-like interface to the MYOB API"""
    def __init__(self, credentials):
        """TODO: Implement this function"""
        self.credentials = credentials
        for name, endpoint_config in ENDPOINTS.items():
            setattr(self, endpoint_config['plural'], Manager(credentials, endpoint_config))

    def __repr__(self):
        return '%s:\n    %s' % (self.__class__.__name__, '\n    '.join(
            sorted(v['plural'] for v in ENDPOINTS.values())
        ))
