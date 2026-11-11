import requests


response = requests.get(
    "https://pokeapi.co/api/v2/pokemon/",
    params={"limit": 20},
    timeout=10,
)
response.raise_for_status()

data = response.json()

for pokemon in data["results"]:
    print(pokemon["name"])



name = input("\nИмя покемона: ").strip().lower()

if not name:
    print("Имя не должно быть пустым.")
else:
    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon/{name}/",
        timeout=10,
    )

    if response.status_code == 404:
        print("Покемон не найден. Проверь имя.")
    else:
        response.raise_for_status()
        pokemon = response.json()

        print("Имя:", pokemon["name"])
        print("Вес:", pokemon["weight"] / 10, "кг")
        print("Рост:", pokemon["height"] / 10, "м")

        print("Типы:")
        for item in pokemon["types"]:
            print("-", item["type"]["name"])

        print("Способности:")
        for item in pokemon["abilities"]:
            print("-", item["ability"]["name"])