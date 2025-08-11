#!/usr/bin/env python3
"""
EqualHaskell - CLI text comparison tool with Haskell core.
"""

import os
import sys

# ==== Ajuste para que funcione después de instalar en /usr/local/bin ====
# Ruta base donde estarán los módulos y el binario Haskell
BASE_DIR = "/usr/local/lib/equalhaskell"

# Agregar /usr/local/lib/equalhaskell y su subcarpeta cli/ al sys.path
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, os.path.join(BASE_DIR, "cli"))

# Importar módulos después de ajustar sys.path
from cli import parser, file_handler, executor, output_handler


def main():
    # 1. Parse CLI arguments
    file1_path, file2_path = parser.parse_arguments()

    # 2. Verificar archivos
    abs_file1, abs_file2 = file_handler.verify_files(file1_path, file2_path)

    # 3. Ejecutar binario Haskell
    binary_path = os.path.join(BASE_DIR, "compareText")
    output_text = executor.run_comparison(abs_file1, abs_file2, binary_path=binary_path)

    # 4. Guardar log y mostrar resumen
    log_path = output_handler.save_log(output_text, abs_file1)
    output_handler.show_summary(output_text, log_path)

    print(f"[INFO] Log saved at: {log_path}")


if __name__ == "__main__":
    main()
