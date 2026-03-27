from core.player import get_player_level, check_level_up
from core.skills import add_xp
from core.skills import select_skill
import utils.helpers as helpers

def add_task(tasks, skills):
    name = input("Task name: ")
    skill = select_skill(skills)
    tasks.append({
        "name": name,
        "type": skill["id"],
         "xp": 80, 
         "completed": False
         })
    
    print("Task added")

def delete_task(tasks, skills):
    show_tasks(tasks, skills)
    if not tasks:
        print("No tasks to delete")
        return

    select = helpers.select_from_list("Select a task to delete: ", tasks) - 1
    tasks.pop(select)
    print("Task deleted")
    return

def show_tasks(tasks, skills):
    if not tasks:
        print("No tasks available")
        return
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task['name']} - {skills[task['type']]['name']} {'Completed' if task['completed'] else 'Not completed'}")

def select_task(tasks, skills):
    show_tasks(tasks, skills)
    
    if not tasks:
        return None
    
    select = helpers.select_from_list("Select a task: ", tasks)
    return select

def complete_task(tasks, skills, player):
    task = select_task(tasks, skills)
    if task is None:
            return

    if not task["completed"]:
        task["completed"] = True
        add_xp(skills[task["type"]], task["xp"],)
        check_level_up(player, skills)
        print(f"Task completed! You gained {task['xp']} XP")
    else:
        print("Task already completed")
