import random

# === Data Definitions ===

CLASSES = {
    "Warrior": {
        "base_stats": {"HP": 120, "MP": 30, "Attack": 15, "Defense": 10, "Speed": 8, "Magic": 5},
        "moves": ["Slash", "Shield Block", "Berserk", "Power Strike", "Taunt"],
    },
    "Mage": {
        "base_stats": {"HP": 80, "MP": 100, "Attack": 7, "Defense": 6, "Speed": 9, "Magic": 18},
        "moves": ["Fireball", "Heal", "Arcane Blast", "Ice Shard", "Lightning Bolt"],
    },
    "Rogue": {
        "base_stats": {"HP": 100, "MP": 40, "Attack": 12, "Defense": 8, "Speed": 15, "Magic": 8},
        "moves": ["Backstab", "Poison Dart", "Evade", "Shadow Strike", "Steal"],
    },
}

MOVES = {
    "Slash": {"type": "Attack", "power": 15, "mp_cost": 0},
    "Shield Block": {"type": "Defense", "power": 10, "mp_cost": 5},
    "Berserk": {"type": "Attack", "power": 25, "mp_cost": 10},
    "Power Strike": {"type": "Attack", "power": 22, "mp_cost": 8},
    "Taunt": {"type": "Defense", "power": 0, "mp_cost": 4, "effect": "taunt"},

    "Fireball": {"type": "Magic", "power": 20, "mp_cost": 10},
    "Heal": {"type": "Heal", "power": 20, "mp_cost": 8},
    "Arcane Blast": {"type": "Magic", "power": 30, "mp_cost": 15},
    "Ice Shard": {"type": "Magic", "power": 18, "mp_cost": 7, "effect": "slow"},
    "Lightning Bolt": {"type": "Magic", "power": 25, "mp_cost": 12},

    "Backstab": {"type": "Attack", "power": 18, "mp_cost": 5},
    "Poison Dart": {"type": "Attack", "power": 12, "mp_cost": 7, "effect": "poison"},
    "Evade": {"type": "Defense", "power": 0, "mp_cost": 5, "effect": "evade"},
    "Shadow Strike": {"type": "Attack", "power": 20, "mp_cost": 8},
    "Steal": {"type": "Utility", "power": 0, "mp_cost": 6, "effect": "steal"},

    "Punch": {"type": "Attack", "power": 10, "mp_cost": 0},
    "Kick": {"type": "Attack", "power": 13, "mp_cost": 0},
}

ITEMS = {
    "Potion": {"type": "Heal", "restore": 30, "cost": 15},
    "MP Potion": {"type": "Restore MP", "restore": 20, "cost": 20},
    "Antidote": {"type": "Cure", "effect": "poison", "cost": 10},
    "Attack Boost": {"type": "Buff", "stat": "Attack", "amount": 5, "cost": 30},
    "Defense Boost": {"type": "Buff", "stat": "Defense", "amount": 5, "cost": 30},
}

ENEMIES = [
    {"name": "Goblin", "stats": {"HP": 50, "Attack": 10, "Defense": 5, "Speed": 7, "Magic": 3}, "moves": ["Slash", "Punch"]},
    {"name": "Skeleton", "stats": {"HP": 60, "Attack": 12, "Defense": 6, "Speed": 6, "Magic": 5}, "moves": ["Slash", "Kick"]},
    {"name": "Slime", "stats": {"HP": 45, "Attack": 8, "Defense": 3, "Speed": 5, "Magic": 2}, "moves": ["Poison Dart"]},
]

BOSSES = [
    {"name": "Dragon", "stats": {"HP": 180, "Attack": 25, "Defense": 18, "Speed": 12, "Magic": 20}, "moves": ["Fireball", "Berserk", "Punch"]},
    {"name": "Necromancer", "stats": {"HP": 120, "Attack": 12, "Defense": 10, "Speed": 10, "Magic": 35}, "moves": ["Arcane Blast", "Heal", "Ice Shard"]},
    {"name": "Assassin Lord", "stats": {"HP": 100, "Attack": 30, "Defense": 12, "Speed": 20, "Magic": 8}, "moves": ["Backstab", "Evade", "Shadow Strike"]},
]

STAT_LIST = ["HP", "MP", "Attack", "Defense", "Speed", "Magic"]

# === Game Classes ===

