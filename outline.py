import random

# ----- CONFIG SECTION -----
# TODO: Set the maximum and minimum values for pet stats
MAX_STAT = 10
MIN_STAT = 0


# ----- PET CLASS -----
class Pet:
    """A virtual pet that needs care and attention!"""
    
    def __init__(self, name, species):
        """
        Constructor: Initialize a new pet with a name and species.
        TODO: Set up the pet's starting stats (hunger, energy, happiness)
        TODO: Create an Inventory object for this pet
        """
        self.name = name
        self.species = species
    
    def clamp_stat(self, value):
        """ No need to touch. Keeps stat values between MIN_STAT and MAX_STAT."""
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
        """
        Display the pet's current stats.
        TODO: Print the pet's name, species, and all stats
        TODO: Print the pet's inventory items
        TODO: Print the pet's current mood
        """
        # Your code here: print pet info and stats
        # Your code here: print inventory
        # Your code here: print mood
        pass
    
    def eat(self):
        """
        Feed the pet if there's food available.
        TODO: Check if inventory has a "snack"
        TODO: If yes, remove it and decrease hunger by 3, increase happiness by 1
        TODO: If no, print a message asking player to forage
        Hint: Use self.inventory.has_item() and self.inventory.remove_item()
        """
        # Your code here: check for snack
        # Your code here: remove snack from inventory
        self.hunger = self.clamp_stat(self.hunger - 3)
        self.happiness = self.clamp_stat(self.happiness + 1)
        # Your code here: print success message
        pass
    
    def play_with_toy(self):
        """
        Create a method for the pet to play with a toy.
        Play with the pet using a toy.
        TODO: Check if inventory has a "ball"
        TODO: If yes, increase happiness by 2, decrease energy by 2, increase hunger by 1
        TODO: If no, print a message
        """
        # Your code here
        pass
    
    def take_nap(self):
        """
        Let the pet rest and recover energy.
        TODO: Increase energy by 3
        TODO: Increase hunger by 1 (pets get hungry while sleeping!)
        TODO: Print a message
        """
        # Your code here
        pass
    
    def go_foraging(self):
        """
        Search for items to add to inventory.
        TODO: Randomly choose to find a "snack", "ball", or None use random.choice(["snack", "ball", None])
        TODO: If an item is found, add it to inventory and increase happiness
        TODO: Print what was found (or not found)
        Hint: Use random.choice() with a list of options
        """
        # Your code here
        pass
    
    def pass_time(self):
        """No need to touch. Updates stats as time passes."""
        self.hunger = self.clamp_stat(self.hunger + 1)
        self.energy = self.clamp_stat(self.energy - 1)
        self.happiness = self.clamp_stat(self.happiness - 1)
    
    def is_alive(self):
        """
        Check if the pet is still okay (not at critical stat levels).
        TODO: Check if hunger >= MAX_STAT (starving)
        TODO: Check if energy <= MIN_STAT (exhausted)
        TODO: Check if happiness <= MIN_STAT (too sad)
        TODO: Return False and print game over if any condition is true
        TODO: Return True if pet is okay
        """
        # Your code here
        pass


# ----- INVENTORY CLASS -----
class Inventory:
    """Manages the pet's collection of items."""
    
    def __init__(self):
        """
        Constructor: Create a new inventory with starting items.
        TODO: Create a list called items with starting items: "snack" and "ball"
        """
        # Your code here: self.items = [...]
        pass
    
    def add_item(self, item):
        """
        Add an item to the inventory found during foraging.
        TODO: Use list method to add item to self.items
        """
        # Your code here
        pass
    
    def remove_item(self, item):
        """
        Remove an item from the inventory.
        TODO: Check if item is in the list
        TODO: If yes, remove it
        """
        # Your code here
        pass
    
    def has_item(self, item):
        """
        Check if an item is in the inventory.
        TODO: Return True if item is in self.items, False otherwise
        Hint: Use the 'in' keyword
        """
        # Your code here
        pass
    
    def get_items(self):
        """
        Return the list of items.
        TODO: Return the list of items
        """
        # Your code here
        pass


# ----- GAME WORLD CLASS -----
class GameWorld:
    """Manages random events in the game world."""
    
    def __init__(self, pet):
        """Create a game world for the given pet."""
        self.pet = pet
    
    def trigger_random_event(self):
        """25% chance of a random event each turn. 
        Add or change the events below!"""
        if random.random() < 0.25:
            event = random.choice(["got_sick", "found_treat", "met_friend"])
        """
            TODO: Randomly choose between "got_sick", "found_treat", "met_friend"
            TODO: Apply effects based on the event type
            Hint: Use random.random() and random.choice()
            """
            # example: if event == "got_sick", decrease happiness and energy
            # example: if event == "found_treat", add snack to inventory
            # example: if event == "met_friend", increase happiness
        pass


# ----- GAME CLASS -----
class Game:
    """Main game controller."""
    
    def __init__(self):
        """
        Constructor: Initialize a new game.
        TODO: Set self.pet and self.world to None (we'll create them in setup)
        """
        # Your code here
        pass
    
    def setup(self):
        """
        Set up a new game with player input.
        TODO: Create a Pet object with the name and species
        TODO: Create a GameWorld object with the pet
        TODO: Print a greeting message
        """
        print("Welcome to Virtual Pet!")
        name = input("Name your pet: ").strip() or "Pip"
        species = input("What kind of pet? ").strip() or "cat"
        # Your code here
        pass
    
    def show_menu(self):
        """
        Display available actions to the player.
        TODO: Print the list of actions: feed, play, sleep, forage, status, quit
        """
        # Your code here
        pass
    
    def process_action(self, action):
        """
        Process the player's chosen action.
        TODO: Use if/elif/else to check which action was chosen
        TODO: Call the appropriate pet method
        TODO: Return True if time should pass (most actions)
        TODO: Return False if time shouldn't pass (status check)
        TODO: Return None to quit the game
        """
        # Your code here: if action == "feed":
        # Your code here: elif action == "play":
        # Your code here: elif action == "sleep":
        # Your code here: elif action == "forage":
        # Your code here: elif action == "status":
        # Your code here: elif action == "quit":
        # Your code here: else (invalid action):
        pass
    
    def run(self):
        """Main game loop."""
        self.setup()
        
        while True:
            self.pet.show_status()
            self.show_menu()
            
            choice = input("> ").strip().lower()
            should_advance_time = self.process_action(choice)
            
            if should_advance_time is None:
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


# ----- PROJECT CUSTOMIZATION IDEAS -----
# Once you finish the basic game, try addinga theme or extra features!:
# 1. More items (medicine, treats, toys)
# 2. More stats (health, cleanliness)
# 3. More actions (give medicine, bathe, train)
# 4. More random events
# 5. Multiple pets (using a list of Pet objects!)
# 6. Pet levels or ages
# 7. Different species with different needs
# 8. Save/load game feature (advanced!)