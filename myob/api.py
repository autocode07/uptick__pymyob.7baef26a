from .endpoints import ENDPOINTS
from .managers import Manager


class Myob:
    """An ORM-like interface to the MYOB API"""

    def __init__(self, credentials):
        """TODO: Implement this function"""
        self.credentials = credentials
        
        # Create managers for each endpoint
        for endpoint_name, endpoint_config in ENDPOINTS.items():
            manager = Manager(credentials, endpoint_config)
            setattr(self, endpoint_name, manager)

    def __repr__(self):
        """TODO: Implement this function"""
        return f"<Myob API Interface>"
