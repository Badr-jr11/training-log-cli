from training_log import TrainingLog, Session, FootballSession, GymSession, RunSession
from exceptions import InvalidSessionError


def ask_session() -> Session:
    kind = input("Type (football/gym/run): ").strip().lower()
    if kind not in ("football", "gym", "run"):
        raise InvalidSessionError(f"Unknown type: {kind}")
    date = input("Date (YYYY-MM-DD): ").strip()
    duration = int(input("Duration (min): "))
    if kind == "football":
        return FootballSession(date, duration, int(input("Goals: ")), float(input("Distance (km): ")))
    if kind == "gym":
        return GymSession(date, duration, float(input("Squat (kg): ")), float(input("RDL (kg): ")))
    return RunSession(date, duration, float(input("Distance (km): ")))


def main() -> None:
    log = TrainingLog()
    while True:
        print("\n1) Add  2) List  3) Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                log.add_session(ask_session())
                print("✅ Saved")
            except InvalidSessionError as e:
                print(f"⚠️ Error: {e}")
            except ValueError:
                print("⚠️ Error: please enter a number")
        elif choice == "2":
            for s in log.sessions:
                print(s.summary())
        elif choice == "3":
            break
        else:
            print("Choose 1, 2 or 3")


if __name__ == "__main__":
    main()