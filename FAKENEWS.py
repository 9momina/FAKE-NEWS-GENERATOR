import random

# Fake News Headline Generator

# List of random subjects
subjects = [
    "A famous actor", "The president", "A tech billionaire", "A scientist",
    "A ghost spotted in Islamabad", "NASA", "A group of hackers", "An AI robot"
]

# List of random objects (actions/events)
objects = [
    "declared war on social media", "invented a mind-reading device",
    "married their laptop", "revealed a shocking secret", "launched a new AI startup"
]

# List of random places
places = [
    "Islamabad", "Lahore", "New York", "Tokyo", "London", "A small village in Balochistan",
    "Silicon Valley", "NASA headquarters", "An underwater city", "A hidden bunker in the mountains",
    "Mars colony", "A secret island", "The center of the Earth", "A haunted castle",
    "Inside the Bermuda Triangle", "The 13th floor of an abandoned building",
    "The lost city of Atlantis", "A spaceship orbiting Jupiter"
]

# List of random unusual things
things = [
    "A crypto wallet", "A hacked satellite", "A smartphone with no screen",
    "A USB that never fills up", "A time-traveling drone", "A solar-powered fridge",
    "A toilet that sings", "A talking microwave", "A flying cow"
]

def generate_headline():
    """Generates a random fake news headline."""
    subject = random.choice(subjects)
    obj = random.choice(objects)
    place = random.choice(places)
    return f"Breaking News: {subject} {obj} in {place}!"

def main():
    report = ""
    print("===== Fake Headline News Generator =====\n")
    
    while True:
        # Generate and display headline
        headline = generate_headline()
        print(headline)
        
        # Add to report string
        report += headline + "\n"
        
        # Ask user if they want more
        user_input = input("Do you want to generate more headlines? (Yes/No): ").strip().lower()
        if user_input == "no":
            # Ask user if they want to save headlines
            save_input = input("Do you want to save all generated headlines to 'fakenews.txt'? (Yes/No): ").strip().lower()
            if save_input == "yes":
                with open("fakenews.txt", "w", encoding="utf-8") as f:
                    f.write(report)
                print("\n✅ Headlines saved to fakenews.txt")
            break
    
    print("\nThanks for using the Fake Headline News Generator. Have a nice day! 🎉")

if __name__ == "__main__":
    main()
