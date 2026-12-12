import random
#Class selection area - Aiden
#has to generate a name, and a kit

# player_health = 0
# basedamage = 0
# kithealth =0
# kitspeed=0
# base_kit_defence=0
# name = input(str("Enter username: "))
    
    
# def brawler():
#     status = []
#     basedamage = 40
#     kithealth = 100
#     kitspeed=10
#     base_kit_defence = 10
#     status = [basedamage, kithealth, kitspeed,base_kit_defence]
#     return(status)

# def mage():
#     status = []
#     basedamage = 30
#     kithealth = 80
#     kitspeed = 12
#     base_kit_defence = 5
#     status = [basedamage, kithealth, kitspeed,base_kit_defence]
#     return(status)

# def doctor():
#     status = []
#     basedamage = 19
#     kithealth = 75
#     kitspeed=8
#     base_kit_defence = 3
#     status = [basedamage, kithealth, kitspeed,base_kit_defence]
#     return(status)

# def tank():
#     status = []
#     basedamage = 25
#     kithealth = 150
#     kitspeed=6
#     base_kit_defence = 11
#     status = [basedamage, kithealth, kitspeed,base_kit_defence]
#     return(status)

# pickedclass = False
# classy = ""
# while pickedclass == False:
#     print("Classes: Brawler, Mage, Doctor, Tank")
#     classy = input("Pick your class: ")
#     if classy == "Brawler":
#         kit_status = brawler()
#         basedamage = kit_status[0]
#         kithealth = kit_status[1]
#         kit_speed = kit_status[2]
#         base_defense = kit_status[3]
#         pickedclass = True
#     elif classy == "Mage":
#         kit_status = mage()
#         basedamage = kit_status[0]
#         kithealth = kit_status[1]
#         kit_speed = kit_status[2]
#         base_defense = kit_status[3]
#         pickedclass = True
#     elif classy == "Doctor":
#         kit_status = doctor()
#         basedamage = kit_status[0]
#         kithealth = kit_status[1]
#         kit_speed = kit_status[2]
#         base_defense = kit_status[3]
#         pickedclass = True
#     elif classy == "Tank":
#         kit_status = tank()
#         basedamage = kit_status[0]
#         kithealth = kit_status[1]
#         kit_speed = kit_status[2]
#         base_defense = kit_status[3]
#         pickedclass = True

classes = ["Brawler", "Mage", "Doctor", "Tank"]

class_stats = [
    [40, 100, 10, 10],
    [30, 80, 12, 5],
    [19, 75, 8, 3],
    [25, 150, 6, 11]
]

def choose_class(class_name):
    for i in range(len(classes)):
        if class_name == classes[i]:
            return class_stats[i]
    return None

name = input("Enter username: ")

pickedclass = False

while pickedclass == False:
    print("Classes: Brawler, Mage, Doctor, Tank")
    classy = input("Pick your class: ").title()

    kit_status = choose_class(classy)

    if kit_status != None:
        basedamage = kit_status[0]
        kithealth = kit_status[1]
        kit_speed = kit_status[2]
        base_defense = kit_status[3]

        pickedclass = True
    else:
        print("Invalid class. Try again.")


#Rotation area - Miles
#Miles portion

