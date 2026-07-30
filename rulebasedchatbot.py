import re, random
from colorama import Fore, init
#Initialize colorama (autoreset ensures each print resets after use )
init(autoreset=True)
#Destination & joke data
destinations = {
    "beaches":["Bali", "Maldives","Phuket"],
    "mountains": ["Swiss Alps","Rocky Mountains", "Himalayas"],
    "Cities" : [ "Tokyo",  "Paris", "New york"]
}

jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the computer go to the doctor? Because it had a virus!"
    "Why do travelers always fell warm? Because they have a lot of baggage!"
]
# Helper function to normolize user input (remove extra spaces, make lowercase)
def normalize_input(user_input):
    return re.sub(r'\s+', ' ', user_input.strip().lower())
#Provide travel recommendations (recursive if user rejects suggestions)
def recommend():
    print(Fore.CYAN + "TravelBot : Beaches,mountains or cities?")
    preference = input(Fore.YELLOW + "You: " )
    preference = normalize_input(preference)
    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot : How about visiting {suggestion}?")
        print(Fore.CYAN + "TravelBot : Do you like this suggestion? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()
        
        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Thats Awesome! Enjoy {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "TravelBot: No worries! Let's try again.")
            recommend() 
        else:
            print(Fore.RED + "TravelBot: Ill suggest another one")
            recommend()
    else:
        print(Fore.RED + "TravelBot: Sorry We dont have that suggestion")
        recommend()
        # Offer packing tips based on Users preference
def packing_tips(preference):
    print(Fore.CYAN + f"TravelBot: where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.PURPLE + f"TravelBot: : How many days?")
    days = input(Fore.YELLOW + "You: ")
    
    print(Fore.GREEN + f"TravelBot: Packing tips for {days} in days in {location}:")
    print(Fore.GREEN + f"TravelBot: - pack versatile clothes")
    print(Fore.GREEN + f"TravelBot: - Bring chargers/adapters")
    print(Fore.GREEN + f"TravelBot: - Chack weather forecasts")
    
    #Tell a random Joke
def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")
    #Display help menu
def show_help():
        print(Fore.MAGENTA + "/nI can")
        print(Fore.GREEN + "suggest travel spots (say'recommendation')")
        print(Fore.GREEN + "offer packing tips (say 'packing tips')")
        print(Fore.GREEN + "tell a joke (say 'joke')")
        print(Fore.CYAN + "type exit or bye to end. \n")

# Main Chat loop
def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    name = input(Fore.YELLOW + "Your name?")
    print(Fore.GREEN + f"Nice to meet you {name}!")
    
    show_help()
    
    while True:
        user_input = input(Fore.YELLOW + f"{name}:")
        user_input = normalize_input(user_input)
        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input: 
            packing_tips(user_input)
        elif "joke" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            
            print(Fore.CYAN + "TravelBot: safe Travels! Goodbye!")
            break
        else:
            print(Fore.RED + "TravelBot: Could you rephrase?" )
            
# Run the Chatbot
if __name__ == "__main__":
    chat()