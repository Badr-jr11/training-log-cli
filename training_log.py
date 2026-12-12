class Session:
    def __init__(self, date, duration, session_type):
        self.date = date
        self.duration = duration
        self.session_type = session_type

    def summary(self):
        return f"{self.date} | {self.session_type} | {self.duration} min "


class FootballSession(Session):
    def __init__(self, date, duration, goals, distance_km):
        super().__init__(date, duration, "football")
        self.goals = goals
        self.distance_km = distance_km

    def summary(self):
        base = super().summary()
        return base + f" | goals: {self.goals} | {self.distance_km} km"

class GymSession(Session):
    def __init__(self, date, duration, squat, rdl):
        super().__init__(date, duration, "gym")
        self.squat = squat
        self.rdl = rdl

    def summary(self):
        base = super().summary()
        return base + f" | {self.squat}, {self.rdl}"


class RunSession(Session):
    def __init__(self, date, duration, distance_km):
        super().__init__(date, duration, "run")
        self.distance_km = distance_km

    def summary(self):
        base = super().summary()
        return base + f" | {self.distance_km} km "
