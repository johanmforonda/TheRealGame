from datetime import date
from core.player import get_player_level, check_level_up
from core.skills import add_xp, select_skill
import utils.helpers as helpers

def add_habit(habits, skills):
    name = input("Habit name: ")
    if not skills:
        print("No skills available. Please add a skill first.")
        return
    else:
        skill = select_skill(skills)
    
    habits.append({
        "name": name,
        "type": skill["id"],
        "xp": 40,
        "completed": False,
        "counter": 0
    })
    
    print("Habit added")

def show_habits(habits, skills):
    if not habits:
        print("No habits available")
        return
    else:
        for i, habit in enumerate(habits):
            print(f"{i + 1}. {habit['name']} - {skills[habit['type']]['name']} - {'Completed' if habit['completed'] else 'Not completed'} - Counter: {habit['counter']}")

def delete_habit(habits, skills):
    show_habits(habits, skills)
    if not habits:
        return
    select = helpers.select_from_list("Select a habit to delete: ", habits) - 1
    if select is not None:  
        habits.pop(select)
        print("Habit deleted")
        
def select_habit(habits, skills):
    show_habits(habits, skills)
    
    if not habits:
        return None
    
    select = helpers.select_from_list("Select a habit: ", habits)
    return select

def complete_habit(habits, skills, player):
    habit = select_habit(habits, skills)
    if habit is None:
            return None

    habit["counter"] += 1
    if not habit["completed"]:
        habit["completed"] = True
        habit["counter"] += 1
        add_xp(skills[habit["type"]], habit["xp"],)
        print(f"Habit completed! You gained {habit['xp']} XP")
    check_level_up(player, skills)

def check_daily_reset(player, habits):
    today = date.today().isoformat()
    if player.get("last_reset") != today:
        for habit in habits:
            habit["completed"] = False
        player["last_reset"] = today