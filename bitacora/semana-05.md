# Semana 5 (22 dic 2026 - 31 dic 2026)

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
- Evidencia del entregable: spec en agente-minimo/SPEC.md, agente en agente-minimo/agente.py, 44 tests en agente-minimo/test_agente.py, explicación en agente-minimo/EXPLICACION.md y suite completa en 200 passed desde la raíz.

## Horas (tiempo transcurrido desde que abro el día hasta que lo cierro)

| Día | Cerrado el | Tiempo    |
|-----|------------|-----------|
| D29 | 23 dic     |    16h    |
| D30 | 24 dic     | 2h 15 min |
| D31 | 26 dic     | 1h 20 min |
| D32 | 27 dic     | 1h 30 min |
| D33 | 28 dic     | 4h 40 min |
| D34 | 30 dic     | 18h 20 min|
| D35 | 31 dic     |   50 min  |

Días en cero: 0. Con aviso: 0

## Qué funcionó

- Romper fracciones de código a propósito y predecir que tests caen, como lo fue en agente.py, y comprobarlos con pytest para ver si entiendo en flujo de mi programa y descubrir huecos en el.

- Seguir el camino de un caso para ver su flujo con Langgrapgh, en agente.py, con un caso con: "Cuanto cuesta la carrera?", con stream vi que nodos interactuan y lo que escriben y el mensaje final al postulante.

- Escribir los tests en rojo antes del código, en test_agente.py todos los tests con raise NotImplementedError para mapear que fallan porque no estan implementados. Con esto, por ejemplo, cuando elige_camino ya estaba hecha, pasaron 3 y siguieron en rojo 8, así entendi que solo faltaba arma_grafo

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

Martes 22 dic: abrí el D29 a las 7:56 p. m. y avisé a las 10:20 p. m. que lo terminaba al día siguiente.

Miércoles 23 dic: descanso planificado, pero trabajé para cerrar el D29.

Viernes 25 dic: descanso planificado.

Miércoles 30 dic: cerré el D34. Avisé a las 5:48 p. m. que el D35 pasaba al 31 porque salía.

## Siguiente paso

Semana 6: LangGraph II (memoria y human-in-the-loop), en un chat nuevo.

## Pendientes

- test_default sin assert en cs50p/clase5/test_hello.py y cs50p/clase5/test/test_hello.py, línea 4 en ambos.

- Casos golden: sin fecha. Falta confirmar con mi papá si son urgentes (Pulsar sale en enero).

- Decidir cuándo el agente usa un modelo de lenguaje y quién paga la clave.

## Reflexión

Ahora que me introduje a LangGraph y pude conocer un poco de como funciona, siento que logre captar lo esencial en cuanto a como se logra la secuencia de pasos para que desde algo minimo como una consulta de admision pueda escalar por una serie de nodos y pasos para resultar en un mensaje final, en un principio pense que LangGraph iba a ser como una interfaz sin codigo, o no se si es asi, o esto me espera full codigo lo de agentes y LangGraph pero se que como me fue en Python, voy por buen camino para afianzar mi conocimiento y estar en un nivel intermedio-avanzado para producir mis propios agentes en el futuro.

En cuanto a la constancia, me motivaba que ya estamos cerrando el año, queria acabar haciendo bien las cosas, y siento q va a continuar con el siguiente año, aunq tenga un viaje proximo y comience clases de verano, esto no va a terminar, y voy a ser disciplinado porque se siente bien acabar a las horas correctas y no como mi desempeño en las primeras semanas.

Sobre mi tesis, me gusto la forma como se anclaba cada cosa nueva que aprendia con Claude, es algo nuevo que me gustaria que continue o que se impulse cuando algo se acerca demasiado, siento que me ayudo a profundizar en lo que hare.

## Acuerdos

- Comunicación (alarma a las 8 p. m.): parcial. No escribí a las 8 el domingo 27 ni el martes 29; abrí a las 8:57 y a las 9:24 p. m. El 30 sí avisé antes.

- Constancia (un día del plan por día, antes de las 8 p. m. y sin pasar de 5 h): parcial. Cinco de los siete días se cerraron en menos de 5 h; el D29 y el D34 cruzaron la noche, con 16 h y 18 h 20 min.

- Descansos planificados (23 y 25): el 25 cumplido; el 23 trabajé.

- Fecha límite (miércoles 30): no cumplida por un día. La semana se cierra el jueves 31.

### Nuevos acuerdos

- Comunicación: alarma diaria a las 8 p. m. en el celular. Si cuando suena no trabajé, mando una línea al chat ("hoy no trabajo" o "empiezo ahora"). Verificación: los mensajes con hora en el chat. Lo mantengo.

- Constancia: un día del plan por cada día que no sea descanso, empezando antes de las 8 pm para cerrarlo en la misma sentada. Verificación: la columna de horas no pasa de 5h. Lo mantengo. 

- Descansos planificados: del 1 al 5 de enero por viaje familiar. Retomo el mismo 6

- Fecha límite: martes 12 enero. No hay margen mas que los dias de descanso.
