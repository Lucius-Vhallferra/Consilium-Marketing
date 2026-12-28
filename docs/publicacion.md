# Publicación de Consilium Marketing 2.0

1. Ejecuta `python tools/build.py` y `python -m unittest discover -s tests` desde la raíz con Python 3.10 o posterior. Verifica que los cambios en portable correspondan a las fuentes.
2. Revisa la licencia, la autoría y los datos de los ejemplos. Comprueba el manual PDF y la calculadora sin conexión.
3. Tras verificar la rama principal, crea la etiqueta v2.0 sobre el commit probado y una publicación del mismo nombre. Adjunta los dos ZIP de dist correspondientes a 2.0 y el PDF de Manual. El flujo manual de publicación genera esos tres archivos desde la etiqueta v2.0 y crea la publicación.
4. Compara los adjuntos descargados con los paquetes locales. Conserva las etiquetas anteriores.
