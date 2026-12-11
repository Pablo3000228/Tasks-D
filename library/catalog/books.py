from decimal import Decimal


BOOKS = {
    "master-i-margarita": {
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "year": 1967,
        "description": "Роман, в котором переплетаются несколько сюжетных линий.",
        "price": Decimal("1290.00"),
    },
    "kapitanskaya-dochka": {
        "title": "Капитанская дочка",
        "author": "Александр Пушкин",
        "year": 1836,
        "description": "История Петра Гринёва на фоне восстания Пугачёва.",
        "price": Decimal("549.50"),
    },
    "detstvo": {
        "title": "Детство",
        "author": "Лев Толстой",
        "year": 1852,
        "description": "Повесть о взрослении Николеньки Иртеньева.",
        "price": Decimal("690.00"),
    },
}
