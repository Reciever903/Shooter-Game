class PhoneDiagnostic:
    def __init__(self):
        self.issues = []

    def check_battery(self):
        answer = input("Battery charging correctly? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Battery or charging port problem")

    def check_screen(self):
        answer = input("Screen displays image? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Display or screen connector problem")

    def check_touch(self):
        answer = input("Touchscreen responds? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Digitizer problem")

    def check_speaker(self):
        answer = input("Speaker works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Speaker problem")

    def check_microphone(self):
        answer = input("Microphone works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Microphone problem")

    def check_wifi(self):
        answer = input("Wi-Fi works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Wi-Fi module problem")

    def check_bluetooth(self):
        answer = input("Bluetooth works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Bluetooth problem")

    def check_camera(self):
        answer = input("Camera works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Camera module problem")

    def check_flash(self):
        answer = input("Flashlight works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Flash LED problem")

    def check_buttons(self):
        answer = input("All buttons work? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Button failure")

    def check_vibration(self):
        answer = input("Vibration motor works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Vibration motor failure")

    def check_storage(self):
        answer = input("Storage accessible? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Storage issue")

    def check_sim(self):
        answer = input("SIM card detected? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("SIM reader problem")

    def check_network(self):
        answer = input("Mobile network works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Network antenna problem")

    def check_gps(self):
        answer = input("GPS works? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("GPS issue")

    def check_sensor(self):
        answer = input("Sensors work? (yes/no): ").lower()
        if answer == "no":
            self.issues.append("Sensor issue")

    def check_overheating(self):
        answer = input("Phone overheats? (yes/no): ").lower()
        if answer == "yes":
            self.issues.append("
import random
import time

battery = 100
contacts = ["Alex", "Sarah", "Mike", "Emma", "David"]
messages = []
photos = 0

def boot():
    print("PhoneOS v1.0")
    print("Booting...")
    time.sleep(1)
    print("System Ready!")

def status():
    print("\n--- STATUS ---")
    print("Battery:", battery, "%")
    print("Photos:", photos)
    print("Messages:", len(messages))

def use_battery(amount):
    global battery
    battery -= amount
    if battery < 0:
        battery = 0

def camera():
    global photos
    print("Opening Camera...")
    use_battery(2)
    photos += 1
    print("Photo saved!")

def gallery():
    print("Opening Gallery...")
    use_battery(1)
    print("You have", photos, "photos.")

def browser():
    sites = [
        "News Website",
        "Video Platform",
        "Game Forum",
        "Weather Service"
    ]
    use_battery(3)
    print("Browsing:", random.choice(sites))

def music():
    songs = [
        "Night Drive",
        "Electric Dreams",
        "Pixel Beat",
        "Calm Waves"
    ]
    use_battery(4)
    print("Playing:", random.choice(songs))

def send_message():
    person = random.choice(contacts)
    text = input("Message: ")
    messages.append((person, text))
    use_battery(1)
    print("Sent to", person)

def read_messages():
    print("\n--- MESSAGES ---")
    if not messages:
        print("No messages.")
        return

    for sender, text in messages:
        print(sender + ":", text)

    use_battery(1)

def incoming_call():
    caller = random.choice(contacts)
    print("\nIncoming call from", caller)
    answer = input("Answer? (y/n): ")

    if answer.lower() == "y":
        print("Connected.")
        use_battery(5)
    else:
        print("Declined.")

def charge():
    global battery
    amount = random.randint(10, 30)
    battery += amount

    if battery > 100:
        battery = 100

    print("Charged to", battery, "%")

def calculator():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        print("Result:", a + b)
        use_battery(1)
    except:
        print("Invalid input")

def flashlight():
    print("Flashlight ON")
    time.sleep(1)
    print("Flashlight OFF")
    use_battery(2)

def weather():
    conditions = [
        "Sunny",
        "Rainy",
        "Cloudy",
        "Windy",
        "Stormy"
    ]
    print("Weather:", random.choice(conditions))
    use_battery(1)

def app_store():
    apps = [
        "Chess",
        "Notes",
        "Maps",
        "Calendar"
    ]
    print("Downloaded", random.choice(apps))
    use_battery(2)

def menu():
    print("\n===== PHONE =====")
    print("1. Camera")
    print("2. Gallery")
    print("3. Browser")
    print("4. Music")
    print("5. Send Message")
    print("6. Read Messages")
    print("7. Incoming Call")
    print("8. Charge Phone")
    print("9. Calculator")
    print("10. Flashlight")
    print("11. Weather")
    print("12. App Store")
    print("13. Status")
    print("14. Exit")

boot()

while True:

    if battery <= 0:
        print("Battery empty. Phone shut down.")
        break

    menu()

    choice = input("Select: ")

    if choice == "1":
        camera()

    elif choice == "2":
        gallery()

    elif choice == "3":
        browser()

    elif choice == "4":
        music()

    elif choice == "5":
        send_message()

    elif choice == "6":
        read_messages()

    elif choice == "7":
        incoming_call()
import random
import time

battery = 100
money = 0
level = 1

targets = [
    "Old Phone",
    "Corporate Phone",
    "Flagship Phone",
    "Gaming Phone",
    "Prototype Phone"
]

def slow(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

def status():
    print("\n===== STATUS =====")
    print("Level:", level)
    print("Battery:", battery, "%")
    print("Credits:", money)

def scan():
    target = random.choice(targets)

    slow("Scanning nearby devices...")
    time.sleep(1)

    print("Found:", target)

    return target

def hack():
    global battery
    global money
    global level

    if battery < 10:
        print("Battery too low!")
        return

    target = scan()

    difficulty = random.randint(1, 100)

    guess = input("Enter access code (1-100): ")

    try:
        guess = int(guess)
    except:
        print("Invalid code.")
        return

    battery -= 10

    if abs(guess - difficulty) <= 10:
        reward = random.randint(50, 200)

        print("ACCESS GRANTED")
        print("Reward:", reward)

        money += reward
        level += 1

    else:
        print("ACCESS DENIED")

def charge():
    global battery

    amount = random.randint(15, 40)

    battery += amount

    if battery > 100:
        battery = 100

    print("Battery:", battery, "%")

def shop():
    global money
    global battery

    print("\n=== SHOP ===")
    print("1. Battery Pack (100)")
    print("2. Level Boost (250)")

    choice = input("Choice: ")

    if choice == "1":

        if money >= 100:
            money -= 100
            battery = 100
            print("Battery restored.")
        else:
            print("Not enough credits.")

    elif choice == "2":

        if money >= 250:
            money -= 250
            globals()["level"] += 1
            print("Level increased.")
        else:
            print("Not enough credits.")

def mission():
    rewards = [100, 150, 200, 250, 300]

    print("\nMISSION:")
    print("Guess a number between 1 and 5")

    secret = random.randint(1, 5)

    choice = input("> ")

    try:
        choice = int(choice)
    except:import random
import time

battery = 100
money = 0
level = 1

targets = [
    "Old Phone",
    "Corporate Phone",
    "Flagship Phone",
    "Gaming Phone",
    "Prototype Phone"
]

def slow(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

def status():
    print("\n===== STATUS =====")
    print("Level:", level)
    print("Battery:", battery, "%")
    print("Credits:", money)

def scan():
    target = random.choice(targets)

    slow("Scanning nearby devices...")
    time.sleep(1)

    print("Found:", target)

    return target

def hack():
    global battery
    global money
    global level

    if battery < 10:
        print("Battery too low!")
        return

    target = scan()

    difficulty = random.randint(1, 100)

    guess = input("Enter access code (1-100): ")

    try:
        guess = int(guess)
    except:
        print("Invalid code.")
        return

    battery -= 10

    if abs(guess - difficulty) <= 10:
        reward = random.randint(50, 200)

        print("ACCESS GRANTED")
        print("Reward:", reward)

        money += reward
        level += 1

    else:
        print("ACCESS DENIED")

def charge():
    global battery

    amount = random.randint(15, 40)

    battery += amount

    if battery > 100:
        battery = 100

    print("Battery:", battery, "%")

def shop():
    global money
    global battery

    print("\n=== SHOP ===")
    print("1. Battery Pack (100)")
    print("2. Level Boost (250)")

    choice = input("Choice: ")

    if choice == "1":

        if money >= 100:
            money -= 100
            battery = 100
            print("Battery restored.")
        else:
            print("Not enough credits.")

    elif choice == "2":

        if money >= 250:
            money -= 250
            globals()["level"] += 1
            print("Level increased.")
        else:
            print("Not enough credits.")

def mission():
    rewards = [100, 150, 200, 250, 300]

    print("\nMISSION:")
    print("Guess a number between 1 and 5")

    secret = random.randint(1, 5)

    choice = input("> ")

    try:
        choice = int(choice)
    except:
        return

    if choice == secret:
        reward = random.choice(rewards)
        globals()["money"] += reward
        print("Success! Earned", reward)
    else:
        print("Mission failed.")

slow("PHONE NETWORK SIMULATOR")

while True:

    print("\n===== MENU =====")
    print("1. Scan")
    print("2. Hack")
    print("3. Charge")
    print("4. Shop")
    print("5. Mission")
    print("6. Status")
    print("7. Exit")

    option = input("Select: ")

    if option == "1":
        scan()

    elif option == "2":
        hack()

    elif option == "3":
        charge()

    elif option == "4":
        shop()

    elif option == "5":
        mission()

    elif option == "6":
        status()

    elif option == "7":
        print("Disconnecting...")
        break

    else:
        print("Unknown command.")
        return

    if choice == secret:
        reward = random.choice(rewards)
        globals()["money"] += reward
        print("Success! Earned", reward)
    else:
        print("Mission failed.")

slow("PHONE NETWORK SIMULATOR")

while True:

    print("\n===== MENU =====")
    print("1. Scan")
    print("2. Hack")
    print("3. Charge")
    print("4. Shop")
    print("5. Mission")
    print("6. Status")
    print("7. Exit")

    option = input("Select: ")

    if option == "1":
        scan()

    elif option == "2":
        hack()

    elif option == "3":
        charge()

    elif option == "4":
        shop()

    elif option == "5":
        mission()

    elif option == "6":
        status()

    elif option == "7":
        print("Disconnecting...")
        break

    else:
        print("Unknown command.")
    elif choice == "8":
        charge()

    elif choice == "9":
        calculator()

    elif choice == "10":
        flashlight()

    elif choice == "11":
        weather()

    elif choice == "12":
        app_store()

    elif choice == "13":
        status()

    elif choice == "14":
        print("Goodbye!")
        break

    else:
        print("Invalid option")