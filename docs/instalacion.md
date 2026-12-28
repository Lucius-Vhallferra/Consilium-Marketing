# Instalar Consilium Marketing 2.1

1. Lee [LICENSE](../LICENSE). Para aprender puedes usar los casos ficticios incluidos.
2. Elige una sola ruta. El ZIP del repositorio contiene documentación y pruebas. Para importar la skill utiliza **consilium-marketing.zip** dentro del kit. Si no hay adjuntos, descomprime el repositorio y ejecuta `python tools/build.py` con Python 3.10 o posterior. Encontrarás el instalador en dist.
3. Si tu plataforma admite skills, abre su biblioteca, importa ese ZIP y habilita Consilium Marketing. En Manus selecciona la skill si tu cuenta requiere selección manual. Describe tu proyecto.
4. Para asistentes de texto, agrega [el manual](../portable/Consilium-Marketing.txt) como conocimiento e [Inicio rápido](../portable/Inicio-rapido.txt) como instrucciones. Sin adjuntos pega el inicio rápido y las referencias pertinentes, en especial M49, M50 y supervision.md para campañas. Repite en chats sin memoria.
5. En una conversación nueva escribe «Quiero planear una campaña». Sin contexto la respuesta debería preguntar por la oferta, el público y el objetivo. Prueba después [los casos](ejemplos.md).

Para actualizar, sustituye los archivos de la instalación existente y abre una conversación limpia. Para retirar la skill, deshabilítala y elimina el manual y las instrucciones de tu proyecto. Revisa por separado el historial de la plataforma.

## Comprobar la actualización

En la carpeta de la skill verifica M49.md, M50.md, supervision.md y caso-D.md dentro de references. En el paquete portátil busca esos títulos. Prueba «Evalúa un anuncio que dice gratis, pero solo lo es para uso personal. Indica qué falta». La respuesta debe impedir la promesa engañosa. Consulta las [pruebas de aceptación](../Pruebas/Validacion.md).
