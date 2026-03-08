# Proyecto de Pruebas Unitarias en Python

Este proyecto está listo para ejecutarse y demostrar pruebas unitarias con `pytest`.

## Estructura

```bash
unit_test_project/
├── src/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── calculator.py
│   │   └── string_utils.py
│   └── main.py
├── tests/
│   ├── test_calculator.py
│   └── test_string_utils.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Instalación

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Instala dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar la app

```bash
python src/main.py
```

## Ejecutar pruebas unitarias

```bash
pytest
```

## Ejecutar pruebas con cobertura

```bash
pytest --cov=src/app --cov-report=term-missing
```

## Qué incluye

- Clase `Calculator` con operaciones básicas
- Funciones de utilidades de texto
- Pruebas unitarias con casos positivos y negativos
- Configuración mínima profesional para subir a plataforma, GitHub o usar en clase

## Resultado esperado

Al correr `pytest`, todas las pruebas deben pasar correctamente.
