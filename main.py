from training_log import Session, FootballSession, GymSession, RunSession 
from exceptions import InvalidSessionError


def main() ->None:
    s1 = Session("2026-12-07", 35, "run")
    s2 = FootballSession("2026-12-12", 120, 2, 9.5)
    s3 = GymSession("2026-12-08", 75, 50.0, 100.0)
    s4 = RunSession("2026-12-07", 35, 5.2)

    print(s1.summary())
    print(s2.summary())
    print(s3.summary())
    print(s4.summary())


    try:

        bad = RunSession("2026-12-14", -35, 5.0)
    except InvalidSessionError as e:
        print(f"⚠️ Error: {e}")


if __name__ == "__main__":
    main()