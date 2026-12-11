from decimal import Decimal

from django.contrib.staticfiles import finders
from django.test import SimpleTestCase
from django.urls import reverse

from .templatetags.custom_filters import format_currency


class BookPagesTests(SimpleTestCase):
    def test_book_list_extends_base_and_links_to_detail(self):
        response = self.client.get(reverse("book_list"))
        self.assertTemplateUsed(response, "catalog/book_list.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "Список книг")
        detail_url = reverse("book_detail_by_slug", args=["kapitanskaya-dochka"])
        self.assertContains(response, detail_url)

        detail = self.client.get(detail_url)
        self.assertContains(detail, "Капитанская дочка")
        self.assertContains(detail, "549,50\u00a0₽")

    def test_original_book_url_loads_styles_and_formats_price(self):
        response = self.client.get(reverse("book_detail"))
        self.assertTemplateUsed(response, "catalog/book_detail.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "Мастер и Маргарита")
        self.assertContains(response, "/static/css/styles.css")
        self.assertContains(response, "1\u00a0290,00\u00a0₽")
        self.assertIsNotNone(finders.find("css/styles.css"))

    def test_unknown_book_returns_not_found(self):
        response = self.client.get(reverse("book_detail_by_slug", args=["missing"]))
        self.assertEqual(response.status_code, 404)

    def test_currency_filter_handles_decimal_and_missing_values(self):
        self.assertEqual(format_currency(Decimal("12.5")), "12,50\u00a0₽")
        self.assertEqual(format_currency(None), "—")
        self.assertEqual(format_currency("NaN"), "—")
