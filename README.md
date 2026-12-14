# Sistema de Inventario de Tienda

## Tecnologías utilizadas

- **Python 3**.
- Biblioteca estándar de Python:
  - `input()` y `print()` para la interacción por consola.
  - `match/case` para procesar las opciones del menú.
- `pip` para la instalación de dependencias.
- Archivos de configuración del proyecto:
  - `requirements.txt` para declarar las dependencias del entorno.

El código fuente principal no importa ni utiliza `pandas`, `numpy`, `matplotlib`, `requests` u otras bibliotecas externas. Estas bibliotecas aparecen listadas en `requirements.txt`, pero no son necesarias para ejecutar el programa actual. El script sí usa funciones incorporadas en Python 3.

## Requisitos previos

- Python **3.10 o superior**, debido al uso de `match/case`.
- `pip` instalado junto con Python.
- Git, si se va a clonar el repositorio.
- Una terminal: CMD o PowerShell en Windows, o una terminal en Linux/macOS.

Para comprobar las versiones instaladas:

```bash
python --version
pip --version
git --version
```

En Linux/macOS puede que los comandos usen `python3` y `pip3` en lugar de `python` y `pip`.

## Clonar el repositorio

Desde una terminal, elige una carpeta de trabajo y ejecuta:

```bash
git clone https://github.com/HANNA21H/Momento1.git
cd Momento1
```

> Si Git no está instalado, descarga el repositorio desde GitHub y extrae el archivo ZIP. Después, abre una terminal dentro de la carpeta extraída.

## Instalación y configuración de Python

### Windows

1. Descarga Python desde https://www.python.org/downloads/windows/.
2. Durante la instalación, activa la opción **Add Python to PATH**.
3. Completa la instalación.
4. Abre una nueva terminal y verifica Python:

```cmd
python --version
```

### Linux

Instala Python con el administrador de paquetes de tu distribución. Por ejemplo, en Debian o Ubuntu:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

### macOS

Instala Python 3 desde https://www.python.org/downloads/macos/ o mediante Homebrew:

```bash
brew install python
python3 --version
```

## Creación del entorno virtual

Desde la raíz del proyecto, donde están `README.md` y `requirements.txt`, crea el entorno virtual:

```bash
python -m venv venv
```

En Linux/macOS, si `python` no está disponible, usa:

```bash
python3 -m venv venv
```

Esto crea una carpeta local llamada `venv` que contiene el entorno aislado de Python.

## Activación del entorno virtual

### CMD de Windows

```cmd
venv\Scripts\activate.bat
```

### PowerShell de Windows

```powershell
venv\Scripts\Activate.ps1
```

Si PowerShell impide la ejecución de scripts, puedes habilitar scripts locales únicamente para el usuario actual:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
source venv/bin/activate
```

Cuando el entorno esté activo, el nombre `(venv)` aparecerá al inicio de la terminal.

Para salir del entorno virtual:

```bash
deactivate
```

## Instalación de dependencias

Con el entorno virtual activo, instala las dependencias declaradas en `requirements.txt`:

```bash
pip install -r requirements.txt
```

En algunos equipos puede ser necesario usar `python -m pip install -r requirements.txt` o `python3 -m pip install -r requirements.txt`.

## Variables de entorno

No aplica. El proyecto actual no solicita variables de entorno ni carga archivos `.env`.

## Configuración de la base de datos

No aplica. El proyecto no utiliza una base de datos. El inventario se guarda en la variable `tienda` dentro de `src/inventario_tienda.py` y desaparece al finalizar el programa.

## Ejecutar el proyecto

Desde la raíz del repositorio y con el entorno virtual activo:

```bash
python src/inventario_tienda.py
```

En Linux/macOS, si corresponde:

```bash
python3 src/inventario_tienda.py
```

Al ejecutarse, se mostrará el siguiente menú:

```text
A. Nuevo producto
B. Listar inventario
C. Valor del inventario
D. Terminar
```

- Pulsa `A` para añadir un producto.
- Pulsa `B` para listar los productos registrados durante esta ejecución.
- Pulsa `C` para mostrar el valor total del inventario.
- Pulsa `D` para salir.

Ejemplo de ejecución de la opción `A`:

```text
Que quieres hacer: A
Que producto es: Cuaderno
Cuanto cuesta: 5.50
Cuantas unidades hay: 10
Listo, producto anotado
```

## Estructura del proyecto

```text
Momento1/
├── .github/              # Archivos relacionados con la configuración del repositorio
├── .git/                 # Metadatos locales de Git
├── src/
│   └── inventario_tienda.py  # Aplicación principal de consola
├── .venv/                # Entorno virtual local existente en algunas instalaciones
├── README.md             # Documentación del proyecto
└── requirements.txt      # Dependencias declaradas para el entorno Python
```

### Archivos principales

- **`src/inventario_tienda.py`**: contiene el programa completo. Define el diccionario `tienda`, las funciones para añadir y listar productos, calcular el valor del inventario y mostrar el menú interactivo.
- **`requirements.txt`**: lista las versiones de las dependencias Python declaradas para el entorno.
- **`README.md`**: explica la instalación, configuración y uso del proyecto.
- **`.venv/`**: entorno virtual que puede existir localmente en el equipo; no es parte del código fuente necesario.

## Solución de errores frecuentes

### `python` no se reconoce como comando

En Windows, vuelve a ejecutar el instalador de Python y habilita **Add Python to PATH**. También puedes verificar si está disponible como `py`:

```cmd
py --version
py -m venv venv
```

Si tienes varias instalaciones de Python en Linux/macOS, usa `python3` en lugar de `python`.

### La activación no funciona en PowerShell

Comprueba que estés dentro de la raíz del proyecto y ejecuta:

```powershell
.\venv\Scripts\Activate.ps1
```

Si aparece un bloqueo de ejecución de scripts, usa el comando de cambio de política indicado anteriormente o abre el proyecto desde CMD.

### `pip` no instala las dependencias

Activa primero el entorno virtual y prueba:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

En Linux/macOS:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

### Error `SyntaxError` al ejecutar el programa

La causa más probable es que la versión de Python sea anterior a 3.10. Comprueba:

```bash
python --version
```

Instala Python 3.10 o una versión posterior y vuelve a ejecutar el programa.

### Los datos desaparecen al cerrar el programa

Es el comportamiento esperado. La aplicación usa memoria temporal y no incluye persistencia ni base de datos.

## Autores y colaboradores

- **HANNA21H** — autora registrada en el historial Git del repositorio.

Si deseas colaborar:

1. Crea una rama desde `main`:

```bash
git checkout -b nombre-de-tu-rama
```

2. Realiza tus cambios y verifica el funcionamiento del programa.
3. Crea un commit y envía la rama al repositorio remoto:

```bash
git add src/inventario_tienda.py
git commit -m "Describe el cambio"
git push origin nombre-de-tu-rama
```
