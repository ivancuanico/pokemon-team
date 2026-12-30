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

    def message(self):
        print(self.pokename, self.pokedex)
        for t in self.poketype:
            print(t)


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

while True:
    requested_pokemon = input("\nEnter a pokemon: ").strip().lower()
    same_pokemon = None
    
    for p in team:
        if p.pokename == requested_pokemon or str(p.pokedex) == requested_pokemon:
           same_pokemon = p

    if same_pokemon is not None:
        print(f"[ERROR] {same_pokemon.pokename} already exists in your team!")
        continue        
    elif requested_pokemon == "":
        print("[ERROR] Unknown Pokemon.")
        continue
    elif requested_pokemon == "quit":
        break

    catch_pokemon = get_pokemon(requested_pokemon)

    if catch_pokemon is not None:
        team.append(catch_pokemon)
        

pokemon_team = []   

for pokemeter in team:
    pokemon_team.append(pokemeter.to_dict())
    
with open(file_path, "w") as f:
    json.dump(pokemon_team, f, indent=4)
