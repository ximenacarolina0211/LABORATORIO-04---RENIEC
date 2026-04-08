# LABORATORIO 04 - RENIEC

Aplicacion web sencilla en Flask para consultar si un DNI corresponde a un miembro de mesa.

## Requisitos

- Python 3.11 o superior
- pip
- Docker Desktop opcional

## Estructura

```text
caso02-reniec/
|-- app.py
|-- requirements.txt
|-- Dockerfile
|-- Dockerfile.optimizado
|-- Dockerfile.multistage
`-- README.md
```

## Iniciar la aplicacion en local

1. Abrir una terminal en la carpeta del proyecto.
2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicacion:

```bash
python app.py
```

4. Abrir el navegador en:

```text
http://localhost:5000
```

## Como probar

- En la pantalla principal ingresa un DNI.
- Si usas `12345678`, la app mostrara un resultado positivo de ejemplo.
- Cualquier otro DNI devolvera un resultado negativo de ejemplo.

## Ejecutar con Docker

### Imagen base

```bash
docker build -t reniec-app .
docker run -d -p 5000:5000 --name reniec-container reniec-app
```

### Imagen optimizada

```bash
docker build -f Dockerfile.optimizado -t reniec-app:optimizado .
docker run -d -p 5000:5000 --name reniec-optimizado reniec-app:optimizado
```

### Imagen multistage

```bash
docker build -f Dockerfile.multistage -t reniec-app:multistage .
docker run -d -p 5000:5000 --name reniec-multistage reniec-app:multistage
```

Luego abre `http://localhost:5000`.

## Notas

- La aplicacion usa datos simulados para la consulta.
- El servicio escucha en el puerto `5000`.
