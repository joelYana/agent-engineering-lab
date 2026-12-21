# Semana 4 (6 dic - 21 dic)

## Qué hice

- Lei la guia de buenas practicas
- Abri claude code en modo plan y audite la IA con mi codigo de la calculadora
- Cree CLAUDE.md
- Elegir la nueva feature de la calculadora nueva para cualquier curso y su especificacion en SPEC.md con la ayuda de claude code
- Cree test_calculadora_cursos.py y calculadora_cursos.py con funciones sin implementar
- Implementar las 4 funciones en calculadora_cursos, con 155 tests en verde
- Experimente rompiendo el código de calculadora_cursos con 3 puntos para ver cuantos tests se caian y ver inconsistencias
- Realice la revisión con el subagente para ver que las implementaciones de calculadora cursos y los tests esten de acuerdo con el SPEC.md.
- Agregue tres reglas deny en .claude/settings.json.
- Decidi incorporar el caso del float y Fraction, con claude code encontramos el caso que se rompia y se incorporo como criterio de aceptacion y su test
- Explique en EXPLICACION.md cada linea de calculadora_cursos
- Evidencia del entregable: spec en calculadora-notas/SPEC.md, 97 tests en calculadora-notas/test_calculadora_cursos.py, explicación línea por línea en calculadora-notas/EXPLICACION.md y suite completa en 156 passed desde la raíz.

## Horas (tiempo transcurrido desde que abro el día hasta que lo cierro)

| Día | Cerrado el | Tiempo |
|-----|------------|--------|
| D22 |  8 dic     |  35h   | 
| D23 |  13 dic    |  4h    | 
| D24 |  14 dic    |  3h    | 
| D25 |  15 dic    |  15h   |
| D26 |  17 dic    |  4h    | 
| D27 |  18 dic    |  25h   | 
| D28 |  21 dic    |  1.5h  |

Días en cero: 9. Con aviso: 0.

## Qué funcionó

- Comprobe que decia Claude acerca de como funciobaba mi calculadora y cual era su proposito, la primera linea menciono que era saber la nota minima necesaria en el final para aprobar el curso. Mi prediccion fallo, Claude si señalo correctamente el proposito.

- Comprobe en la terminal que lo que menciono Claude que el promedio con float salia 20 era falso y lo corregi. 

- El rojo de la salida de pytests por NotImplementedError prueba que los tests llaman a la función, pero no que comparen bien. 

- Comparar como cambia el programa cambiando las condiciones en el or, como en la funcion promedio de calculadora_cursos, y cotejar que invirtiendo salia TypeError

- Usar Fraction en vez de promedio en nota_minima_examen_final, se usa porque promedio devuelve un float cortado, mientras que Fraction lo guarda en numerador/denominador. Antes de math.ceil eso importa, porque un decimal cortado hace que la nota suba un punto en algun caso.

- Type en lugar de isinstance, isinstance(True, int) da True, porque bool es un tipo de int, type(True) es bool y por eso type si rechaza True.

- Al romper el código interprete que los tests que usan una determinada funcion que es cambiada no significa que se vaya a caer, como fue en el caso del cambio de not isinstance en promedio el cual no toco el test de promedio ya que no involucraba al cambio hecho

## Qué falló o me costó

- Falle en las dos predicciones de romper el código, con la rotura 1 y la de Faction por float.

- En la prediccion con test_calculadora_cursos al incorporar el caso de exactitud dije que caerian 4 y solo cayo 1, los otros casos no tienen un resultado exacto que caiga justo en el borde de ceil, y por eso con float dan lo mismo.

## Pausa 

Miercoles 2 dic: Dia en 0 sin aviso, decidi tomar el dia para estudiar mi final pero no lo comunique

Jueves 3 dic: Descanso planificado previo dos finales

Viernes 4 dic: Dia en 0 sin aviso, acabe 2 examenes rendido y no comunique que no trabajaria el dia

Sabado 5 dic: Dia en 0 sin aviso, me tome el dia de descanso, sin avisar

Domingo 6 dic: D22 trabajado en dia de descanso, en la noche se movio el corte de 1:30 am a 2:30 am. 

Lunes 7 dic: plan era cerrar en la mañana y empece 11:36 pm

Martes 8 dic: Día en 0 sin aviso; a las 2:22 p. m. dije que confirmaría antes de las 9 y no lo hice.

Miércoles 9 y jueves 10 dic: Descanso planificado por el final de Sistemas Operativos.

Viernes 11 dic: Día en 0 sin aviso; me tomé el día después del examen.

Sábado 12 dic: Día en 0 sin aviso; evento de fin de finales y olvidé avisar.

