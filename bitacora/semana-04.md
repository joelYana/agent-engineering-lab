# Semana 4 (6 dic - )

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

## Horas (tiempo transcurrido desde que abro el día hasta que lo cierro)

| Día | Cerrado el | Tiempo |
|-----|------------|--------|
| D22 |  8 dic     |  35h   | 
| D23 |  13 dic    |  4h    | 
| D24 |  14 dic    |  3h    | 
| D25 |  15 dic    |  15h   |
| D26 |  17 dic    |  4h    | 
| D27 |  18 dic    |  25h   | 
| D28 |      |     |

Días en cero: 7. Con aviso: 0.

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

## Siguiente paso



## Pendientes

- test_default sin assert -> cs50p/clase5/test_hello.py y cs50p/clase5/test/test_hello.py, línea 4 en ambos

- Permisos de cmputer use y los conectores para el día 26. (Resuelta: bloqueé computer use y los conectores en este repo con reglas deny, porque el proyecto no los necesita y no quiero que Claude tome capturas ni toque datos de M4G)

- Preguntas de los golden a mi papá: hoy jueves 17, sin más cambios. Modificado el 18 dic: se pasa para el domingo 20.

- Cada requisito no tiene su test, se probo al romper el codigo quitando Fraction, la linea 58 no tiene test que la detecte, o agrego un caso donde float y Fraction den resultados distintos o lo sacamos, lo decidimos el dia 27. (Resuelta)

## Reflexión



## Acuerdos

Modificado el 13 dic: cierre movido al miércoles 16 por los días en cero del 8, el 11 y el 12.

Modificado el 17 dic: cierre movido al viernes 18 por el día en cero del 16.


### Nuevos acuerdos

