import json

def load_data():
    def load_file(path, default):
        try:
            with open(path, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return default

    player = load_file("data/player.json", {"xp": 0, "level": 1})
    tasks = load_file("data/tasks.json", [])
    habits = load_file("data/habits.json", [])
    bosses = load_file("data/bosses.json", [])
    skills = load_file("data/skills.json", [])


    return player, tasks, habits, bosses, skills

def save_data(player, tasks, habits, bosses, skills):
    def save_file(path, data):
        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    save_file("data/player.json", player)
    save_file("data/tasks.json", tasks)
    save_file("data/habits.json", habits)
    save_file("data/bosses.json", bosses)
    save_file("data/skills.json", skills)