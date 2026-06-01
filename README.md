## 1. Crear un Ambiente Virtual (Virtual Enviroment)

Crear un virtual enviroment para instalar las librerías necesarias en python.

````shell
python3 -m venv .venv
````

## 2. Iniciar el Virtual Enviroment

Iniciar el virtual enviroment para instalar las librerías necesarias para el proyecto

````shell
source .venv/bin/activate
````

## 3. Actualizar PIP

Actualizar el instalador de paquetes de Python pip.

````shell
pip install --upgrade pip
````
## 4. Instalar el micro-framework web.py

Instalar el micro-famework web.py para la creación de Aplicaciones Web Utilizando Python.

````shell
pip install web.py
````

## 5. Crear el archivo requirements.txt

Crear el archivo requirement.txt con la lista de las librerías y versiones de cada una, necesarias para el proyecto.

````shell
pip freeze > requirements.txt
````

## 6. Crear el archivo runtime.txt

Crear el archivo runtime.txt con la versión de Python3 utilizada.

````shell
python3 -V > runtime.txt
````

## 7. Crear el archivo .gitignore

Crear el archivo .gitignore para indicar las carpetas y archivos que no se van a sincornizar con el repositorio

````shell
*.pyc
_pycache_/
.venv/
````

## 8. Indexar las carpetas y archivos

Indexar las carpetas y arhivos creados o modificados.

````shell
git add.
````

## 9. Crear el punto de control commit

Crear el punto de control con los cambios realizados al proyecto.

````shell
git commit -m "CREATED configuración del virtual enviroment"
````

## 10. Sincronizar los cambios al repositorio

Sincronizar los cambios realizados del proyecto con el repositorio.

````shell
git push -u origin main
````