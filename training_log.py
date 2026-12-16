import json
from exceptions import InvalidSessionError


class Session:
    def __init__(self, date: str, duration: int, session_type: str) -> None:
        if not date:
            raise InvalidSessionError("Date cannot be empty")
        if duration <= 0:
            raise InvalidSessionError( f"Duration must be positive, got {duration}")
        self.date = date
        self.duration = duration
        self.session_type = session_type

    def summary(self) -> str:
        return f"{self.date} | {self.session_type} | {self.duration} min"

    def to_dict(self) -> dict:
        return vars(self).copy()
    

class FootballSession(Session):
    def __init__(self, date: str, duration: int, goals: int, distance_km: float) -> None:
        super().__init__(date, duration, "football")
        self.goals = goals
        self.distance_km = distance_km

    def summary(self) -> str:
        base = super().summary()
        return base + f" | goals: {self.goals} | {self.distance_km} km"

class GymSession(Session):
    def __init__(self, date: str, duration: int, squat: float, rdl: float) -> None:
        super().__init__(date, duration, "gym")
        self.squat = squat
        self.rdl = rdl

    def summary(self) -> str:
        base = super().summary()
        return base + f" | {self.squat}, {self.rdl} kg"


class RunSession(Session):
    def __init__(self, date: str, duration: int, distance_km: float) -> None:
        super().__init__(date, duration, "run")
        self.distance_km = distance_km

    def summary(self) -> str:
        base = super().summary()
        return base + f" | {self.distance_km} km"


SESSION_CLASSES = {
    "football": FootballSession,
    "gym": GymSession,
    "run": RunSession,
}


class TrainingLog:
    def __init__(self, filename: str = "training_data.json") -> None:
        self.filename = filename
        self.sessions: list[Session] = []
        self.load()

    def add_session(self, session: Session) -> None:
        self.sessions.append(session)
        self.save()

    def save(self) -> None:
        data = [s.to_dict() for s in self.sessions]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load(self) -> None:
        try:
            with open(self.filename, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return
        for item in data:
            session_type = item.pop("session_type")
            self.sessions.append(SESSION_CLASSES[session_type](**item))
    
