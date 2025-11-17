# Tarea 4 - Desarrollo Web
   
   ## Descripción
   Esta tarea incluye una nueva funcionalidad para la pagina web con el fin de poder evaluar los avisos de adopcion y conseguir un promedio de nota. Para ello se utilizo Spring y ciertas bibliotecas como Thymeleaf.
   ## Decisiones tomadas
   - Agregué un par de comentarios en el código para que se vea qué hace cada código
   - Al hacer las validaciones con W3C salen errores por el lenguaje de Thymeleaf, pero al hacer las validaciones con el código fuente de la página sale todo bien.
   - Se hizo un fragmento para hacer la tabla y asi linkear ese fragmento en el index
   - Utilice fetch para las llamadas asincronas en javascript
   - Decidí hacer consultas separadas para cada entidad (aviso_adopcion, comuna, nota) en lugar de un porque así el código queda más organizado y cada parte se puede mantener por separado. Además, es más fácil reutilizar cada repository en otras funcionalidades.
   
   