# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Comandos

El entorno virtual está en `.venv/` (Python 3.14). No hay build ni linter configurados.

```sh
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest                      # toda la suite, desde la raíz
.venv/bin/python -m pytest cs50p/pset5/plates   # una carpeta
.venv/bin/python -m pytest calculadora-notas/test_calculadora_sisop.py::test_decimal   # un test
```

Al instalar un paquete nuevo, actualizar `requirements.txt` (versiones fijadas).

## Reglas

- No edites nada en cs50p/
- No hagas commit ni push
- Las claves, como COINCAP_API_KEY, van en variables de entorno y nunca en el repo, porque es público

## Convenciones de código y tests

- Varios ejercicios repiten nombre de módulo (`bank.py`, `plates.py`, `calculator.py`, `hello.py`). Hoy la suite pasa completa, pero añadir tests junto a uno de los duplicados puede hacer que pytest importe el módulo equivocado o falle al recolectar.
- Los casos esperados se especifican como comentarios al inicio del archivo antes de escribir los tests.