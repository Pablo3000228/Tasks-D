from django.shortcuts import render
import requests

# Create your views here.
def book_detail(request):
    book = {
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "year": 1967,
        "description": "Роман, в котором переплетаются несколько сюжетных линий.",
    }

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