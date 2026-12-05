"""Comprueba que cada lección del módulo 05 imprime lo que dice su «SALIDA ESPERADA».

Para quien mantiene el material: ejecútalo después de cambiar una lección o de
actualizar una biblioteca. No lo necesitas para estudiar.

Requisitos: internet, PostgreSQL con la base banco_python (PGPASSWORD exportada)
y Floci arrancado (07_nube_con_floci/docker-compose.yml).

Uso:  python 05_ingenieria_de_datos/verificar_lecciones.py
"""

import re
import subprocess
import sys
from pathlib import Path

MODULO = Path(__file__).parent


def lineas_esperadas(texto: str) -> list[str]:
    esperadas = []
    for bloque in re.findall(r"# SALIDA ESPERADA[^\n]*\n((?:#   [^\n]*\n)+)", texto):
        esperadas += [linea[4:].rstrip() for linea in bloque.splitlines()]
    return esperadas


def verificar(leccion: Path) -> bool:
    texto = leccion.read_text(encoding="utf-8")
    if "def test_" in texto:  # la lección es un archivo de pytest
        r = subprocess.run([sys.executable, "-m", "pytest", str(leccion), "-q", "-p", "no:cacheprovider"],
                           capture_output=True, text=True)
        print(f"{'OK ' if r.returncode == 0 else 'MAL'} {leccion.relative_to(MODULO)}  ({r.stdout.strip().splitlines()[-1]})")
        return r.returncode == 0
    r = subprocess.run([sys.executable, str(leccion)], capture_output=True, text=True, cwd=leccion.parent, timeout=600)
    salida = [linea.rstrip() for linea in r.stdout.splitlines()]
    esperadas = lineas_esperadas(texto)
    faltan = [linea for linea in esperadas if linea not in salida]
    correcto = r.returncode == 0 and not faltan
    print(f"{'OK ' if correcto else 'MAL'} {leccion.relative_to(MODULO)}  ({len(esperadas)} líneas esperadas)")
    for linea in faltan:
        print("     no apareció:", linea)
    if r.returncode != 0 and r.stderr.strip():
        print("    ", r.stderr.strip().splitlines()[-1])
    return correcto


def main() -> int:
    fallos = sum(not verificar(leccion) for leccion in sorted(MODULO.glob("0*/0*/0*.py")))
    print(f"\n{fallos} lección(es) con diferencias")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
