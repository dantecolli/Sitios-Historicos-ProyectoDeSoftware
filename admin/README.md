## Instalar Dependencias
poetry install
## Iniciar proyecto desde Flask
flask --app main.py run
## Alternativo (--debug para reiniciar la app automaticamente despues de cada cambio)
flask --app main:app run --debug