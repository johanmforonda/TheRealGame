def get_player_level(skills):
    total = sum(skill["level"] for skill in skills)
    return  total // len(skills)
        

def check_level_up(player, skills):
    new_level = get_player_level(skills)
    while new_level > player["level"]:
        player["level"] += 1
        print(f"Congratulations! You've leveled up to level {player['level']}!")

