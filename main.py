from utils.storage import load_data, save_data
from core.player import get_player_level, check_level_up
from core.tasks import add_task, show_tasks, select_task, delete_task, complete_task
from core.habits import add_habit, check_daily_reset, show_habits, select_habit, delete_habit, complete_habit
from core.bosses import add_boss, show_bosses, select_boss, delete_boss, complete_boss
from core.skills import show_skills, select_skill, rename_skill
from utils.ui import show_dashboard, show_menu, show_title
player, tasks, habits, bosses, skills = load_data()

def main():
    player["level"] = get_player_level(skills)
    check_daily_reset(player, habits)
    while True:
        show_dashboard(player, skills)

        choice = input("Select an option: ")
        if choice == "1":
            while True:
                show_menu("task")
                action = input("Select an option: ")
                if action == "1":
                    show_tasks(tasks, skills)

                elif action == "2":
                    add_task(tasks, skills)

                elif action == "3":
                    delete_task(tasks, skills)
                    
                elif action == "4":
                    complete_task(tasks, skills, player)
                
                elif action == "5":
                    break

                else:                   
                    print("Invalid option")
                    continue

            save_data(player, tasks, habits, bosses, skills)

        elif choice == "2":
            while True:
                show_menu("habit")

                action = input("Select an option: ")
                if action == "1":
                    show_habits(habits, skills)
                    
                elif action == "2":
                    add_habit(habits, skills)
                    
                elif action == "3":
                    delete_habit(habits, skills)

                elif action == "4":
                    complete_habit(habits, skills, player)

                elif action == "5":
                    break

                else:
                    print("Invalid option")
                    continue                   
            save_data(player, tasks, habits, bosses, skills)
            
        elif choice == "3":
            while True:
                show_menu("boss")

                action = input("Select an option: ")
                if action == "1":
                    show_bosses(bosses, skills)
                elif action == "2":
                    add_boss(bosses, skills)
                elif action == "3":
                    delete_boss(bosses, skills)

                elif action == "4":
                    complete_boss(bosses, skills, player)

                elif action == "5":
                    break
                else:
                    print("Invalid option")
                    continue

            save_data(player, tasks, habits, bosses, skills)
        
        elif choice == "4":
            while True:             
                show_title("Skills")
                print("1. Show skills")
                print("2. Rename skill")
                print("3. back")

                action = input("Select an option: ")
                if action == "1":
                   show_skills(skills)
                    
                elif action == "2":
                   rename_skill(skills)

                elif action == "3":
                   break

                else:
                    print("Invalid option")
                    continue                   
            save_data(player, tasks, habits, bosses, skills)

        elif choice == "5":
            save_data(player, tasks, habits, bosses, skills)
            print("Goodbye!")
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()  

