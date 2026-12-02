# termuxwin-packages

Repositorio independiente de paquetes para TermuxWin en Windows x86_64. El gestor descarga los ZIP declarados en `windows-x86_64/packages.json`, verifica su SHA-256 y los instala dentro del prefijo local del usuario.

## Contenido

- `windows-x86_64/packages/`: recetas y archivos fuente organizados por paquete y versión.
- `windows-x86_64/archives/`: ZIP generados y publicados junto al índice.
- `windows-x86_64/packages.json`: índice consumido por `pkg`.
- `windows-x86_64/packages.schema.json`: esquema del índice.
- `tools/build_repo.py`: empaqueta las recetas, calcula hashes y actualiza el índice.

## Crear o actualizar un paquete

Toda contribución de paquetes debe entrar mediante **pull request** hacia `main`. No subas paquetes directamente a la rama principal. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) antes de preparar la propuesta.

Crea `windows-x86_64/packages/<nombre>/<versión>/package.json` y añade los archivos que se instalarán. Ejemplo de receta:

```json
{
  "description": "Descripción breve del paquete.",
  "files": ["programa.cmd"],
  "binaries": { "programa": "programa.cmd" },
  "dependencies": []
}
```

Construcción para desarrollo local:

```powershell
python tools\build_repo.py --local
```

Construcción para publicar en GitHub:

```powershell
python tools\build_repo.py
```

El modo de publicación escribe enlaces HTTPS al contenido de la rama `main`. Publica juntos el ZIP generado y `packages.json` para que cada hash y URL correspondan al mismo paquete.

## Instalar desde una copia local

Desde el proyecto TermuxWin, pasa la ruta completa al índice local:

```cmd
pkg --index C:\ruta\termuxwin-packages\windows-x86_64\packages.json install hello
```

Los paquetes deben ser compilados para Windows x86_64. No se pueden instalar directamente APKs o binarios Linux del repositorio oficial de Termux.
