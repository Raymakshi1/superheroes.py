#
# Part 1: Creating the Superhero Class with Inheritance
#

class Superhero:
    """
    A base class representing a generic superhero.
    """
    def __init__(self, name, secret_identity, power):
        """
        Constructor to initialize the Superhero object.

        Args:
            name (str): The superhero's public name.
            secret_identity (str): The superhero's real name.
            power (str): The superhero's primary power.
        """
        self.name = name
        self.secret_identity = secret_identity
        self.power = power

    def use_power(self):
        """
        Demonstrates the superhero using their power.
        """
        print(f"{self.name} is using their power of {self.power}!")

    def reveal_identity(self):
        """
        Reveals the superhero's secret identity.
        A simple example of encapsulation, as this method controls access
        to the secret_identity attribute.
        """
        print(f"The secret identity of {self.name} is {self.secret_identity}.")

    def move(self):
        """
        A generic move method for any superhero.
        This will be overridden by subclasses.
        """
        print(f"{self.name} is moving.")


class FlyingHero(Superhero):
    """
    A subclass for superheroes who can fly. Inherits from Superhero.
    """
    def __init__(self, name, secret_identity, power, flight_speed):
        """
        Constructor for the FlyingHero.

        Args:
            name (str): The superhero's public name.
            secret_identity (str): The superhero's real name.
            power (str): The superhero's primary power.
            flight_speed (int): The hero's maximum flight speed in mph.
        """
        # Call the constructor of the parent class (Superhero)
        super().__init__(name, secret_identity, power)
        self.flight_speed = flight_speed

    def move(self):
        """
        Overrides the parent's move() method to provide a specific action.
        """
        print(f"{self.name} is Flying through the skies! [Flying]")


class Speedster(Superhero):
    """
    A subclass for superheroes with super speed. Inherits from Superhero.
    """
    def __init__(self, name, secret_identity, power, top_speed):
        """
        Constructor for the Speedster.

        Args:
            name (str): The superhero's public name.
            secret_identity (str): The superhero's real name.
            power (str): The superhero's primary power.
            top_speed (int): The hero's top running speed in mph.
        """
        # Call the constructor of the parent class (Superhero)
        super().__init__(name, secret_identity, power)
        self.top_speed = top_speed

    def move(self):
        """
        Overrides the parent's move() method to provide a specific action.
        """
        print(f"{self.name} is running at super speed! [Speed]")


#
# Part 2: Polymorphism Challenge in Action!
#

# --- Create instances of our hero classes ---
super_woman = FlyingHero("Super Woman", "Diana Prince", "Super Strength", 600)
the_flash = Speedster("The Flash", "Barry Allen", "Speed Force", 700)
generic_hero = Superhero("Captain Generic", "John Doe", "Average Strength")


# --- Create a list of heroes ---
heroes = [super_woman, the_flash, generic_hero]

print("--- Polymorphism Challenge! ---")
# --- Loop through the list and call the same method on different objects ---
# Notice how the same .move() call produces a different result for each hero.
for hero in heroes:
    hero.move()

print("\n--- Demonstrating other methods ---")
super_woman.use_power()
the_flash.reveal_identity()
print(f"The Flash's top speed is {the_flash.top_speed} mph.")
