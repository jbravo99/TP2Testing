# TPO2 - Automatización de pruebas y pipeline CI/CD

**Materia:** Testing de Aplicaciones - UADE
**Alumno:** Juan Bautista Bravo

## Descripción

Sistema de descuentos en Python con tests automatizados ejecutados en un
pipeline de Integración Continua (GitHub Actions).

## Estructura del proyecto

```
tpo2/
├── app/
│   ├── __init__.py
│   └── discount_system.py      # Lógica de negocio
├── tests/
│   ├── __init__.py
│   └── test_discount_system.py # Tests automatizados (pytest)
├── resources/                  # Recursos auxiliares
├── .github/workflows/
│   └── ci.yml                  # Pipeline CI/CD
├── main.py                     # Punto de entrada manual
├── pytest.ini                  # Configuración de pytest
├── requirements.txt            # Dependencias
└── README.md
```

## Reglas de negocio

| Tipo de cliente | Descuento base |
|-----------------|----------------|
| regular         | 0%             |
| premium         | 10%            |
| vip             | 20%            |

- Compras >= $10.000 ARS suman +5% adicional.
- El descuento total nunca supera el 30%.

## Cómo ejecutar localmente

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
python main.py

# Ejecutar los tests
pytest

# Generar reporte HTML
pytest --html=reports/report.html --self-contained-html
```

## Pipeline CI/CD

El pipeline se dispara automáticamente en cada `push` a las ramas
`main`, `master` o `develop`, y en cada Pull Request hacia `main` o `master`.

Pasos del pipeline:
1. Checkout del repositorio
2. Configuración de Python 3.11
3. Instalación de dependencias
4. Ejecución de los tests con pytest
5. Generación de reporte HTML con `pytest-html`
6. Subida del reporte como artefacto descargable
