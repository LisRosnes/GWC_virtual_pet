import random

# ----- CONFIG -----
MAX_STAT = 10
MIN_STAT = 0


class Pet:
    """A virtual pet that needs care and attention!"""
    
    def __init__(self, name, species):
        """Initialize a new pet with a name and species."""
        self.name = name
        self.species = species
        self.hunger = 5      # 0 (full) .. 10 (starving)
        self.energy = 6      # 0 (exhausted) .. 10 (rested)
        self.happiness = 6   # 0 (sad) .. 10 (joyful)
        self.inventory = Inventory()
    
    def clamp_stat(self, value):
        """Keep stat values between MIN_STAT and MAX_STAT."""
        return max(MIN_STAT, min(MAX_STAT, value))
    
    def get_mood(self):
        """Calculate and return the pet's current mood."""
        avg = (MAX_STAT - self.hunger + self.energy + self.happiness) / 3
        if avg >= 8:
            return "is THRIVING! ✨"
        elif avg >= 5:
            return "seems okay 🙂"
        else:
            return "looks a little down 😿"
    
    def show_status(self):
        """Display the pet's current stats."""
        print("\n" + self.name + " the " + self.species + ":")
        print("  Hunger:     " + str(self.hunger) + " (lower is better)")
        print("  Energy:     " + str(self.energy))
        print("  Happiness:  " + str(self.happiness))
        print("  Inventory:  " + str(self.inventory.get_items()) + "\n")
        print(self.name + " " + self.get_mood())
    
    def eat(self):
        """Feed the pet if there's food available."""
        if self.inventory.has_item("snack"):
            self.inventory.remove_item("snack")
            self.hunger = self.clamp_stat(self.hunger - 3)
            self.happiness = self.clamp_stat(self.happiness + 1)
            print("You fed " + self.name + " a snack. Yum!")
        else:
            print("No snacks! Try 'forage' to find items.")
    
    def play_with_toy(self):
        """Play with the pet using a toy."""
        if self.inventory.has_item("ball"):
            self.happiness = self.clamp_stat(self.happiness + 2)
            self.energy = self.clamp_stat(self.energy - 2)
            self.hunger = self.clamp_stat(self.hunger + 1)
            print("You played fetch with " + self.name + "!")
        else:
            print("No toy to play with. Try 'forage'.")
    
    def take_nap(self):
        """Let the pet rest and recover energy."""
        self.energy = self.clamp_stat(self.energy + 3)
        self.hunger = self.clamp_stat(self.hunger + 1)
        print(self.name + " took a nap. 💤")
    
    def go_foraging(self):
        """Search for items to add to inventory."""
        found = random.choice(["snack", "ball", None])
        if found:
            self.inventory.add_item(found)
            print(self.name + " found a " + found + "!")
            self.happiness = self.clamp_stat(self.happiness + 1)
        else:
            print("Nothing found this time...")
    
    def pass_time(self):
        """Update stats as time passes."""
        self.hunger = self.clamp_stat(self.hunger + 1)
        self.energy = self.clamp_stat(self.energy - 1)
        self.happiness = self.clamp_stat(self.happiness - 1)
    
    def is_alive(self):
        """Check if the pet is still okay."""
        if self.hunger >= MAX_STAT:
            print(self.name + " is starving. Game over.")
            return False
        if self.energy <= MIN_STAT:
            print(self.name + " collapsed from exhaustion. Game over.")
            return False
        if self.happiness <= MIN_STAT:
            print(self.name + " is too unhappy to continue. Game over.")
            return False
        return True


class Inventory:
    """Manages the pet's collection of items."""
    
    def __init__(self):
        """Create a new inventory with starting items."""
        self.items = ["snack", "ball"]
    
    def add_item(self, item):
        """Add an item to the inventory."""
        self.items.append(item)
    
    def remove_item(self, item):
        """Remove an item from the inventory."""
        if item in self.items:
            self.items.remove(item)
    
    def has_item(self, item):
        """Check if an item is in the inventory."""
        return item in self.items
    
    def get_items(self):
        """Return the list of items."""
        return self.items


class GameWorld:
    """Manages random events in the game world."""
    
    def __init__(self, pet):
        """Create a game world for the given pet."""
        self.pet = pet
    
    def trigger_random_event(self):
        """25% chance of a random event each turn."""
        if random.random() < 0.25:
            event = random.choice(["got_sick", "found_treat", "met_friend"])
            
            if event == "got_sick":
                self.pet.happiness = self.pet.clamp_stat(self.pet.happiness - 2)
                self.pet.energy = self.pet.clamp_stat(self.pet.energy - 1)
                print("Oh no! " + self.pet.name + " feels a bit sick 🤒")
            
            elif event == "found_treat":
                self.pet.inventory.add_item("snack")
                print("Lucky day! " + self.pet.name + " found a hidden snack 🍪")
            
            elif event == "met_friend":
                self.pet.happiness = self.pet.clamp_stat(self.pet.happiness + 2)
                print(self.pet.name + " met a friend at the park 🐾")


class Game:
    """Main game controller."""
    
    def __init__(self):
        """Initialize a new game."""
        self.pet = None
        self.world = None
    
    def setup(self):
        """Set up a new game with player input."""
        print("Welcome to Virtual Pet!")
        name = input("Name your pet: ").strip() or "Pip"
        species = input("What kind of pet? ").strip() or "cat"
        
        self.pet = Pet(name, species)
        self.world = GameWorld(self.pet)
        
        print("\nTake good care of " + self.pet.name + " the " + self.pet.species + "!\n")
    
    def show_menu(self):
        """Display available actions to the player."""
        print("Actions: feed | play | sleep | forage | status | quit")
    
    def process_action(self, action):
        """Process the player's chosen action."""
        if action == "feed":
            self.pet.eat()
            return True
        elif action == "play":
            self.pet.play_with_toy()
            return True
        elif action == "sleep":
            self.pet.take_nap()
            return True
        elif action == "forage":
            self.pet.go_foraging()
            return True
        elif action == "status":
            self.pet.show_status()
            return False  # don't advance time for status checks
        elif action == "quit":
            print("Thanks for playing!")
            return None  # signal to quit
        else:
            print("I didn't catch that. Try one of the listed actions.")
            return False  # don't advance time for invalid input
    
    def run(self):
        """Main game loop."""
        self.setup()
        
        while True:
            self.pet.show_status()
            self.show_menu()
            
            choice = input("> ").strip().lower()
            should_advance_time = self.process_action(choice)
            
            if should_advance_time is None:  # quit signal
                break
            
            if should_advance_time:
                self.world.trigger_random_event()
                self.pet.pass_time()
                
                if not self.pet.is_alive():
                    break


def main():
    """Start the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()