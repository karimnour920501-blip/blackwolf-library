"""تحليل وملخّص عمود رقمي من نص CSV باستخدام csv وDecimal."""

from __future__ import annotations

import csv
import io
from decimal import Decimal, InvalidOperation


def summarize_csv_column(csv_text: str, column: str) -> dict[str, Decimal | int]:
    """يحسب العدد والمجموع والمتوسط وأصغر وأكبر قيمة لعمود رقمي في CSV.

    يتجاهل الصفوف التي تحتوي قيماً فارغة أو غير رقمية ويسجّل عددها في ``skipped``.
    """
    if not column or not column.strip():
        raise ValueError("اسم العمود مطلوب.")

    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    if not reader.fieldnames or column not in reader.fieldnames:
        raise ValueError(f"العمود '{column}' غير موجود في ملف CSV.")

    values: list[Decimal] = []
    skipped = 0
    for row in reader:
        raw = (row.get(column) or "").strip()
        if not raw:
            skipped += 1
            continue
        try:
            parsed = Decimal(raw)
        except InvalidOperation:
            skipped += 1
            continue
        if not parsed.is_finite():
            skipped += 1
            continue
        values.append(parsed)

    if not values:
        raise ValueError(f"لا توجد قيم رقمية صالحة في العمود '{column}'.")

    total = sum(values, Decimal("0"))
    count = len(values)
    average = (total / Decimal(count)).quantize(Decimal("0.01"))
    return {
        "count": count,
        "skipped": skipped,
        "total": total,
        "average": average,
        "min": min(values),
        "max": max(values),
    }


if __name__ == "__main__":
    sample = "product,amount\nكتاب,45.50\nدورة,120.00\nقالب,bad\nمفكرة,14.50\n"
    print(summarize_csv_column(sample, "amount"))