class Character:
    def __init__(self, name, char_class, stats, moves):
        self.name = name
        self.char_class = char_class
        self.stats = stats.copy()
        self.max_stats = stats.copy()
        self.moves = moves
        self.level = 1
        self.exp = 0
        self.stat_points = 0
        self.status_effects = {}
        self.inventory = {"Potion": 2, "MP Potion": 1}
        self.gold = 50

    def is_alive(self):
        return self.stats["HP"] > 0

    def display(self):
        print(f"\n{self.name} ({self.char_class}) - Lv.{self.level} | Gold: {self.gold}")
        for stat in STAT_LIST:
            print(f"{stat}: {self.stats[stat]}/{self.max_stats[stat]}")
        print("Status Effects:", self.status_effects if self.status_effects else "None")
        print("Inventory:", {k: v for k, v in self.inventory.items() if v > 0})

    def get_available_moves(self):
        return self.moves

    def apply_effects(self):
        # Poison effect
        if "poison" in self.status_effects:
            dmg = self.status_effects["poison"]
            self.stats["HP"] -= dmg
            print(f"{self.name} takes {dmg} poison damage!")
            if self.stats["HP"] < 0:
                self.stats["HP"] = 0

    def level_up(self):
        self.level += 1
        self.stat_points += 5
        print(f"\n{self.name} leveled up to {self.level}! You have {self.stat_points} stat points to assign.")

    def assign_stat_points(self):
        while self.stat_points > 0:
            print(f"\nStat points left: {self.stat_points}")
            for i, stat in enumerate(STAT_LIST):
                print(f"{i+1}. {stat}")
            choice = input("Choose a stat to add a point to (number): ")
            if choice.isdigit() and 1 <= int(choice) <= len(STAT_LIST):
                stat = STAT_LIST[int(choice)-1]
                self.stats[stat] += 1
                self.max_stats[stat] += 1
                self.stat_points -= 1
            else:
                print("Invalid choice.")

    def gain_exp(self, amount):
        self.exp += amount
        while self.exp >= self.level * 10:
            self.exp -= self.level * 10
            self.level_up()
            self.assign_stat_points()

    def use_item(self):
        usable_items = {k: v for k, v in self.inventory.items() if v > 0}
        if not usable_items:
            print("No usable items!")
            return False
        print("\nInventory:")
        for i, (item, count) in enumerate(usable_items.items()):
            print(f"{i+1}. {item} x{count} - {ITEMS[item]}")
        choice = input("Use which item? (number, or enter to cancel): ")
        if not choice:
            return False
        if choice.isdigit() and 1 <= int(choice) <= len(usable_items):
            item = list(usable_items.keys())[int(choice)-1]
            self.apply_item(item)
            self.inventory[item] -= 1
            return True
        else:
            print("Invalid choice.")
            return False

    def apply_item(self, item):
        itm = ITEMS[item]
        if itm["type"] == "Heal":
            self.stats["HP"] = min(self.max_stats["HP"], self.stats["HP"] + itm["restore"])
            print(f"{self.name} healed {itm['restore']} HP!")
        elif itm["type"] == "Restore MP":
            self.stats["MP"] = min(self.max_stats["MP"], self.stats["MP"] + itm["restore"])
            print(f"{self.name} restored {itm['restore']} MP!")
        elif itm["type"] == "Cure":
            if itm["effect"] in self.status_effects:
                del self.status_effects[itm["effect"]]
                print(f"{itm['effect']} cured!")
            else:
                print(f"{self.name} wasn't affected by {itm['effect']}.")
        elif itm["type"] == "Buff":
            self.stats[itm["stat"]] += itm["amount"]
            print(f"{self.name}'s {itm['stat']} increased by {itm['amount']}!")

# === Helper: Print Battle Status for Player and Enemy ===

def print_status(player, enemy):
    # Print both player and enemy health/mana
    print("\n===== Battle Status =====")
    print(f"{player.name} (You)    | HP: {player.stats['HP']}/{player.max_stats['HP']}   MP: {player.stats['MP']}/{player.max_stats['MP']}")
    print(f"{enemy['name']} (Enemy) | HP: {enemy['stats']['HP']}/{enemy['stats'].get('max_HP', enemy['stats']['HP'])}   MP: {enemy['stats'].get('MP', 0)}/{enemy['stats'].get('max_MP', enemy['stats'].get('MP', 0))}")
    print("="*30)

# === Enemy Generation ===

