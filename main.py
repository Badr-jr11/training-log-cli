from training_log import Session, FootballSession, GymSession 

s1 = Session("2026-12-07", 35, "run")
s2 = FootballSession("2026-12-12", 120, 2, 9.5)
s3 = GymSession("2026-12-08",   75 , "squat", "RDL")

print(s1.summary())
print(s2.summary())
print(s3.summary())



