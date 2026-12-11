from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import Http404
from .books import BOOKS
from .pokemon_service import get_pokemon, train_battle
import requests

# Create your views here.
def book_list(request):
    return render(request, "catalog/book_list.html", {"books": BOOKS})


def book_detail(request, slug="master-i-margarita"):
    try:
        book = BOOKS[slug]
    except KeyError:
        raise Http404("Книга не найдена.") from None

    return render(request, "catalog/book_detail.html", {"book": book})


def get_breeds():
    response = requests.get(
        "https://dog.ceo/api/breeds/list/all",
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    return sorted(data["message"].keys())


def get_dog_image(breed):
    response = requests.get(
        f"https://dog.ceo/api/breed/{breed}/images/random",
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    return data["message"]


def dogs(request):
    breeds = []
    images = []
    errors = []

    entered_breeds = request.GET.get("breeds", "")

    try:
        breeds = get_breeds()
    except (requests.RequestException, ValueError):
        errors.append("Не удалось загрузить список пород. Попробуй позже.")

    if breeds and entered_breeds.strip():
        selected_breeds = [
            breed.strip().lower()
            for breed in entered_breeds.split(",")
            if breed.strip()
        ]

        for breed in dict.fromkeys(selected_breeds):
            if breed not in breeds:
                errors.append(f"Порода «{breed}» не найдена.")
                continue

            try:
                image_url = get_dog_image(breed)
                images.append({
                    "breed": breed,
                    "url": image_url,
                })
            except (requests.RequestException, ValueError):
                errors.append(
                    f"Не удалось загрузить фотографию породы «{breed}»."
                )

    return render(request, "catalog/dogs.html", {
        "breeds": breeds, "images": images, "errors": errors, "entered_breeds": entered_breeds
    })


def pokemon_team(request):
    team = request.session.get("pokemon_team", {})
    found = None

    if request.method == "POST":
        action = request.POST.get("action")
        name = request.POST.get("name", "").strip().lower()

        if action == "add":
            try:
                pokemon = team.get(name)

                if pokemon is None:
                    pokemon = get_pokemon(name)

                # Используем имя из API, чтобы не создавать дубликаты.
                canonical_name = pokemon["name"]

                if canonical_name in team:
                    messages.info(request, "Этот покемон уже в команде.")
                else:
                    team[canonical_name] = pokemon
                    request.session["pokemon_team"] = team
                    messages.success(
                        request,
                        f"{canonical_name} добавлен в команду.",
                    )

            except ValueError as error:
                messages.error(request, str(error))
            except requests.RequestException:
                messages.error(request, "Не удалось связаться с PokéAPI.")

        elif action == "remove":
            if name in team:
                del team[name]
                request.session["pokemon_team"] = team
                messages.success(request, f"{name} удалён из команды.")
            else:
                messages.error(request, "Такого покемона нет в команде.")

        elif action == "battle":
            first_name = request.POST.get("first", "")
            second_name = request.POST.get("second", "")

            if first_name not in team or second_name not in team:
                messages.error(request, "Выбери двух участников команды.")
            elif first_name == second_name:
                messages.error(request, "Выбери разных покемонов.")
            else:
                result = train_battle(
                    team[first_name],
                    team[second_name],
                )
                messages.info(request, result)

        return redirect("pokemon_team")

    query = request.GET.get("name", "").strip().lower()

    if query:
        try:
            found = team.get(query)

            if found is None:
                found = get_pokemon(query)

        except ValueError as error:
            messages.error(request, str(error))
        except requests.RequestException:
            messages.error(request, "Не удалось связаться с PokéAPI.")

    return render(
        request,
        "catalog/pokemon_team.html",
        {
            "team": list(team.values()),
            "found": found,
            "query": query,
        },
    )