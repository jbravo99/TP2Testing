"""
main.py
Punto de entrada del sistema de descuentos.
Permite ejecutar manualmente algunos casos de ejemplo.
"""

from app.discount_system import calculate_discount, get_discount_percentage


def main() -> None:
    ejemplos = [
        (5_000, "regular"),
        (5_000, "premium"),
        (15_000, "vip"),
        (12_000, "premium"),
    ]

    print("=== Sistema de Descuentos ===")
    for monto, tipo in ejemplos:
        precio_final = calculate_discount(monto, tipo)
        porcentaje = get_discount_percentage(monto, tipo) * 100
        print(
            f"Monto: ${monto:>8,.2f} | Cliente: {tipo:<7} "
            f"| Descuento: {porcentaje:>4.1f}% | Precio final: ${precio_final:,.2f}"
        )


if __name__ == "__main__":
    main()
