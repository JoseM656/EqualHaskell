# EqualHaskell

EqualHaskell es una herramienta de comparación de archivos impulsada por un núcleo en Haskell, 
diseñado para detectar y registrar diferencias de forma rápida y precisa, 
funciona desde la terminal y genera un log detallado con las diferencias encontradas.

EqualHaskell is a file comparison tool powered by a Haskell core, 
designed to quickly and accurately detect and log differences. 
Works from the terminal and generates a detailed log with the differences found.

Para clonar - to clon
- git clone https://github.com/JoseM656/EqualHaskell.git
- cd EqualHaskell
- sudo make install

Uso - Usage
- equalhaskell -r file1.txt = file2.txt
Example:
- equalhaskell -r /home/user/code1.py = /home/user/code2.py

Estructura del proyecto - Project Structure

EqualHaskell/
├── Makefile
├── main.py
├── compareText
├── lib/
│   └── libgmp.so.10
├── cli/
│   ├── parser.py
│   ├── file_handler.py
│   ├── executor.py
│   └── output_handler.py
└── dev/
    └── compareText.hs


Desintalar - Uninstallation
(In the Makefile directory)
- sudo make uninstall

License - Licencia
This project is licensed under the MIT License.
Este proyecto está licenciado bajo la MIT License.

Soon as possible i will upload for apt and xbps repositories :)
Voy a subir la herramienta a los repositorios de apt y xbps lo mas pronto posible :)
