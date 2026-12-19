# Imports
- linea #1: se importa la liberia math para usar ceil
- linea #2: se trae Fraction de la liberia fractions para aplicar Fraction en nota_minima_examen_final
- linea #4: se trae desde calculadora_sisop.py la funcion mensaje_resultado a ser usada en mensaje_curso

# Funcion promedio
- linea #7 y #14: recibe la lista notas, con elementos tipo int y devuelve el resultado de la suma de notas entre su longitud, como un float
- linea #8 y #9: si notas esta vacio, se lanza un ValueError con su mensaje
- linea #10: recorre en un for cada elemento de notas
- linea #12: se valida primero que nota no sea de tipo int o que no este entre 0 a 20. Se usa type porque isInstance a True le cuenta como int; ademas va primero, porque evita un TypeError con, por ejemplo. "15".
- linea #13: si se da la condicion, se lanza ValueError con su mensaje

# Funcion validar
- linea #17: recibe el diccionario curso y el diccionario notas y no devuelve nada
- linea #18 y #19: se verifica si curso y notas no son diccionarios, en caso fuera asi, se lanza un ValueError con su mensaje
- linea #20 y #21: se verifica que examen final no este contenido en curso, si no esta se lanza ValueError con su mensaje
- linea #22 y #23: se verifica que la longitud de curso sea menor a 2, si es asi, se lanza ValueError con su mensaje
- linea #24: en un for se recorre los pares nombre y peso en curso
- linea #25 y #26: se verifica que peso no sea de tipo int o que peso sea menor o igual a 0, si se da, se lanza ValueError con su mensaje. Se usa type porque isInstance a True le cuenta como int; ademas va primero, porque evita un TypeError con, por ejemplo. "2".

- linea #28 y #29: se verifica que notas no tenga las mismas llaves de curso, excepto 'examen_final', si se da, se lanza ValueError con su mensaje
- linea #30: se recorre los valores de notas
- linea #32: si nota es una lista, se envia a la funcion promedio, de lo contrario, convierte el valor en una lista y se envia. Validar llama a promedio ya que valida el rango, tipo y lista vacia.

# Funcion nota_minima_examen_final
- linea #35 y #43: se recibe los diccionarios de curso y notas
- linea #36: se llama a la funcion validar, para verificar que curso y notas cumplen con los requerimientos planteados
- linea #37: en una variable total_pesos, se le inicializa como la suma de los valores de curso
- linea #38: se pone en 0 la variable acumulado. se usa Fraction para entender que se trabajara con Fraction en adelante
- linea #39: se recorre los pares nombre y nota del diccionario notas
- linea #40: en valor, si nota es una lista, se asigna la fraccion de la suma de notas y la longitud de nota, si no, se le asigna nota. Se usa Fraction, por el caso en que usando Float da un resultado distinto y lleva a un resultado erroneo.
- linea #41: a acumulado se le agrega el producto entre valor y el valor asociado en noombre dentro de curso
- linea #43: retorna la operacion: Fraction de 21 y 2 que significa el 10.5 que es con lo que se aprueba, multiplicado con el total de pesos y se le resta lo acumulado, luego se le divide con el peso de examen final y finalmente se le aplica ceil que hace que se redondee para arriba.

# Funcion mensaje_curso
- linea #46 y #47: recibe los diccionarios curso y notas y devuelve el mensaje que la funcion mensaje resultado retorna, como un string