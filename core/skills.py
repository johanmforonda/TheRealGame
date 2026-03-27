from core.player import get_player_level, check_level_up  
import utils.helpers as helpers

def rename_skill(skills):
    skill = select_skill(skills)
    if skill is None:
        print("No skills")
        return

    new_name = input("New skill name: ")
    skill["name"] = new_name
    print("Skill renamed")

def show_skills(skills):
    print("Skills:")
    for idx, skill in enumerate(skills, 1):
        print(f"{idx}. {skill['name']} - Level {skill['level']} - (XP: {skill['xp']})")   

def select_skill(skills):
    if not skills:
        print("No skills found.")
        return None

    show_skills(skills)
    select = helpers.select_from_list("Select a skill: ", skills)
    return select

def add_xp(skill, amount,):
    skill["xp"] += amount
    xp_needed = skill["level"] * 50
    while True:
        if skill["xp"] >= xp_needed:
            skill["xp"] -= xp_needed
            skill["level"] += 1
        else:
            break
        print(f"Congratulations! Your {skill['name']} skill leveled up to level {skill['level']}!")

def get_skill_by_id(skills, skill_id):
    for skill in skills:
        if skill["id"] == skill_id:
            return skill
    return None