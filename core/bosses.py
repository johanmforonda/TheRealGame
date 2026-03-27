from core.player import check_level_up
from core.skills import add_xp, get_skill_by_id, select_skill
import utils.helpers as helpers

def add_boss(bosses, skills):
    name = input("Boss name: ")
    skill = select_skill(skills)

    while True:
        try:
            level = int(input("Boss level: "))
            xp = level * 50
            break
        except ValueError:
            print("Invalid value. Please enter a number.")
            continue

    bosses.append({
        "name": name,
        "type": skill["id"],
        "level": level, 
        "xp": xp,
        "completed": False
        })
    print("Boss added")

def show_bosses(bosses, skills):
    if not bosses:
        print("No bosses available")
        return
    else:
        for i, boss in enumerate(bosses):
            print(f"{i + 1}. {boss['name']} - {skills[boss['type']]['name']} - {boss['level']} - {'Completed' if boss['completed'] else 'Not completed'}")

def select_boss(bosses, skills):
    show_bosses(bosses, skills)
    
    if not bosses:
        return None
    
    select = helpers.select_from_list("Select a boss: ", bosses)
    return select

def delete_boss(bosses, skills):
    show_bosses(bosses, skills)
    if not bosses:
        return
    select = helpers.select_from_list("Select a boss to delete: ", bosses) - 1
    if select is not None:  
        bosses.pop(select)
        print("Boss deleted")

def complete_boss(bosses, skills, player):
    boss = select_boss(bosses, skills)
    if boss is None:
            return
    
    if boss["completed"]:
        print("Boss already completed")
        return

    skill = get_skill_by_id(skills, boss["type"])
    
    if boss["level"] > skill["level"]:                   
        print(f"You need to be at least level {boss['level']} in {skill['name']} to complete this boss.")
        return

    else:
        boss["completed"] = True
        print(f"Boss completed! you gained {boss['xp']} XP.")
        add_xp(skill, boss["xp"],)
        check_level_up(player, skills) 
        return
           