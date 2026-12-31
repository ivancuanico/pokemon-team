import json
from json.decoder import JSONDecodeError
from pathlib import Path

import requests

file_path = Path(__file__).parent / "pokemon_team.json"

class Pokemon:
    def __init__(self, pokename, pokedex, poketype):
        self.pokename = pokename
        self.pokedex = pokedex
        self.poketype = poketype

    def to_dict(self):
        return {"name": self.pokename, "number": self.pokedex, "type": self.poketype}

def get_pokemon(pokemeter):
    info = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemeter}")

    if info.status_code != 200:
        print(f"[ERROR {info.status_code}] Unknown Pokemon.")
        return

    data = info.json()

    types = []

    for t in data["types"]:
        types.append(t["type"]["name"])

    return Pokemon(data["name"], data["id"], types)

pokeball = []

try:
    with open(file_path, "r") as f:
        pokeball = json.load(f)
except JSONDecodeError, FileNotFoundError:
    print("Creating File...")
    with open(file_path, "w") as file:
        json.dump([], file)

team = []

for p in pokeball:
    team.append(Pokemon(p['name'], p['number'], p['type']))

def poke_add():
    requested_pokemon = input("\nEnter a pokemon: ").strip().lower()
    same_pokemon = None

    for p in team:
        if p.pokename == requested_pokemon or str(p.pokedex) == requested_pokemon:
           same_pokemon = p

    if same_pokemon is not None:
        print(f"[ERROR] {same_pokemon.pokename.title()} already exists in your team!")
        return
    elif requested_pokemon == "":
        print("[ERROR] Unknown Pokemon.")
        return
    elif requested_pokemon == "back":
        return

    catch_pokemon = get_pokemon(requested_pokemon)

    if catch_pokemon is not None:
        team.append(catch_pokemon)
        print(f"Added {(catch_pokemon.pokename).title()} to your team.")

def poke_remove():
    if not team:
        print('You have no pokemons to remove.')
        return

    which = input("\nRemove Pokemon: ").strip().lower()
    matched_pokemon = None

    if which == "":
        print("[ERROR] Unknown Pokemon.")
        return

    for p in team:
        if p.pokename == which or str(p.pokedex) == which:
           matched_pokemon = p

    if matched_pokemon is not None:
        print(f"Removed {matched_pokemon.pokename.title()} from your team.")
        team.remove(matched_pokemon)
    else:
        poke = get_pokemon(which)
        if poke is not None:
            print(f"[ERROR] Can't find {poke.pokename.title()} in your team!")
        else:
            print(f"[ERROR] Can't find {which.title()}")
        return
    return

def show_team():
    if not team:
        print("[ERROR] Add a pokemon first!")
        return

    print("\n=== POKEMON TEAM ===")
    for p in team:
        print(f"{p.pokename.title()}  #{p.pokedex}  {', '.join(p.poketype).title()}")

while True:
    print("""
1. Add pokemon to team
2. Remove pokemon from team
3. Show team list
4. Quit
""")
    try:
        choice = int(input("Choose an option: "))
    except ValueError:
        print("[ERROR] Unknown Action.")
        continue

    if choice == 1:
        poke_add()
    elif choice == 2:
        poke_remove()
    elif choice == 3:
        show_team()
    elif choice == 4:
        print("Exiting program...")
        break

pokemon_team = []

for pokemeter in team:
    pokemon_team.append(pokemeter.to_dict())

with open(file_path, "w") as f:
    json.dump(pokemon_team, f, indent=4)
