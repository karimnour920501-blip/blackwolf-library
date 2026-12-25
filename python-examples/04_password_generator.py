"""مولّد كلمات مرور آمن باستخدام وحدة secrets (بدون اعتماديات خارجية)."""

from __future__ import annotations

import secrets
import string


def generate_password(
    length: int = 16,
    *,
    use_upper: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    """يولّد كلمة مرور عشوائية آمنة تشفيرياً بطول 8 أحرف على الأقل."""
    if not isinstance(length, int) or isinstance(length, bool) or length < 8:
        raise ValueError("يجب أن يكون طول كلمة المرور عدداً صحيحاً لا يقل عن 8.")

    required_groups = [string.ascii_lowercase]
    if use_upper:
        required_groups.append(string.ascii_uppercase)
    if use_digits:
        required_groups.append(string.digits)
    if use_symbols:
        required_groups.append("!@#$%^&*()-_=+[]{}?")

    if length < len(required_groups):
        raise ValueError("الطول أقصر من عدد فئات الأحرف المطلوبة.")

    # ضمان وجود حرف واحد على الأقل من كل فئة مفعّلة
    chars = [secrets.choice(group) for group in required_groups]
    pool = "".join(required_groups)
    chars.extend(secrets.choice(pool) for _ in range(length - len(chars)))

    # خلط عشوائي آمن باستخدام Fisher-Yates عبر secrets.randbelow
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)


if __name__ == "__main__":
    print("كلمة مرور مقترحة:", generate_password(16))
