def show_dashboard(player, skills):
    print("\n" + "═" * 30)
    print(f" {player['name']} — Level {player['level']}")
    print("═" * 30)

    print("\n📊 Skills")
    for skill in skills:
        xp_needed = skill["level"] * 50
        print(f"• {skill['name'].capitalize():<10} Lv {skill['level']} ({skill['xp']}/{xp_needed})")

    print("\n" + "─" * 30)
    print("1. Tasks")
    print("2. Habits")
    print("3. Bosses")
    print("4. Skills")
    print("5. Exit")
    print("")

def show_menu(title):
    show_title(title)
    print("1. Show")
    print("2. Add")
    print("3. Delete")
    print("4. Complete")
    print("5. Back")
    print("")

def show_title(title):
    print("\n" + "═" * 30)
    print(f" {title.upper()}")
    print("═" * 30)