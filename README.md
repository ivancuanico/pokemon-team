# Pokemon Team Builder

A text-based Pokemon team builder for the terminal, written in Python. Look up Pokemon, add them to your team, and keep it between runs.

## Features

- Real Pokemon data from [PokeAPI](https://pokeapi.co/)
- Add by name or Pokedex number
- No duplicates, whether you type the name or the number
- A clear error for unknown Pokemon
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

## Commands

| Input | Action |
|---|---|
| A name, such as `pikachu` | Add that Pokemon |
| A number, such as `25` | Add the Pokemon with that Pokedex number |
| `quit` | Save your team and exit |

Always exit with `quit`. Pressing `Ctrl+C` closes the program without saving new Pokemon.

## Python concepts and libraries used

Classes and objects, dictionaries, loops, API requests, status codes, error handling, and saving data with JSON.
