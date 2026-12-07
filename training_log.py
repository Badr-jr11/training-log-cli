class Session:
    def __init__(self, date, duration, session_type):
        self.date = date
        self.duration = duration
        self.session_type = session_type

    def summary(self):
        return f"{self.date} | {self.session_type} | {self.duration} min "