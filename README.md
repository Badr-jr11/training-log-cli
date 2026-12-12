# ⚽ Training Log CLI

A simple Python command-line app to log my football, gym and running sessions.

## 🎯 What I practiced
- Classes and objects
- `__init__` constructor
- Inheritance (`FootballSession`, `GymSession` inherit from `Session`)
- Method overriding with `super()`
- New `RunSession` class (built on a feature branch)

## ▶️ How to run
```bash
python main.py
```
## 📌 Example output

```
2026-12-07 | run | 35 min
2026-12-12 | football | 120 min  | goals: 2 | 9.5 km
2026-12-08 | gym | 75 min  | squat, RDL
2026-12-07 | run | 35 min  | 5.2 km
```

## 🌿 Git skills used
- `init`, `add`, `commit`, `push`
- Branching: `git switch -c feature/run-session`
- `merge` + `git log --oneline --graph`
