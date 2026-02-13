import random
import json
import os
from datetime import datetime

class Weapon:
    def __init__(self, name, min_damage, max_damage, has_crit=True):
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.has_crit = has_crit
    
    def get_damage(self):
        damage = random.randint(self.min_damage, self.max_damage)
        if self.has_crit and random.random() < 0.2:
            damage *= 2
            print("💥 КРИТИЧЕСКИЙ УДАР! x2")
        return damage

class Player:
    def __init__(self, name):
        self.name = name
        self.quest_progress = 0
        self.weapon = Weapon("Рука", 1, 5)
        self.health = 100
    
    def __str__(self):
        return f"{self.name} | Квест: {self.quest_progress}/3 | Оружие: {self.weapon.name}"

class Game:
    def __init__(self):
        self.weapons = {
            'hand': Weapon("Рука", 1, 5),
            'sword': Weapon("Меч", 7, 18)
        }
        
        self.player1 = Player("Player_1")
        self.player2 = Player("Player_2")
        self.current_player = self.player1
        
        self.save_dir = "saves"
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
    
    def attack(self):
        damage = self.current_player.weapon.get_damage()
        print(f"⚡ {self.current_player.name} нанес {damage} урона ({self.current_player.weapon.name})")
    
    def equip_sword(self):
        self.current_player.weapon = self.weapons['sword']
        print(f"⚔️ {self.current_player.name} экипировал Меч")
        
        # Прогресс квеста для конкретного игрока
        if self.current_player.quest_progress == 0:
            self.current_player.quest_progress = 1
            print(f"🎯 Квест step0 выполнен! Прогресс: 1/3")
    
    def equip_hand(self):
        self.current_player.weapon = self.weapons['hand']
        print(f"✊ {self.current_player.name} экипировал Руку")
    
    def switch_player(self):
        self.current_player = self.player2 if self.current_player == self.player1 else self.player1
        print(f"🔄 Текущий игрок: {self.current_player}")
    
    def save_game(self):
        save_name = input("Введите название сохранения: ").strip()
        if not save_name:
            save_name = f"save_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        save_data = {
            'name': save_name,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'player_name': self.current_player.name,
            'quest_progress': self.current_player.quest_progress,
            'weapon': self.current_player.weapon.name,
            'health': self.current_player.health
        }
        
        player_save_dir = os.path.join(self.save_dir, self.current_player.name)
        if not os.path.exists(player_save_dir):
            os.makedirs(player_save_dir)
        
        filename = os.path.join(player_save_dir, f"{save_name}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(save_data, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Игра сохранена как '{save_name}'")
    
    def show_saves(self):
        player_save_dir = os.path.join(self.save_dir, self.current_player.name)
        
        if not os.path.exists(player_save_dir):
            print("📁 Нет сохранений")
            return
        
        saves = [f for f in os.listdir(player_save_dir) if f.endswith('.json')]
        
        if not saves:
            print("📁 Нет сохранений")
            return
        
        print(f"\n📂 Сохранения для {self.current_player.name}:")
        print("-" * 50)
        
        for i, save_file in enumerate(saves, 1):
            with open(os.path.join(player_save_dir, save_file), 'r', encoding='utf-8') as f:
                save_data = json.load(f)
            print(f"{i}. {save_data['name']} | {save_data['date']} | Квест: {save_data['quest_progress']}/3")
        
        return saves
    
    def load_save(self, save_index):
        player_save_dir = os.path.join(self.save_dir, self.current_player.name)
        saves = [f for f in os.listdir(player_save_dir) if f.endswith('.json')]
        
        if 0 <= save_index < len(saves):
            filename = os.path.join(player_save_dir, saves[save_index])
            with open(filename, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
            
            self.current_player.quest_progress = save_data['quest_progress']
            self.current_player.health = save_data['health']
            self.current_player.weapon = self.weapons['sword'] if save_data['weapon'] == 'Меч' else self.weapons['hand']
            
            print(f"📂 Загружено сохранение '{save_data['name']}'")
            print(f"   Прогресс: {save_data['quest_progress']}/3, Здоровье: {save_data['health']}")

def main():
    game = Game()
    
    commands = {
        '1': ('Атаковать', game.attack),
        '2': ('Экипировать меч', game.equip_sword),
        '3': ('Экипировать руку', game.equip_hand),
        '4': ('Сменить игрока', game.switch_player),
        '5': ('Сохранить игру', game.save_game),
        '6': ('Показать сохранения', game.show_saves),
        '7': ('Загрузить сохранение', lambda: game.load_save(int(input("Номер сохранения: ")) - 1)),
        '0': ('Выход', None)
    }
    
    print("=" * 50)
    print("🎮 RPG QUEST SYSTEM")
    print("=" * 50)
    
    while True:
        print(f"\n👤 Текущий игрок: {game.current_player}")
        print("\nДоступные действия:")
        for key, (desc, _) in commands.items():
            print(f"{key}. {desc}")
        
        choice = input("\nВыберите действие: ").strip()
        
        if choice == '0':
            print("👋 До свидания!")
            break
        elif choice in commands:
            try:
                commands[choice][1]()
            except Exception as e:
                print(f"❌ Ошибка: {e}")
        else:
            print("❌ Неверный выбор!")

if __name__ == "__main__":
    main()