def generate_enemy(is_boss=False):
    base = random.choice(BOSSES if is_boss else ENEMIES)
    name_suffixes = ["the Fierce", "the Weak", "the Quick", "the Cunning", "the Ancient", "the Cruel", "the Bold"]
    name = base['name']
    if random.random() < 0.5:
        name += " " + random.choice(name_suffixes)
    stats = base['stats'].copy()
    # Provide MP for enemies with magic moves; else 0
    stats["MP"] = stats.get("MP", stats.get("Magic", 0) * 4)
    for stat in list(stats):
        if stat == "HP":
            stats[stat] += random.randint(-10, 30) if is_boss else random.randint(-5, 10)
        elif stat in ["Attack", "Magic"]:
            stats[stat] += random.randint(-2, 5)
        elif stat in ["Defense", "Speed"]:
            stats[stat] += random.randint(-1, 3)
        if stats[stat] < 1:
            stats[stat] = 1
    stats["max_HP"] = stats["HP"]
    stats["max_MP"] = stats.get("MP", 0)
    moves = random.sample(base['moves'], k=min(len(base['moves']), random.randint(1, len(base['moves']))))
    return {
        "name": name,
        "stats": stats,
        "moves": moves,
        "status_effects": {},
        "gold": random.randint(20, 60) if is_boss else random.randint(5, 30)
    }

def choose_enemy():
    print("\nFight options:")
    print("1. Regular Enemy")
    print("2. Boss")
    while True:
        choice = input("Fight a (1) Regular Enemy or (2) Boss? ")
        if choice == "1":
            return generate_enemy(False)
        elif choice == "2":
            return generate_enemy(True)
        else:
            print("Invalid choice.")

# === Battle System ===

def player_turn(player, enemy):
    print_status(player, enemy)
    player.display()
    print("\nYour turn:")
    print("1. Use Move")
    print("2. Use Item")
    while True:
        action_choice = input("Choose action (1/2): ")
        if action_choice == "2":
            if player.use_item():
                break
            else:
                continue
        elif action_choice == "1":
            moves = player.get_available_moves()
            print("\nChoose your move:")
            for i, move in enumerate(moves):
                mv = MOVES[move]
                print(f"{i+1}. {move} (Type: {mv['type']}, Power: {mv['power']}, MP Cost: {mv['mp_cost']})")
            choice = input("Enter move number: ")
            if choice.isdigit() and 1 <= int(choice) <= len(moves):
                move = moves[int(choice)-1]
                move_info = MOVES[move]
                if player.stats["MP"] < move_info["mp_cost"]:
                    print("Not enough MP!")
                    continue
                player.stats["MP"] -= move_info["mp_cost"]
                dmg = 0
                if move_info["type"] == "Attack":
                    dmg = max(0, move_info["power"] + player.stats["Attack"] - enemy["stats"]["Defense"])
                    enemy["stats"]["HP"] -= dmg
                    print(f"{player.name} used {move}! Deals {dmg} damage.")
                elif move_info["type"] == "Magic":
                    dmg = max(0, move_info["power"] + player.stats["Magic"] - enemy["stats"]["Defense"])
                    enemy["stats"]["HP"] -= dmg
                    print(f"{player.name} used {move}! Deals {dmg} magic damage.")
                elif move_info["type"] == "Heal":
                    heal = move_info["power"] + player.stats["Magic"]
                    player.stats["HP"] = min(player.max_stats["HP"], player.stats["HP"] + heal)
                    print(f"{player.name} heals for {heal} HP!")
                elif move_info["type"] == "Defense":
                    player.stats["Defense"] += move_info["power"]
                    print(f"{player.name} increases defense by {move_info['power']}!")
                elif move_info["type"] == "Utility":
                    if move_info.get("effect") == "steal":
                        gold_stolen = random.randint(5, 15)
                        enemy["gold"] = enemy.get("gold", 0)
                        stolen = min(gold_stolen, enemy["gold"])
                        player.gold += stolen
                        enemy["gold"] -= stolen
                        print(f"{player.name} steals {stolen} gold!")
                # Effects
                if "effect" in move_info:
                    if move_info["effect"] == "poison":
                        enemy["status_effects"]["poison"] = 5
                        print(f"{enemy['name']} is poisoned!")
                    elif move_info["effect"] == "evade":
                        player.status_effects["evade"] = True
                        print(f"{player.name} prepares to evade the next attack!")
                    elif move_info["effect"] == "taunt":
                        enemy["status_effects"]["taunt"] = True
                        print(f"{enemy['name']} is taunted!")
                    elif move_info["effect"] == "slow":
                        enemy["stats"]["Speed"] = max(1, enemy["stats"]["Speed"] - 2)
                        print(f"{enemy['name']}'s speed is reduced!")
                break
            else:
                print("Invalid choice.")
        else:
            print("Invalid choice.")

