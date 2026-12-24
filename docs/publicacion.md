# Publicar la edición 1.0 en GitHub

1. Confirma derechos, identidad, disponibilidad del nombre, revisión jurídica de LICENSE y canal de atención comercial. Revisa que solo haya ejemplos ficticios.
2. Usa Python 3.10 o posterior desde la raíz. Ejecuta `python tools/build.py` y `python -m unittest discover -s tests`. Se generan el manual, el instalador y el paquete de usuario. Comprueba los cambios antes de incorporarlos.
3. Crea un repositorio público llamado consilium-marketing sin plantilla de licencia ni README adicional. Sube el contenido de la raíz, incluidos .github y .gitignore. Evita incluir dist o los ZIP de entrega en el historial. Verifica que README.md esté en la raíz.
4. Habilita Issues y los reportes privados de seguridad. Comprueba las dos plantillas y el canal privado para interesados. Comprueba que el flujo de pruebas termine correctamente.
5. Crea una publicación con etiqueta v1.0. Adjunta dist/consilium-marketing.zip y dist/Consilium-Marketing-1.0-Kit.zip. Indica cuál es el instalador y enlaza LICENSE. Prueba la descarga como visitante y revisa la presentación de CITATION.cff.

La licencia personalizada puede aparecer sin clasificación automática en GitHub. Mantén visible la distinción entre uso no comercial y uso sujeto a acuerdo de pago.
