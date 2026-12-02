# Contribuir paquetes

Las propuestas de paquetes se envían mediante pull request dirigido a `main`. El mantenedor revisa y aprueba cada cambio antes de incorporarlo.

## Añadir un paquete

1. Crea una carpeta `windows-x86_64/packages/<nombre>/<versión>/`.
2. Añade `package.json` y los archivos que instalará el paquete.
3. Declara únicamente comandos incluidos en el ZIP y dependencias que existan en este repositorio.
4. Ejecuta `python tools/build_repo.py` para generar el ZIP, calcular su SHA-256 y actualizar el índice.
5. Incluye en el pull request la receta, los archivos fuente, el ZIP generado y `windows-x86_64/packages.json`.
6. Describe qué instala el paquete, de dónde procede el software y cómo se comprobó en Windows x86_64.

## Revisión

El mantenedor comprobará que la receta corresponde al contenido del ZIP, que el hash coincide, que las rutas extraídas son seguras y que los comandos declarados funcionan en Windows x86_64. No se aceptarán cambios que oculten descargas adicionales o ejecuten acciones ajenas a la descripción del paquete.

El repositorio es privado. Para enviar un pull request necesitas acceso al repositorio de GitHub. No incluyas contraseñas, tokens ni otros secretos en recetas, archivos o comentarios.
