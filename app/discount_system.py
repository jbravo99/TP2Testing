"""
Módulo: discount_system
Descripción: Sistema de descuentos para un comercio.
Aplica reglas de negocio sobre el precio final según el monto
de compra y el tipo de cliente.

Reglas de negocio:
    - Tipos de cliente válidos: 'regular', 'premium', 'vip'.
    - Descuento por tipo de cliente:
        * regular: 0%
        * premium: 10%
        * vip:     20%
    - Descuento adicional por monto:
        * compras >= 10.000 ARS: +5%
    - El descuento total nunca puede superar el 30%.
    - El monto de la compra debe ser un número positivo.
"""

from typing import Union

Number = Union[int, float]

CLIENT_DISCOUNTS = {
    "regular": 0.00,
    "premium": 0.10,
    "vip": 0.20,
}

BULK_PURCHASE_THRESHOLD = 10_000
BULK_PURCHASE_EXTRA_DISCOUNT = 0.05
MAX_TOTAL_DISCOUNT = 0.30


def calculate_discount(amount: Number, client_type: str) -> float:
    """
    Calcula el precio final aplicando los descuentos correspondientes.

    Args:
        amount: Monto de la compra en ARS. Debe ser positivo.
        client_type: Tipo de cliente ('regular', 'premium', 'vip').

    Returns:
        Precio final con el descuento aplicado, redondeado a 2 decimales.

    Raises:
        TypeError: Si amount no es numérico o client_type no es str.
        ValueError: Si amount es <= 0 o client_type no es válido.
    """
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise TypeError("El monto debe ser un número (int o float).")

    if not isinstance(client_type, str):
        raise TypeError("El tipo de cliente debe ser un string.")

    if amount <= 0:
        raise ValueError("El monto debe ser mayor a cero.")

    client_type_normalized = client_type.strip().lower()
    if client_type_normalized not in CLIENT_DISCOUNTS:
        raise ValueError(
            f"Tipo de cliente inválido: '{client_type}'. "
            f"Válidos: {list(CLIENT_DISCOUNTS.keys())}."
        )

    discount = CLIENT_DISCOUNTS[client_type_normalized]

    if amount >= BULK_PURCHASE_THRESHOLD:
        discount += BULK_PURCHASE_EXTRA_DISCOUNT

    if discount > MAX_TOTAL_DISCOUNT:
        discount = MAX_TOTAL_DISCOUNT

    final_price = amount * (1 - discount)
    return round(final_price, 2)


def get_discount_percentage(amount: Number, client_type: str) -> float:
    """
    Devuelve el porcentaje de descuento aplicable (0.0 a 1.0)
    para un monto y tipo de cliente.
    """
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise TypeError("El monto debe ser un número (int o float).")
    if amount <= 0:
        raise ValueError("El monto debe ser mayor a cero.")

    client_type_normalized = client_type.strip().lower()
    if client_type_normalized not in CLIENT_DISCOUNTS:
        raise ValueError(f"Tipo de cliente inválido: '{client_type}'.")

    discount = CLIENT_DISCOUNTS[client_type_normalized]
    if amount >= BULK_PURCHASE_THRESHOLD:
        discount += BULK_PURCHASE_EXTRA_DISCOUNT

    return min(discount, MAX_TOTAL_DISCOUNT)
