# ¿Cuántas dimensiones hacen falta para alargar los ciclos?

El problema [#609 de Erdős](https://erdosproblemaday.com/problem/609) propone colorear las conexiones de una red completa. Con $k$ colores y $2^k+1$ puntos siempre aparece un ciclo de longitud impar de un solo color. La incógnita es hasta qué longitud hay que buscar para tener esa garantía.

Para estudiar la pregunta se construyen ejemplos en los que todos esos ciclos son largos. Una técnica usa cajas de muchas dimensiones. Cada paso sustituye una dimensión por varias. Si consigue que la más pequeña crezca mucho sin añadir demasiadas dimensiones, el método gana eficacia.

## Qué demostramos

Si queremos que en un paso **todas** las nuevas medidas crezcan al menos un porcentaje fijo, la cantidad de dimensiones que hay que usar crece, como mínimo, en proporción a la raíz cúbica de la medida de partida. La constante depende del porcentaje elegido. Hasta ahora se conocía una exigencia de crecimiento logarítmico para este caso general.

También hemos acotado qué ocurre al repetir miles de pasos. Una gama mucho más amplia de construcciones conserva el mismo término principal en el logaritmo del número de dimensiones que el método clásico de Zhu. Aún hay espacio para ahorrar dimensiones y quedan fuera de la prueba las construcciones que no siguen esas reglas.

## La idea

Durante la prueba seguimos puntos de la caja y anotamos cuánto se acerca cada coordenada al extremo que le corresponde. Si ninguna se descontrola, avanzamos. Si alguna obliga a pagar un coste extra, podemos elegir un punto que deja al menos una coordenada importante muy lejos de su extremo. Esa coordenada necesitará tiempo para volver a ser decisiva. Contar esos intervalos de recuperación permite limitar el coste total.

Conseguimos además una relación útil entre dos cuestiones. Si falla una selección de cortes, el propio fallo construye una de las cajas que se querían estudiar. Así reutilizamos una cota anterior sobre esas cajas.

## Qué queda pendiente

El #609 sigue abierto. La prueba limita un método de construcción y deja margen para otros. Tampoco resuelve si la ganancia con un número fijo de dimensiones puede acotarse por una constante en todos los casos. Las [comprobaciones pequeñas](LOCAL.md) miden un paso concreto y son independientes de la prueba general.

[Artículo completo](expansions.pdf) · [Fuentes y resultados anteriores](02-background.md) · [Cuaderno de investigación](RESEARCH.md)
