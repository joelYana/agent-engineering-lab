# Semana 3 (17 nov - 1 dic)

## Qué hice

- Llevé las clases 4 y 5 de librerías y unit tests
- Problem Set 4 con los 3 ejercicios de bitcoin, figlet y professor
- Problem Set 5 con los 3 ejercicios de bank, plates, twttr y tests
- Nuevos tests en base a comportamientos faltantes en calculadora sisop
- Tests actualizados, ahora son 59
- Reemplace el bucle de promedio por statistics.mean y actualice requirements.txt con los paquetes nuevos.

## Horas (tiempo transcurrido desde que abro el día hasta que lo cierro)

| Día | Cerrado el | Tiempo |
|-----|------------|--------|
| D15 |  18 nov    |  15h   | 
| D16 |  25 nov    |  116h  | 
| D17 |  30 nov    |  99h   | 
| D18 |  30 nov    |  3h    |
| D19 |  1 dic     |  7h    | 
| D20 |  1 dic     |  4h    | 
| D21 |  1 dic     |  6h    |

Días en cero: 6. Con aviso: 0.

## Qué funcionó

- Se comprobó en vez de suponer, con la función de promedio, pensaba que devolvía 0, pero al ejecutar lanzo ZeroDivisionError, ningun test me lo hubiera mostrado sin probarlo por mi cuenta

- En test_calculadora_sisop mi predicción era que lanzaría ValueError, y no lo hizo: int() ignora los espacios al inicio y al final, así que int(" 15 ") devuelve 15, es la segunda vez en la semana que una suposición sobre mi propio código resulta falsa

- Romper el código a propósito para probar si caen los tests y predecir antes de correrlos a ver si nuestra intuición es la correcta. Esto pasó en test_calculadora_sisop al quitar el redondeo de nota_min_final fallaron 3 tests y predije mal el caso 2 por el signo negativo.

- Guardar la clave de la api en la variable de entorno leída con os.getenv("COINCAP_API_KEY") en bitcoin.py,  y no en la repo porque es pública

- Separar la lógica del input para poder probarla, como el caso de valida_level y get_level o con value en bank.

## Qué falló o me costó

- No cumplí los plazos establecidos de cierre de semana del lunes 23, miercoles 25 y domingo 29, en la mayoría por temas de universidad, relajo o falta de motivación.

- Llegue hasta 6 días en 0, los cuales como acuerdo era que no podía registrarse días en 0 a menos que se avise, por los mismos motivos señalados anteriormente.

- Se repetía el patrón de prometer de terminar en madrugada pero casi nunca lo concretaba.

- Ejercicios pendientes para certificación: Deep Thought, File Extensions y Nutrition Facts; todo el Problem Set 3; los tres ejercicios del Problem Set 4 que no hice y Refueling del Problem Set 5.

- Se aplazó tambien la conversación de los golden con mi papá los días 19, 22, 26 y el 30 de noviembre.

- Tuve percances en la parte técnica, por ejemplo: la estructura de main en Little Professor, con el primer intento fuera del bucle y la bandera; la URL de Bitcoin, donde le pegaba sys.argv[1] a la clave; o moviendo carpetas sin commit previo, que me impidió usar restore.

## Pausa

Miércoles 18 nov: descanso planificado por el laboratorio de Sistemas Operativos del jueves 19, avisado el 17 nov.

Jueves 19 nov: día en cero sin aviso. Avisé a las 11:40 p. m. que lo haría de madrugada y no lo hice, por que le gano el cansancio del día de la universidad y por mi laboratorio.

Sabado 21 nov: día en cero sin aviso. No avise que tendria practicada de Gobierno y en la noche un compromiso

Domingo 22 nov: día en cero sin aviso. Fuera todo el día y al regresar a cada preparar mis exposiciones del lunes

Lunes 23 nov: día en cero sin aviso. Día repleto de exposiciones en la universidad

Miercoles 25 nov: descanso planificado por el laboratorio de Sistemas Operativos del jueves 26, avisado el 25 nov