Martes 15 dic: Cerré el D25; el D26 no se hizo por el gym y un compromiso.

Miércoles 16 dic: Día en 0 sin aviso; me tomé el día.

Viernes 18 dic: Cerré el D27; el D28 no se hizo y no se cumplió la fecha de cierre.

Sábado 19 dic: Día en 0 sin aviso; salí.

Domingo 20 dic: Día en 0 sin aviso; estuve ocupado.

## Siguiente paso

Semana 5: LangGraph I (grafos y estado). Empieza el martes 22 de diciembre, en un chat nuevo.

## Pendientes

- test_default sin assert -> cs50p/clase5/test_hello.py y cs50p/clase5/test/test_hello.py, línea 4 en ambos

- Permisos de cmputer use y los conectores para el día 26. (Resuelta: bloqueé computer use y los conectores en este repo con reglas deny, porque el proyecto no los necesita y no quiero que Claude tome capturas ni toque datos de M4G)

- Preguntas de los golden a mi papá: sin fecha. Queda abierto confirmar con él si son urgentes (Pulsar sale en enero).

- Cada requisito no tiene su test, se probo al romper el codigo quitando Fraction, la linea 58 no tiene test que la detecte, o agrego un caso donde float y Fraction den resultados distintos o lo sacamos, lo decidimos el dia 27. (Resuelta)

## Reflexión

La nueva semana con claude code integrado la senti mas productiva, ya que sentia que habian cosas manuales que se podian automatizar, como el llenado de la bitacora, a excepcion de ciertos puntos que eran personales, y en lo tecnico con la integracion de la nueva feature, lo senti bien, puesto que ya habia trabajado anteriormente con claude code, asi que no tuve problemas, mas alla de concer las reglas y permisos que claude tenia q seguir y desconocia, o la guia de buenas practicas que me sirvio a tener en cuenta. El ciclo de verificar las respuestas me sirvio bastante, como en el caso de "con float sale 20" que desmentimos o la linea de Fraction que nadie protegia aunque la revision decia que todo andaba bien, asegurarnos de revisar por nuestra cuenta, aumento la seguridad de nuestras implementaciones.

Sin embargo, en cuanto a acuerdos, en su mayoria no se cumplieron, mayormente por la semana de finales, la llegada de vacaciones y el cierto descanso que me tome sin un previo aviso hizo que se extendiera el plazo, los acuerdos para esta semana deben tener otro medio de verificacion, puesto que la estrategia de la semana 3 no llego a funcionar

## Acuerdos

- Comunicación: avisar antes de las 9 p. m. si no puedo cumplir el día y recuperarlo al día siguiente. Además, escribir un mensaje corto al empezar o avisar que no podré trabajar.
    - Avisar antes de las 9: no cumplido, los dias 2, 4, 5, 8, 11, 12, 16, 19 y 20 incumpli el acuerdo
    - Mensaje corto: parcial, en si, solo los dias que trabaje me reporte, pero lo de mensaje corto en los mismos dias del acuerdo de aviso antes de 9, no lo cumplo

- Constancia: mínimo 30 minutos diarios, incluso en finales, salvo los descansos planificados. No cumplido, los dias miercoles 2, viernes 4, sabado 5, martes 8 y viernes 11 que fue semana de finales me ausente, los demas dias sabado 12, miercoles 16, sabado 19 y domingo 20 tampoco se cumplieron.

- Descansos planificados: jueves 3, domingo 6, miércoles 9 y jueves 10. Cumplido, el domingo 6 trabaje incluso.

- Fecha límite: cerrar la semana 4 a más tardar el domingo 13. No cumplido. aplace hasta 3 veces los dias 13 dic, 17 dic y hoy que mencione que lo acabaria.


Modificado el 13 dic: cierre movido al miércoles 16 por los días en cero del 8, el 11 y el 12.

Modificado el 17 dic: cierre movido al viernes 18 por el día en cero del 16.

Fecha límite del viernes 18 no cumplida; la semana se cierra el lunes 21 por los días en cero del 19 y el 20.

### Nuevos acuerdos

- Comunicación: alarma diaria a las 8 p. m. en el celular. Si cuando suena no trabajé, mando una línea al chat ("hoy no trabajo" o "empiezo ahora"). Verificación: los mensajes con hora en el chat.

- Constancia: un día del plan por cada día que no sea descanso, empezando antes de las 8 pm para cerrarlo en la misma sentada. Verificación: la columna de horas no pasa de 5h.

- Descansos planificados: 23 y 25 de diciembre

- Fecha límite: miercoles 30 diciembre. No hay margen mas que los dias de descanso.