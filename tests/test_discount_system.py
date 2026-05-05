"""
test_discount_system.py
Tests automatizados con pytest para el módulo discount_system.

Cobertura:
    - Casos exitosos (happy path)
    - Casos de error (entradas inválidas)
    - Casos borde (límites de las reglas de negocio)
"""

import pytest
from app.discount_system import (
    calculate_discount,
    get_discount_percentage,
    BULK_PURCHASE_THRESHOLD,
    MAX_TOTAL_DISCOUNT,
)


# ---------------------------------------------------------------------------
# 1. CASOS EXITOSOS
# ---------------------------------------------------------------------------

class TestCasosExitosos:
    """Verifica que el cálculo sea correcto bajo entradas válidas."""

    def test_cliente_regular_sin_descuento_extra(self):
        """Cliente regular con compra menor al umbral: 0% de descuento."""
        resultado = calculate_discount(5_000, "regular")
        assert resultado == 5_000.00

    def test_cliente_premium_con_descuento_base(self):
        """Cliente premium con compra menor al umbral: 10% de descuento."""
        resultado = calculate_discount(5_000, "premium")
        assert resultado == 4_500.00

    def test_cliente_vip_con_compra_grande(self):
        """Cliente VIP con compra >= 10.000: 20% + 5% = 25% de descuento."""
        resultado = calculate_discount(15_000, "vip")
        # 15.000 * (1 - 0.25) = 11.250
        assert resultado == 11_250.00

    def test_normalizacion_tipo_cliente(self):
        """El tipo de cliente debe normalizarse (mayúsculas y espacios)."""
        assert calculate_discount(1_000, "PREMIUM") == 900.00
        assert calculate_discount(1_000, "  vip  ") == 800.00


# ---------------------------------------------------------------------------
# 2. CASOS DE ERROR
# ---------------------------------------------------------------------------

class TestCasosDeError:
    """Verifica que se levanten las excepciones esperadas."""

    def test_monto_negativo_lanza_value_error(self):
        with pytest.raises(ValueError, match="mayor a cero"):
            calculate_discount(-100, "regular")

    def test_monto_cero_lanza_value_error(self):
        with pytest.raises(ValueError, match="mayor a cero"):
            calculate_discount(0, "premium")

    def test_tipo_cliente_invalido_lanza_value_error(self):
        with pytest.raises(ValueError, match="Tipo de cliente inválido"):
            calculate_discount(1_000, "platinum")

    def test_monto_no_numerico_lanza_type_error(self):
        with pytest.raises(TypeError):
            calculate_discount("mil", "regular")

    def test_monto_booleano_lanza_type_error(self):
        """bool es subclase de int en Python; el sistema debe rechazarlo."""
        with pytest.raises(TypeError):
            calculate_discount(True, "regular")


# ---------------------------------------------------------------------------
# 3. CASOS BORDE (EDGE CASES)
# ---------------------------------------------------------------------------

class TestCasosBorde:
    """Verifica los límites exactos de las reglas de negocio."""

    def test_monto_exacto_en_umbral_aplica_descuento_extra(self):
        """Compra de exactamente 10.000 (umbral): debe aplicar el +5%."""
        # regular (0%) + bulk (5%) = 5%
        resultado = calculate_discount(BULK_PURCHASE_THRESHOLD, "regular")
        assert resultado == 9_500.00

    def test_monto_justo_debajo_del_umbral_no_aplica_extra(self):
        """Compra de 9.999,99 (apenas debajo): NO aplica el +5%."""
        resultado = calculate_discount(9_999.99, "regular")
        assert resultado == 9_999.99  # 0% de descuento

    def test_descuento_maximo_no_supera_30_por_ciento(self):
        """VIP con compra grande: 20% + 5% = 25% (bajo el tope del 30%)."""
        porcentaje = get_discount_percentage(50_000, "vip")
        assert porcentaje == 0.25
        assert porcentaje <= MAX_TOTAL_DISCOUNT

    def test_monto_minimo_positivo(self):
        """Monto positivo muy pequeño debe procesarse correctamente."""
        resultado = calculate_discount(0.01, "premium")
        # 0.01 * 0.9 = 0.009 -> redondeado a 2 decimales = 0.01
        assert resultado == 0.01


# ---------------------------------------------------------------------------
# 4. PARAMETRIZACIÓN (extra)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "monto, tipo, esperado",
    [
        (1_000, "regular", 1_000.00),
        (1_000, "premium", 900.00),
        (1_000, "vip", 800.00),
        (10_000, "premium", 8_500.00),  # 10% + 5% = 15%
        (10_000, "vip", 7_500.00),      # 20% + 5% = 25%
    ],
)
def test_calculo_parametrizado(monto, tipo, esperado):
    """Verifica múltiples combinaciones válidas con un solo test."""
    assert calculate_discount(monto, tipo) == esperado
