import random

class DungeonGame:
    def __init__(self):
        self.hp = 100
        self.gold = 0
        self.has_key = False
        self.rooms_cleared = 0

    def show_status(self):
        key_status = "yes" if self.has_key else "no"
        print(f"\n<< HP:- {self.hp} >> << gold:- {self.gold} >> << exit Key:- {key_status} >>")

    def explore_room(self):
        self.rooms_cleared += 1
        event = random.choice(["treasure!", "monster!!", "potion", "key"])

        if event == "treasure":
            found = random.randint(15, 40)
            self.gold += found
            print(f"you found an old chest with {found} gold coins!!, hoo! hoo!")

        elif event == "potion":
            heal = min(25, 100 - self.hp)
            self.hp += heal
            print(f"you drank a healing potion and recovered {heal} HP, happy! happy!")

        elif event == "key":
            if not self.has_key:
                self.has_key = True
                print("you discovered the Iron Exit key hidden under a stone!! , ooh yeah!!")
            else:
                self.gold += 20
                print("you found 20 extra gold coins in an empty shrine...")

        elif event == "monster":
            damage = random.randint(15, 35)
            self.hp -= damage
            print(f"a shadow goblin ambushed you! you lost {damage} HP, you gotta be play safe!")

    def play(self):
        print("<<< WELCOME TO DUNGEON ESCAPE >>>")
        print("find the Iron Exit key and survive to escape!!, good luck!")

        while self.hp > 0:
            self.show_status()
            choice = input("choose:- [1] Explore next room  [2] Open Exit Door:- ").strip()

            if choice == "1":
                self.explore_room()
            elif choice == "2":
                if self.has_key:
                    print(f"\nYou ESCAPED in {self.rooms_cleared} rooms with {self.gold} gold!!, congrats mate!!")
                    return
                else:
                    print("the Exit Door is locked! Keep exploring to find the key, try hard bro!")
            else:
                print("invalid choice. type 1 or 2.")

        print("\nGame Over! you ran out of HP in the dungeon, go get some water bro!!")

if __name__ == "__main__":        
    game = DungeonGame()
    game.play()             # how many coins did you won ? lemme know in the comment !

