"""حاسبة فواتير دقيقة مالياً باستخدام Decimal وROUND_HALF_UP."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

TWO_PLACES = Decimal("0.01")


def _to_finite_decimal(raw: object, label: str) -> Decimal:
    try:
        value = Decimal(str(raw))
    except InvalidOperation as exc:
        raise ValueError(f"قيمة غير صالحة للحقل '{label}'.") from exc
    if not value.is_finite():
        raise ValueError(f"يجب أن تكون قيمة '{label}' رقماً محدوداً (ليست NaN أو Infinity).")
    return value


def _money(value: Decimal) -> Decimal:
    return value.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def calculate_invoice(
    items: list[dict[str, str | int | Decimal]],
    *,
    discount_rate: str | Decimal = "0",
    tax_rate: str | Decimal = "0",
) -> dict[str, Decimal]:
    """يحسب المجموع الفرعي، الخصم، الضريبة، والإجمالي النهائي للفاتورة."""
    if not items:
        raise ValueError("يجب إضافة بند واحد على الأقل للفاتورة.")

    disc = _to_finite_decimal(discount_rate, "discount_rate")
    tax = _to_finite_decimal(tax_rate, "tax_rate")
    if not (Decimal("0") <= disc <= Decimal("1")):
        raise ValueError("نسبة الخصم يجب أن تكون بين 0 و1.")
    if not (Decimal("0") <= tax <= Decimal("1")):
        raise ValueError("نسبة الضريبة يجب أن تكون بين 0 و1.")

    subtotal = Decimal("0")
    for item in items:
        qty = _to_finite_decimal(item["qty"], "qty")
        price = _to_finite_decimal(item["unit_price"], "unit_price")
        if qty <= 0 or price < 0:
            raise ValueError("الكمية يجب أن تكون موجبة والسعر غير سالب.")
        subtotal += qty * price

    subtotal = _money(subtotal)
    discount_amount = _money(subtotal * disc)
    taxable = subtotal - discount_amount
    tax_amount = _money(taxable * tax)
    total = _money(taxable + tax_amount)

    return {
        "subtotal": subtotal,
        "discount": discount_amount,
        "tax": tax_amount,
        "total": total,
    }


if __name__ == "__main__":
    demo_items = [
        {"name": "دليل برمجة", "qty": 2, "unit_price": "25.00"},
        {"name": "ورشة تطبيقية", "qty": 1, "unit_price": "100.00"},
    ]
    print(calculate_invoice(demo_items, discount_rate="0.10", tax_rate="0.15"))
