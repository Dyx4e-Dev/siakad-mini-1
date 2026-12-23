
class Session:
    def __init__(self):
        self.user = None

    def start(self, user_data):
        self.user = user_data

    def clear(self):
        self.user = None

    def is_authenticated(self):
        return self.user is not None

    def get_user(self):
        return self.user


session = Session()
