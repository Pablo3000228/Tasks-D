import re

import requests
from django.core.cache import cache


def get_pokemon(name):
    name = name.strip().lower()

    if not re.fullmatch(r"[a-z0-9-]+", name):
        raise ValueError("Введи имя покемона латинскими буквами.")

    cache_key = f"pokemon:{name}"
    pokemon = cache.get(cache_key)

    if pokemon is not None:
        return pokemon

    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon/{name}/",
        timeout=10,
    )

    if response.status_code == 404:
        raise ValueError("Покемон не найден.")

    response.raise_for_status()
    data = response.json()

    stats = {
        item["stat"]["name"]: item["base_stat"]
        for item in data["stats"]
    }

    pokemon = {
        "name": data["name"],
        "image": data["sprites"]["front_default"],
        "height": data["height"] / 10,
        "weight": data["weight"] / 10,
        "types": [
            item["type"]["name"]
            for item in data["types"]
        ],
        "abilities": [
            item["ability"]["name"]
            for item in data["abilities"]
        ],
        "hp": stats["hp"],
        "attack": stats["attack"],
        "defense": stats["defense"],
    }

    cache.set(cache_key, pokemon, timeout=3600)
    return pokemon


def train_battle(first, second):
    first_hp = first["hp"]
    second_hp = second["hp"]

    first_damage = max(
        1,
        first["attack"] - second["defense"] // 2,
    )
    second_damage = max(
        1,
        second["attack"] - first["defense"] // 2,
    )

    rounds = 0

    while first_hp > 0 and second_hp > 0:
        rounds += 1

        # Оба покемона атакуют одновременно.
        second_hp -= first_damage
        first_hp -= second_damage

    if first_hp <= 0 and second_hp <= 0:
        return f"Ничья! Раундов: {rounds}."

    if first_hp > 0:
        winner = first["name"]
    else:
        winner = second["name"]

    return f"Победил {winner}! Раундов: {rounds}."