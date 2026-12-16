# ⚽ Training Log CLI

A simple Python command-line app to log my football, gym and running sessions.

## 🎯 What I practiced
- Classes and objects
- `__init__` constructor
- Inheritance (`FootballSession`, `GymSession` inherit from `Session`)
- Method overriding with `super()`
- New `RunSession` class (built on a feature branch)
- JSON storage: sessions are saved between runs
- Custom exceptions and input validation
- Interactive CLI menu

## ▶️ How to run
```bash
python main.py
```
## 📌 Example output

1) Add  2) List  3) Exit
Choose: 2

2026-12-16 | run | 35 min | 5.2 km
2026-12-15 | gym | 75 min | 50.0, 100.0 kg
2026-12-16 | football | 90 min | goals: 1 | 7.0 km
2026-12-07 | run | 35 min
2026-12-12 | football | 120 min  | goals: 2 | 9.5 km
2026-12-08 | gym | 75 min  | squat, RDL
2026-12-07 | run | 35 min  | 5.2 km
```

## 🌿 Git skills used
- `init`, `add`, `commit`, `push`
- Branching: `git switch -c feature/run-session`
- `merge` + `git log --oneline --graph`