fight_list = ["Boss",]
boss_list = ["Slime", "Strider"]
def phase_turn(kit = "warrior",kit_name = "mika", max_kit_health = 100, kit_speed = 10, kit_attack = 40, base_kit_defence = 10):
    max_kit_defence = 100
    max_boss_health = 0
    boss_defence = 0
    boss_speed = 0
    boss_attack = 0
    boss = ""
    real_result_check = False
    while(real_result_check == False):
        result = str(input(kit_name + "'s turn. Fight, Check inventory, Or Rest."))
        if (result == "Fight"):
            real_result_check = True
            #print("fight selected")
            fight_upper_limit = len(fight_list)
            fight_select = one_in_num(fight_upper_limit)
    if (fight_list[fight_select] == "Boss"):
        #print("finding Boss")
        boss_upper_limit = len(boss_list)
        boss_select = one_in_num(boss_upper_limit)
        if(boss_list[boss_select] == "Slime"):
            print("Fighting Slime")
            max_boss_health = 150
            boss_defence = 10
            boss_speed = 5
            boss_attack = 20
            boss = "Slime"       
        if(boss_list[boss_select] == "Strider"):
            print("Fighting Strider")
            max_boss_health = 100
            boss_defence = 10
            boss_speed = 20
            boss_attack = 20
            boss = "Strider"
             
    current_boss_health = max_boss_health
    current_kit_health = max_kit_health
    kit_turn_status = []
    boss_turn_status = []
    boss_block_token = False
    kit_block_token = False
    while (current_boss_health > 0 and current_kit_health > 0):
        boss_defence_multiplier = 0
        kit_defence_multiplier = 0
        max_boss_defence = 100
        current_kit_defence = base_kit_defence
        current_boss_defence = boss_defence
        if (boss_speed > kit_speed):
            boss_turn_status = boss_fight_turn(boss,
                                               boss_attack,
                                               current_boss_health,max_boss_health,
                                               current_boss_defence, max_boss_defence,
                                               kit_name,
                                               kit_attack,
                                               current_kit_health,max_kit_health,
                                               kit_defence_multiplier,current_kit_defence,max_kit_defence,
                                               boss_block_token, kit_block_token)
            current_kit_health = boss_turn_status[8]
            current_boss_defence = boss_turn_status[4]
            max_kit_defence = boss_turn_status[12]
            boss_attack = boss_turn_status[1]
            current_boss_health = boss_turn_status[2]
            max_boss_health = boss_turn_status[3]
            boss_block_token = boss_turn_status[13]
            kit_block_token = boss_turn_status[14]
            print(current_kit_health)
            if (current_boss_health <= 0 or current_kit_health <= 0):
                break
            kit_turn_status = kit_fight_turn(boss,
                                                   current_boss_health,
                                                   current_boss_defence,max_boss_defence,
                                                   kit_name,
                                                   kit_attack,
                                                   current_kit_health,max_kit_health,
                                                   boss_block_token,kit_block_token)
            current_boss_health = kit_turn_status[1]
            current_boss_defence = kit_turn_status[2]
            max_boss_defence = kit_turn_status[3]
            kit_attack = kit_turn_status[5]
            current_kit_health = kit_turn_status[6]
            max_kit_health = kit_turn_status[7]
            boss_block_token = kit_turn_status[8]
            kit_block_token = kit_turn_status[9]
            if (current_boss_health <= 0 or current_kit_health <= 0):
                break
        else:
            kit_turn_status = kit_fight_turn(boss,
                                                   current_boss_health,
                                                   current_boss_defence,max_boss_defence,
                                                   kit_name,
                                                   kit_attack,
                                                   current_kit_health,max_kit_health,
                                                   boss_block_token,kit_block_token)
            current_boss_health = kit_turn_status[1]
            current_boss_defence = kit_turn_status[2]
            max_boss_defence = kit_turn_status[3]
            kit_attack = kit_turn_status[5]
            current_kit_health = kit_turn_status[6]
            max_kit_health = kit_turn_status[7]
            boss_block_token = kit_turn_status[8]
            kit_block_token = kit_turn_status[9]
            if (current_boss_health <= 0 or current_kit_health <= 0):
                break
            boss_turn_status = boss_fight_turn(boss,
                                               boss_attack,
                                               current_boss_health,max_boss_health,
                                               current_boss_defence, max_boss_defence,
                                               kit_name,
                                               kit_attack,
                                               current_kit_health,max_kit_health,
                                               kit_defence_multiplier,current_kit_defence,max_kit_defence,
                                               boss_block_token, kit_block_token)
            current_kit_health = boss_turn_status[8]
            current_boss_defence = boss_turn_status[4]
            max_kit_defence = boss_turn_status[12]
            boss_attack = boss_turn_status[1]
            current_boss_health = boss_turn_status[2]
            max_boss_health = boss_turn_status[3]
            boss_block_token = boss_turn_status[13]
            kit_block_token = boss_turn_status[14]
            print(current_kit_health)
            if (current_boss_health <= 0 or current_kit_health <= 0):
                break
    return

