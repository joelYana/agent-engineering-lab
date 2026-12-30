# Semana 5 (22 dic 2026 - pendiente)

## Qué hice

- Mire y aprendi las primeras lecciones en LangGraph
- Instale LangGraph 1.3.6
- Cree grafo.py con su especificacion y mi primer agente minimo
- Rompi el codigo para predecir fallas o cambios en los resultados
- Tomé las lecciones de Chain y Router
- Probé la regla con 3 consultas difíciles
- Escribí el SPEC.md con 4 nodos, 7 criterios y 7 casos.
- Implementé agente.py con 4 nodos, 12 tests nuevos en test_agente.py
- Probé 2 roturas y un caso 8 que salió de una de ellas
- Implementé elige_camino y arma_grafo con la arista condicional
- 11 tests nuevos escritos primero en rojo
- Probé tres consultas vistas con stream
- Cumplí el criterio de la semana: el agente corre y el estado se actualiza como se espera.
- 4 roturas con las predicciones
- 15 tests nuevos para las 8 palabras, 6 signos
- La funcion elige_camino en agente.py ahora lanza ValueError
- Tome lecciones de Agent y Agent with Memory
- Revision con un subagente con hallazgos comprobados
- En agente.py, agregue cuatro signos mas y el caso '???'
- EXPLICACION.md de agente.py

## Horas (tiempo transcurrido desde que abro el día hasta que lo cierro)

| Día | Cerrado el | Tiempo    |
|-----|------------|-----------|
| D29 | 23 dic     |    16h    |
| D30 | 24 dic     | 2h 15 min |
| D31 | 26 dic     | 1h 20 min |
| D32 | 27 dic     | 1h 30 min |
| D33 | 28 dic     | 4h 40 min |
| D34 | 30 dic     | 18h 20 min |


Días en cero: 0. Con aviso: 0

## Qué funcionó

## Qué falló o me costó

- Crei que .lower tambien resolvia la tilde
- Esperaba un error al devolver una clave que no existe, y el mensaje se perdió sin aviso. Cambie la clave mensaje por respuesta, y en la terminal no aparecio la clave mensaje, las demas si, siempre tengo que verificar en la terminal, no guiarme solo por mensajes de error
- Al inicio copie la forma de Simple Graph, agregando texto a una sola clave.
- Mi regla anterior buscaba pedazos de texto, y "precioso" salía como precio, en el SPEC la nueva regla revisa palabras separadas;la programé el día 31.
- Quite cinco signos de la función en agente.py y ningún test falló, hasta que agregue "¡Quiero saber el costo!". Es por esto que agregue el caso 8, pero aun faltan probar los otros casos. El día 33 los probé por completo.
- Cerré la pestaña que Claude code me abrió en test_agente para hacer los cambios y claude lo interpretó como que rechazaba el cambio y tuve que rehacer el pedido
- Sucedieron dos cosas, primero crei que sin la arista a END, el postulante no recibiria el mensaje y si lo obtuvo; y luego, en agente.py en la funcion clasifica quite "mensualidad" y "dinero" y ningun test cayo, aunque por dentro el agente si estaba dañado. Con esto concluyo que al ver que ningún test falle no me dice si el cambio hizo daño o no.
- El subagente dijo que el criterio 7 estaba cubierto a medias y, al revisar el assert, no era cierto. Se dio otro caso donde al usar el subagente de claude code menciona algo que no es cierto en mi codigo de tests que lo compruebo por lo cual siempre sera seguro revisar por mi cuenta antes de creer en todo lo que dice.

## Pausa

Descansos planificados: 23 y 25 de diciembre. El 23 trabajé para cerrar el día 29.

## Siguiente paso

## Pendientes

## Reflexión

## Acuerdos

### Nuevos acuerdos