def enemy_turn(enemy, player):
    print_status(player, enemy)
    move = random.choice(enemy["moves"])
    move_info = MOVES[move]
    if move_info["mp_cost"] > 0 and enemy["stats"].get("MP", 0) < move_info["mp_cost"]:
        print(f"{enemy['name']} tried to use {move} but didn't have enough MP!")
        return
    else:
        enemy["stats"]["MP"] = enemy["stats"].get("MP", 0) - move_info["mp_cost"]
    dmg = 0
    if move_info["type"] == "Attack":
        dmg = max(0, move_info["power"] + enemy["stats"]["Attack"] - player.stats["Defense"])
        # Evade check
        if player.status_effects.get("evade"):
            print(f"{player.name} evaded the attack!")
            player.status_effects.pop("evade", None)
        else:
            player.stats["HP"] -= dmg
            print(f"{enemy['name']} used {move}! Deals {dmg} damage.")
    elif move_info["type"] == "Magic":
        dmg = max(0, move_info["power"] + enemy["stats"].get("Magic", 0) - player.stats["Defense"])
        player.stats["HP"] -= dmg
        print(f"{enemy['name']} used {move}! Deals {dmg} magic damage.")
    # Effects
    if "effect" in move_info:
        if move_info["effect"] == "poison":
            player.status_effects["poison"] = 5
            print(f"{player.name} is poisoned!")
        elif move_info["effect"] == "evade":
            enemy["status_effects"]["evade"] = True
            print(f"{enemy['name']} prepares to evade!")
        elif move_info["effect"] == "slow":
            player.stats["Speed"] = max(1, player.stats["Speed"] - 2)
            print(f"{player.name}'s speed is reduced!")

# === Shop System ===

def shop(player):
    print("\nWelcome to the Shop!")
    print(f"You have {player.gold} Gold.")
    for i, (item, info) in enumerate(ITEMS.items()):
        print(f"{i+1}. {item}: {info} (Cost: {info['cost']} gold)")
    print("0. Exit shop")
    while True:
        choice = input("Buy which item? (number): ")
        if choice == "0":
            break
        if choice.isdigit() and 1 <= int(choice) <= len(ITEMS):
            item = list(ITEMS.keys())[int(choice)-1]
            cost = ITEMS[item]["cost"]
            if player.gold >= cost:
                player.gold -= cost
                player.inventory[item] = player.inventory.get(item, 0) + 1
                print(f"Bought {item}!")
            else:
                print("Not enough gold.")
        else:
            print("Invalid choice.")

def choose_class():
    print("\nChoose your class:")
    for i, (cls, info) in enumerate(CLASSES.items()):
        print(f"{i+1}. {cls}: {info['base_stats']}")
    while True:
        choice = input("Enter class number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(CLASSES):
            cls = list(CLASSES.keys())[int(choice)-1]
            return cls
        else:
            print("Invalid choice.")

# === Main Loop ===

def main():
    print("=== Welcome to Turn-Based RPG ===")
    name = input("Enter your character's name: ")
    cls = choose_class()
    stats = CLASSES[cls]["base_stats"]
    moves = CLASSES[cls]["moves"]
    player = Character(name, cls, stats, moves)

    while True:
        print("\n--- Main Menu ---")
        print("1. Fight")
        print("2. Shop")
        print("3. Inventory")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            enemy = choose_enemy()
            # Battle loop
            while player.is_alive() and enemy["stats"]["HP"] > 0:
                player.apply_effects()
                if player.stats["Speed"] >= enemy["stats"]["Speed"]:
                    player_turn(player, enemy)
                    if enemy["stats"]["HP"] <= 0:
                        print(f"{enemy['name']} is defeated!")
                        gain_gold = enemy.get("gold", 10)
                        player.gain_exp(10 if gain_gold < 40 else 25)
                        player.gold += gain_gold
                        print(f"You gained {gain_gold} gold!")
                        break
                    enemy_turn(enemy, player)
                else:
                    enemy_turn(enemy, player)
                    if player.stats["HP"] <= 0:
                        print(f"{player.name} has been defeated. Game Over!")
                        return
                    player_turn(player, enemy)
                if player.stats["HP"] <= 0:
                    print(f"{player.name} has been defeated. Game Over!")
                    return
            print("\nBattle ended!")
            player.display()
        elif choice == "2":
            shop(player)
        elif choice == "3":
            player.display()
        elif choice == "4":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()