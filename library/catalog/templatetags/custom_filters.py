from decimal import Decimal, InvalidOperation

from django import template


register = template.Library()


@register.filter
def format_currency(value):
    """Форматировать цену в рублях: 1 290,00 ₽."""
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return "—"

    if not amount.is_finite():
        return "—"

    return f"{amount:,.2f}".replace(",", " ").replace(".", ",") + " ₽"
