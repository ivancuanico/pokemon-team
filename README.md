# Pokemon Team Builder

A text-based Pokemon team builder for the terminal, written in Python. Look up Pokemon, build your team, and keep it between runs.

## Features

- Real Pokemon data from [PokeAPI](https://pokeapi.co/)
- Add or remove Pokemon by name or Pokedex number
- Show your team with each Pokemon's number and types
- No duplicates, whether you type the name or the number
- Clear messages for unknown Pokemon
- Team saved to `pokemon_team.json` when you quit, and loaded on the next run

## Requirements

Python 3.14 or newer, the `requests` package, and an internet connection.

```sh
pip install requests
```

## How to run

```sh
python pokemon.py
```

## Menu

| Option | Action |
|---|---|
| 1 | Add a Pokemon (type a name or number, or `back` to return) |
| 2 | Remove a Pokemon (by name or number) |
| 3 | Show your team |
| 4 | Save and quit |

Always exit with option `4`. Pressing `Ctrl+C` closes the program without saving your changes.

## Python concepts and libraries used

Classes and objects, functions, lists, dictionaries, loops, API requests, status codes, exception handling, `pathlib`, and saving data with JSON.