def one_in_num(upper_limit):
    index_number = (random.randint(1,upper_limit) - 1)
    return index_number

def kit_fight_turn(boss,
                      boss_health,
                      current_boss_defence,max_boss_defence,
                      player,
                      player_attack,
                      current_player_health,player_health,
                      boss_block_token, kit_block_token
                      ):
    status = []
    real_choice_check = False
    player_choice = input("Rest, Attack, or Block ")
    if (player_choice == "Block"):
        real_choice_check = True
        kit_block_token = True
        print(str(player) + " selected block")
    if (player_choice == "Attack"):
        real_choice_check = True
        print(str(player) + " selected fight")
        if(boss_block_token == True):
            boss_defence_multiplier = max_boss_defence - 70
            boss_block_token = False
        else:
            boss_defence_multiplier = max_boss_defence - current_boss_defence
        if (0 >= (boss_health - int(player_attack * (boss_defence_multiplier/100)))):
            boss_health = 0
            print(str(boss)+" has been defeted")
        else:
            boss_health -= int(player_attack * (boss_defence_multiplier/100))
            print(boss +  " is at " + str(boss_health) + " HP") 
    if (player_choice == "Rest"):
        real_choice_check = True
        print(str(player) +" selected rest")
        if (int(player_health * .1) + current_player_health > player_health):
            current_player_health = player_health
            print("max health reached")
        else:
            current_player_health += int(player_health *.1)
            print("healed "+ str(player_health *.1)+" health. " + str(current_player_health) + "/" +str(player_health)+ " health.")
    if (real_choice_check == False):
        print(str(player) + ", next time, input a real move")
    status = [boss,boss_health,current_boss_defence, max_boss_defence, player, player_attack, current_player_health, player_health,boss_block_token,kit_block_token]
    return status
def boss_fight_turn(boss,
                    boss_attack,
                    current_boss_health,max_boss_health,
                    current_boss_defence, max_boss_defence,
                    player,
                    player_attack,
                    current_player_health,max_kit_health,
                    kit_defence_multiplier,current_kit_defence,max_kit_defence,
                    boss_block_token,kit_block_token):
    status = []
    rest_added = False
    chance_list = ["attack", "block", "block"]
    if ((current_boss_health < max_boss_health * .2) and rest_added == False):
        chance_list.append("rest")
        rest_added = True
    if ((current_boss_health > max_boss_health *.5) and rest_added == True):
        for chance in chance_list:
            if (chance == "rest"):
                chance_list.remove(chance)
                rest_added = False
    choice = random.choice(chance_list)
    if(choice == "rest"):
        print(str(boss)+ " selected rest")
        if((current_boss_health + (max_boss_health * .25)) > max_boss_health):
            current_boss_health = max_boss_health
            print("boss is at maximum HP")
        else:
            current_boss_health += (max_boss_health * .25)
            print(str(boss) + " recovered " + str(max_boss_health * .25)+ " HP. " + str(boss) + " is at " + str(current_boss_health) + " HP.")
    if(choice == "attack"):
        print(str(boss) + " selected fight")
        if(kit_block_token == True):
            kit_defence_multiplier = max_kit_defence - 70
            kit_block_token = False
        else:
            kit_defence_multiplier = max_kit_defence - current_kit_defence
        if (0 >= (current_player_health - int(boss_attack * (kit_defence_multiplier/100)))):
            current_player_health = 0
            print(str(player)+" has been defeted")
        else:
            current_player_health -= int(boss_attack * (kit_defence_multiplier/100))
            print(str(player) +  " is at " + str(current_player_health) + " HP")
    if(choice == "block"):
        print(str(boss) + " selected block")
        boss_block_token = True
    status = [boss,
              boss_attack,
              current_boss_health,max_boss_health,
              current_boss_defence,max_boss_defence,
              player, 
              player_attack,
              current_player_health,max_kit_health,
              kit_defence_multiplier,current_kit_defence, max_kit_defence,
              boss_block_token,kit_block_token]
    return status
phase_turn(classy, name,kithealth, kit_speed,basedamage,base_defense)
