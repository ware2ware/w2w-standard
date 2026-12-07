# w2w: un estándar abierto para los mensajes de almacén

**[Read in English](README.md)**

w2w es un diccionario de datos abierto para los mensajes que se cruzan el propietario de la mercancía (el *depositante*) y su almacén o 3PL: órdenes, entradas, confirmaciones, fotos de stock, ajustes y maestros.

Cada campo tiene **un solo significado**, un tipo, un nivel y una unidad canónica, y su equivalencia en **ANSI X12**, **UN/EDIFACT–EANCOM** y **GS1 XML**. El objetivo es sencillo: cuando dos empresas conectan sus sistemas, que puedan ver, campo a campo, qué quiere decir cada una y en qué no coinciden.

- **17 mensajes** · **178 campos** en 16 grupos · **19 listas de códigos** · 16 trampas frecuentes
- Versión **0.1.0** (borrador) · Licencia **[CC BY 4.0](LICENSE)**
- Lo mantiene [ware2ware](https://ware2ware.app), una plataforma gratuita para conectar una empresa con su almacén

## Qué hay en este repositorio

| Ruta | Qué es |
|---|---|
| [`w2w-standard.json`](w2w-standard.json) | Todo el estándar en un fichero legible por máquinas (en castellano y en inglés) |
| [`schema/`](schema/w2w-standard.schema.json) | El JSON Schema de ese fichero |
| [`docs/es/mensajes.md`](docs/es/mensajes.md) | Los 17 mensajes, quién los envía y sus equivalencias en X12, EDIFACT, GS1, TRADACOMS, Odette y VDA |
| [`docs/es/campos.md`](docs/es/campos.md) | Los 178 campos con su definición y sus equivalencias |
| [`docs/es/listas-de-codigos.md`](docs/es/listas-de-codigos.md) | Listas de códigos (estado del stock, motivos de ajuste, estado de la línea…) con sus códigos X12 y EDIFACT |
| [`docs/es/trampas.md`](docs/es/trampas.md) | Errores frecuentes al mapear mensajes de almacén |
| [`examples/`](examples/) | Ficheros X12 y EDIFACT inventados y lo mismo en w2w |

## Principios

1. **Un campo, un significado.** No hay «fecha» ni «cantidad» genéricas: hay fecha de caducidad, cantidad recibida y aceptada, número de orden del depositante.
2. **El significado lo dan el evento y los roles, no la sintaxis.** El mismo DESADV puede ser una confirmación de salida o un aviso de entrada, según quién lo envíe a quién.
3. **Valor canónico con unidad explícita.** kg, m, m³, °C, segundos, ISO 8601, y se conserva el valor original.
4. **Toda cantidad lleva su unidad** (UN/ECE Rec 20).
5. **Todo código lleva su esquema.** GTIN, GLN, código del depositante, del almacén, del comprador…
6. **Niveles separados.** Mensaje → documento → interlocutores → transporte → unidad logística → línea → detalle de lote.
7. **Fechas con zona horaria.**
8. **Uno a muchos y muchos a uno, explícitos.**
9. **Crecer sin romper.** Los campos solo se añaden; lo desconocido viaja como extensión `x_<emisor>_<nombre>`.

El texto completo está en [`w2w-standard.json`](w2w-standard.json) (`principles`).

## Ejemplos

Todos los datos de [`examples/`](examples/) son **inventados**. Los GLN y GTIN usan el prefijo de empresa de ejemplo de GS1, 0614141. Los ficheros `.edi` se pueden abrir en el [visor EDI gratuito de ware2ware](https://ware2ware.app/visor-edi/), que comprueba sobres, totales de control y dígitos de control y explica cada segmento.

## Estado y versiones

w2w 0.1.0 es un **borrador**. Sigue el versionado semántico: los campos se añaden, nunca se redefinen. Las propuestas, correcciones y equivalencias nuevas son bienvenidas como [issues](https://github.com/ware2ware/w2w-standard/issues) o en contact@ware2ware.app.

## Licencia y aviso

El estándar w2w se publica con la licencia [Creative Commons Reconocimiento 4.0 Internacional](LICENSE). Se puede usar, adaptar y redistribuir, también con fines comerciales, citando la fuente, por ejemplo: *«Basado en el estándar w2w de ware2ware (CC BY 4.0)»*.

Se ofrece **tal cual**, sin garantías de ningún tipo. Las equivalencias con otras normas son una interpretación orientativa: compruébalas con las especificaciones oficiales y con lo que de verdad envían tus socios antes de usarlas en producción.

ANSI X12 es una norma del Accredited Standards Committee X12; UN/EDIFACT, de la CEPE-ONU; EANCOM, GS1 XML, GTIN, GLN y SSCC, de GS1; TRADACOMS, Odette y VDA, de sus respectivos titulares. Este repositorio solo cita identificadores de segmentos y elementos y no reproduce esas especificaciones.
