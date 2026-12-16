"""
OLYMPIC GAMES
"""

import random


class Participant:
    def __init__(self, name: str, country: str) -> None:
        self.name = name
        self.country = country

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Participant):
            return self.name == other.name and self.country == other.country
        return False

    def __hash__(self) -> int:
        return hash((self.name, self.country))


class Olympics:
    def __init__(self) -> None:
        self.events: list[str] = []
        self.participants: dict[str, list[Participant]] = {}
        self.results: dict[str, list[Participant]] = {}
        self.country_results: dict[str, dict[str, int]] = {}

    def register_event(self) -> None:
        event = input("Type the name of the sporting event: ").strip()
        if event in self.events:
            print(f"The event {event} is already registered.")
        else:
            self.events.append(event)
            self.participants[event] = []
            print(f"The event {event} has been registered.")

    def register_participant(self) -> None:
        """Prompts the user to select an event and registers a participant in it."""
        if not self.events:
            print("There are no events. Please register one first.")
            return

        name = input("Type the name of the participant: ").strip()
        country = input("Type the country of the participant: ").strip()
        participant = Participant(name, country)

        print("Available events:")
        for i, event in enumerate(self.events):
            print(f"{i + 1} - {event}")

        try:
            event_index = (
                int(input("Select the number of the event to assign this participant: "))
                - 1
            )
        except ValueError:
            print("Please enter a number. The participant has not been registered.")
            return

        if 0 <= event_index < len(self.events):
            event = self.events[event_index]
            if participant in self.participants[event]:
                print(
                    f"Participant {name} from {country} is already registered in event {event}."
                )
            else:
                self.participants[event].append(participant)
                print(
                    f"Participant {name} from {country} has been registered in event {event}."
                )
        else:
            print("Invalid event selection. The participant has not been registered.")

    def simulate_events(self) -> None:
        """Randomly assigns gold, silver and bronze medals to participants in each event."""
        if not self.events:
            print("There are no registered events.")
            return
        for event in self.events:
            if len(self.participants[event]) < 3:
                print(f"Not enough participants for event: {event} (minimum 3).")
                continue
            event_participants = random.sample(self.participants[event], 3)
            random.shuffle(event_participants)
            gold, silver, bronze = event_participants
            self.results[event] = [gold, silver, bronze]
            self.update_country_results(gold.country, "gold")
            self.update_country_results(silver.country, "silver")
            self.update_country_results(bronze.country, "bronze")

            print(f"Event simulation: {event}")
            print(f"Gold: {gold.name} ({gold.country})")
            print(f"Silver: {silver.name} ({silver.country})")
            print(f"Bronze: {bronze.name} ({bronze.country})")

    def update_country_results(self, country: str, medal: str) -> None:
        """Increments the medal count for the given country."""
        if country not in self.country_results:
            self.country_results[country] = {"gold": 0, "silver": 0, "bronze": 0}
        self.country_results[country][medal] += 1

    def show_report(self) -> None:
        """Prints the medallists of each event and the medal table sorted by gold, silver and bronze."""
        print("Olympic Games report:")

        if self.results:
            print("Results by event:")

            for event, winners in self.results.items():
                print(f"Event: {event}")
                print(f"Gold: {winners[0].name} ({winners[0].country})")
                print(f"Silver: {winners[1].name} ({winners[1].country})")
                print(f"Bronze: {winners[2].name} ({winners[2].country})")
        else:
            print("No results recorded yet.")

        print()

        if self.country_results:
            print("Medal table by country:")

            for country, medals in sorted(
                self.country_results.items(),
                key=lambda x: (x[1]["gold"], x[1]["silver"], x[1]["bronze"]),
                reverse=True,
            ):
                print(
                    f"{country}: Gold {medals['gold']}, Silver {medals['silver']}, Bronze {medals['bronze']}"
                )

        else:
            print("No medals recorded yet.")


olympics = Olympics()

_SEED_EVENTS = ["Podracing", "Lightsaber Duel", "Force Lifting"]
_SEED_PARTICIPANTS: dict[str, list[tuple[str, str]]] = {
    "Podracing": [
        ("Anakin Skywalker", "Tatooine"),
        ("Sebulba", "Malastare"),
        ("Gasgano", "Troiken"),
        ("Ody Mandrell", "Tatooine"),
    ],
    "Lightsaber Duel": [
        ("Luke Skywalker", "Tatooine"),
        ("Darth Vader", "Mustafar"),
        ("Obi-Wan Kenobi", "Stewjon"),
        ("Mace Windu", "Haruun Kal"),
    ],
    "Force Lifting": [
        ("Yoda", "Dagobah"),
        ("Rey", "Jakku"),
        ("Kylo Ren", "Chandrila"),
        ("Palpatine", "Naboo"),
    ],
}

for event in _SEED_EVENTS:
    olympics.events.append(event)
    olympics.participants[event] = [
        Participant(name, country) for name, country in _SEED_PARTICIPANTS[event]
    ]

print("Olympic Games simulator")

while True:
    print("------------------------")

    print("1. Register event")
    print("2. Register participant")
    print("3. Simulate events")
    print("4. Show report")
    print("5. Exit")

    option = input("Select an action: ")

    match option:
        case "1":
            olympics.register_event()
        case "2":
            olympics.register_participant()
        case "3":
            olympics.simulate_events()
        case "4":
            olympics.show_report()
        case "5":
            print("Exiting the simulator...")
            break
        case _:
            print("Invalid option. Please select a valid one.")