Viernes 27 nov: día en cero sin aviso; era el día previo al laboratorio de Sistemas de Negocios del sábado

Sabado 28 nov: día en cero sin aviso. Dia para descansar que no avise 

## Siguiente paso

Empezar la semana 4 el día 2 de diciembre

## Pendientes

Hablar con mi papá a más tardar el lunes 30: cuándo empiezo con los casos golden, cuántas horas les dedico y validar los acuerdos. El jueves 19 y el domingo 22 no se pudo cumplir. El jueves 26 no se pudo porque mi papá se fue de viaje.

Hablé con mi papá el 1 de diciembre, sobre los casos golden, el flujo y que tan importante era para Pulsar y para mi tesis, aun no cerramos los siguientes pasos por lo que esta abierta otra reunion. Próxima acción: mandarle por escrito las tres preguntas el 12 de diciembre, después del último final.

## Reflexión

El tiempo de cierre con respecto a la semana 2 se mantuvo a pesar de comprometerme con bajarlo a lo normal de 1 semana, las causas las tengo identificadas y cada vez soy mas consciente del tiempo valioso de cada día avanzado para dar con mi objetivo, y ahora en vista a los examenes, se que el rango de días para cerrar sera parecido a estas dos semanas, sin embargo, son días pactados como descansos, lo cual es diferente, el compromiso sigue intacto y los avisos y la comunicación sera lo primordial para que esta semana con nuevos cambios sea exitosa. Como cambio principal, ya esta predicho: el mensaje diario al empezar, aunque sea solo para decir que avanzare tan solo 30 minutos.

## Acuerdos

Los de la semana 2:

- **Comunicación:** Avisar a Claude antes de las 9:00 p. m. si no puedo cumplir con el día por motivos universitarios u otros imprevistos, y recuperar el avance al día siguiente. No cumplido, en los días en 0 avise al día siguiente o en el peor de los casos días despues. Casos como los días 19, 21, 22, 23, 27 y 28

- **Constancia:** Mantener un mínimo de 30 minutos diarios de trabajo, incluso durante la semana de finales. No cumplido, huvieron días en 0 pero estos dos días que ya estoy en finales he terminado de cerrar la semana 3, igual no compensa.

- **Descansos planificados:** El día previo a cualquier evaluación (práctica, laboratorio o examen) será de descanso, sin obligación de cumplir el mínimo diario. Parcial, avise para los dos días de sisop pero para el caso de gobierno y sistemas del 21 y 27 no avisé.

- **Fecha límite:** Cerrar la semana 3 como máximo el lunes 23 de noviembre. No cumplido, se esta terminando el 1 de dic

Modificado el 21 nov: cierre movido al miércoles 25 por el día en cero del jueves 19 y el retraso del día 16. No cumplido, se esta terminando el 1 de dic

Modificado el 26 nov: cierre movido al domingo 29. D17 jueves, D18 viernes, D19 y D20 sábado, D21 domingo, por los días en 0 del 21 al 23. No cumplido, se esta terminando el 1 de dic

Modificado el 29 nov: cierre movido al martes 1 de dic. Hoy dia 17, lunes 18 y 19 con conversación de Golden, y martes el 20 y 21, por los días en 0 del 27 y 28. Cumplido.

### Nuevos acuerdos

- **Comunicación:** Avisar a Claude antes de las 9:00 p. m. si no puedo cumplir con el día por motivos universitarios u otros imprevistos, y recuperar el avance al día siguiente. Para mejorar, escribir un mensaje corto o por voz que apenas avanzare 30 minutos o avisar que no podré trabajar.

- **Constancia:** Mantener un mínimo de 30 minutos diarios de trabajo, incluso durante la semana de finales.

- **Descansos planificados:** Jueves 3, domingo 6, miercoles 9 y jueves 10, esos dos días seguidos porque son Sistemas Operativos, curso principal.

- **Fecha límite:** Cerrar la semana 4 el domingo 13 de dic como máximo

- Semana 4 con Claude Code empiezo mañana el día 2 de dic. 