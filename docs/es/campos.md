# Campos

_Generado a partir de `w2w-standard.json`. No se edita a mano._ [Volver al LEEME](../../LEEME.md)

## Mensaje y sobre

### `msg_id` · Identificador del mensaje

Número de control técnico que identifica el intercambio, el grupo o el mensaje; sirve para acuses y para detectar duplicados.

Tipo: `identifier` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA13 (intercambio), GS06 (grupo), ST02 (transacción); SE-02, GE-02 e IEA-02 lo repiten al cerrar | `ISA:13`, `GS:6`, `ST:2`, `SE:2`, `GE:2`, `IEA:2` |
| EDIFACT / EANCOM | UNB 0020 (intercambio), UNH 0062 (mensaje); UNT y UNZ lo repiten al cerrar | `UNB:5.1`, `UNH:1.1`, `UNT:2.1`, `UNZ:2.1` |
| GS1 XML | SBDH DocumentIdentification/InstanceIdentifier |  |

> No es el número del documento de negocio (eso es doc_number).

### `msg_type` · Tipo de mensaje w2w

Qué mensaje del estándar w2w es (orden de salida, confirmación de entrada…), decidido por el evento y los roles.

Tipo: `code` · Nivel: `message` · Lista de códigos: [`w2w_message`](listas-de-codigos.md#w2w-message)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ST01 (+ GS01: OW=940, SW=945, AR=943, RE=944, AW=947, IB=846) | `ST:1` |
| EDIFACT / EANCOM | UNH S009 0065 (tipo) y BGM 1001 (nombre del documento) — el rol lo dan los NAD | `UNH:2.1`, `BGM:1.1` |
| GS1 XML | SBDH DocumentIdentification/Type |  |

> Un mismo tipo EDIFACT (DESADV, RECADV) puede ser dos mensajes w2w distintos según quién lo envíe.

### `msg_created_at` · Fecha y hora del intercambio

Momento en que se generó el sobre o fichero. No es la fecha del documento de negocio.

Tipo: `datetime` · Nivel: `message` · Unidad canónica: ISO 8601

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA09+ISA10; GS04+GS05 | `ISA:9`, `ISA:10`, `GS:4`, `GS:5` |
| EDIFACT / EANCOM | UNB S004 (0017 fecha, 0019 hora) | `UNB:4.1`, `UNB:4.2` |
| GS1 XML | SBDH CreationDateAndTime |  |

> Error frecuente: tomar UNB:4.1 como fecha del documento; es la fecha del intercambio.

### `msg_sender_id` · Emisor técnico

Identificador del buzón o sistema que envía (no necesariamente la empresa del documento).

Tipo: `identifier` · Nivel: `message` · Lista de códigos: [`w2w_id_scheme`](listas-de-codigos.md#w2w-id-scheme)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA06 (calificador ISA05); GS02 | `ISA:6`, `GS:2` |
| EDIFACT / EANCOM | UNB S002 0004 (calificador 0007) | `UNB:2.1` |
| GS1 XML | SBDH Sender/Identifier (GLN) |  |

### `msg_receiver_id` · Receptor técnico

Identificador del buzón o sistema que recibe.

Tipo: `identifier` · Nivel: `message` · Lista de códigos: [`w2w_id_scheme`](listas-de-codigos.md#w2w-id-scheme)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA08 (calificador ISA07); GS03 | `ISA:8`, `GS:3` |
| EDIFACT / EANCOM | UNB S003 0010 (calificador 0007) | `UNB:3.1` |
| GS1 XML | SBDH Receiver/Identifier (GLN) |  |

### `msg_test_indicator` · Indicador de prueba

Verdadero si el mensaje es de prueba y no debe afectar al stock ni a pedidos reales.

Tipo: `boolean` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA15 (T prueba / P producción) | `ISA:15` |
| EDIFACT / EANCOM | UNB 0035 (1 = prueba) | `UNB:11.1` |
| GS1 XML | — |  |

### `msg_syntax_version` · Versión de la sintaxis de origen

Norma y versión del mensaje de origen (p. ej. X12 004010, EDIFACT D96A EAN008).

Tipo: `text` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA12; GS08 | `ISA:12`, `GS:8` |
| EDIFACT / EANCOM | UNH S009 0052/0054/0051/0057 | `UNH:2.2`, `UNH:2.3`, `UNH:2.5` |
| GS1 XML | SBDH TypeVersion |  |

### `msg_ack_requested` · Acuse solicitado

El emisor pide acuse técnico.

Tipo: `boolean` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | ISA14 | `ISA:14` |
| EDIFACT / EANCOM | UNB 0031 | `UNB:9.1` |
| GS1 XML | — |  |

## Documento

### `doc_number` · Número del documento

Identificador que el emisor da a este documento de negocio (esta orden, este aviso, esta confirmación, este informe).

Tipo: `identifier` · Nivel: `document`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 940 W05-02; 943 W06-04 (el identificador del envío hace de número del aviso); 944 W17-03; 945 sin número propio (W06-04 es el envío); 947 W15-02 (almacén) o W15-03 (depositante); 846 BIA03 | `W15:2`, `BIA:3` |
| EDIFACT / EANCOM | BGM C106 1004 | `BGM:2.1` |
| GS1 XML | …Identification/entityIdentification del mensaje |  |

> En la orden de salida coincide con ref_order_depositor: son dos campos porque significan cosas distintas en los mensajes de respuesta.

### `doc_issued_at` · Fecha de emisión del documento

Fecha y hora en que el emisor creó el documento de negocio.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 BIA04+BIA05; en 940/945/943/944 no hay campo propio (GS04/GS05 como sustituto) |  |
| EDIFACT / EANCOM | DTM+137 | `DTM+137:1.2` |
| GS1 XML | creationDateTime |  |

> X12 W06-03 no es la fecha del documento: es la fecha real de salida.

### `doc_purpose` · Propósito del documento

Si el documento es original, sustituye, modifica, anula o confirma otro.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_doc_purpose`](listas-de-codigos.md#w2w-doc-purpose)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 940 W05-01 (473); 947 W15-04 y 846 BIA01 (353) | `W05:1`, `W15:4`, `BIA:1` |
| EDIFACT / EANCOM | BGM 1225 | `BGM:3.1` |
| GS1 XML | documentStatusCode + documentActionCode (ADD, CHANGE_BY_REFRESH, DELETE) |  |

> Error frecuente: leer W05-01 como «estado del pedido»; es el propósito (original, cambio, anulación).

### `doc_reporting_scope` · Alcance de la confirmación

Si la confirmación detalla todo, solo excepciones o declara que no hay excepciones.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_reporting_scope`](listas-de-codigos.md#w2w-reporting-scope)

Mensajes: Confirmación de salida, Confirmación de entrada, Aviso de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W06-01, W17-01 (514: F, X, N) | `W06:1`, `W17:1` |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> El elemento 514 de X12 mezcla alcance y tipo de transacción (C devolución, P producción…): se reparte entre este campo e inbound_type.

### `doc_currency` · Moneda

Moneda de los importes del documento.

Tipo: `code` · Nivel: `document` · Unidad canónica: ISO 4217

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | CUR02 (846) | `CUR:2` |
| EDIFACT / EANCOM | CUX C504 6345 | `CUX:1.2` |
| GS1 XML | currencyCode |  |

### `doc_note_general` · Observaciones generales

Texto libre sin destinatario concreto.

Tipo: `text` · Nivel: `document`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | NTE (NTE01 GEN) | `NTE:2` |
| EDIFACT / EANCOM | FTX+AAI | `FTX+AAI:4.1` |
| GS1 XML | note |  |

> Texto libre: w2w lo transporta pero no lo interpreta para operar.

### `doc_note_delivery` · Instrucciones de entrega

Indicaciones para el transportista o el destinatario (cita previa, muelle, llamar antes…).

Tipo: `text` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | NTE con NTE01 = DEL (según acuerdo) |  |
| EDIFACT / EANCOM | FTX+DEL | `FTX+DEL:4.1` |
| GS1 XML | deliveryInstructions |  |

### `doc_note_warehouse` · Instrucciones para el almacén

Indicaciones de preparación, etiquetado o embalaje para el almacén.

Tipo: `text` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | NTE con NTE01 = WHI (según acuerdo) |  |
| EDIFACT / EANCOM | FTX con calificador acordado |  |
| GS1 XML | handlingInstructions |  |

### `inbound_type` · Tipo de entrada

Origen de la entrada: compra a proveedor, traslado entre almacenes, devolución de cliente, producción u otro.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_inbound_type`](listas-de-codigos.md#w2w-inbound-type)

Mensajes: Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W17-01 / W06-01 (514: C devolución, P producción, B traspaso contable) |  |
| EDIFACT / EANCOM | BGM 1001 + acuerdo |  |
| GS1 XML | inboundType (acordado) |  |

### `order_type` · Tipo de orden de salida

Naturaleza de la salida: venta, traslado, devolución a proveedor, muestra, destrucción, reposición, cross-docking.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_order_type`](listas-de-codigos.md#w2w-order-type)

Mensajes: Orden de salida, Modificación o cancelación de orden

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W05-06 (640) / W05-08 (92), según acuerdo | `W05:6`, `W05:8` |
| EDIFACT / EANCOM | BGM 1001 + acuerdo |  |
| GS1 XML | despatchTypeCode (p. ej. WAREHOUSE_SHIPMENT) |  |

### `order_priority` · Prioridad

Urgencia de la orden (normal, urgente).

Tipo: `code` · Nivel: `document`

Mensajes: Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (W6 manipulación especial o acuerdo) |  |
| EDIFACT / EANCOM | — (FTX/HAN o acuerdo) |  |
| GS1 XML | — |  |

## Referencias

### `ref_order_depositor` · Número de orden del depositante

Número con el que el depositante (el cliente del almacén) identifica la orden de entrada o salida.

Tipo: `identifier` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 940 W05-02; 945 W06-02; 943 W06-02; 944 W17-04 | `W05:2`, `W06:2`, `W17:4` |
| EDIFACT / EANCOM | INSDES: BGM 1004; en DESADV/RECADV/OSTRPT: RFF+CU (o RFF+VN si el depositante es el vendedor; RFF+ON por acuerdo) | `BGM:2.1`, `RFF+CU:1.2`, `RFF+VN:1.2` |
| GS1 XML | …InstructionIdentification |  |

> Es la clave para emparejar orden y confirmación.

### `ref_order_warehouse` · Número de orden del almacén

Número que el almacén asigna a la orden o expedición en su SGA.

Tipo: `identifier` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 945 W06-05 (Agent Shipment ID) | `W06:5` |
| EDIFACT / EANCOM | RFF con calificador acordado |  |
| GS1 XML | — |  |

### `ref_po_buyer` · Pedido de compra del comprador

Número de pedido de compra del cliente final del depositante (su PO).

Tipo: `identifier` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 940 W05-03; 945 W06-06; N9*PO | `W05:3`, `W06:6`, `N9*PO:2`, `REF*PO:2` |
| EDIFACT / EANCOM | RFF+ON | `RFF+ON:1.2` |
| GS1 XML | purchaseOrder |  |

### `ref_customer_reference` · Referencia del destinatario

Referencia adicional del destinatario que no es su pedido de compra.

Tipo: `identifier` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*CR | `N9*CR:2` |
| EDIFACT / EANCOM | RFF+CR | `RFF+CR:1.2` |
| GS1 XML | — |  |

### `ref_despatch_advice` · Número de aviso de expedición

Número del aviso de expedición (ASN/DESADV) al que se refiere el documento.

Tipo: `identifier` · Nivel: `document`

Mensajes: Aviso de entrada, Confirmación de entrada, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 856 BSN02 (en 943/944 usar ref_shipment_id) |  |
| EDIFACT / EANCOM | RFF+AAK | `RFF+AAK:1.2` |
| GS1 XML | despatchAdvice |  |

> En el propio DESADV, su número es doc_number; este campo es la referencia desde otro documento.

### `ref_delivery_note` · Número de albarán

Número del albarán que acompaña la mercancía.

Tipo: `identifier` · Nivel: `document`

Mensajes: Aviso de entrada, Confirmación de entrada, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9 con calificador acordado |  |
| EDIFACT / EANCOM | RFF+DQ | `RFF+DQ:1.2` |
| GS1 XML | — |  |

### `ref_receipt_warehouse` · Número de recepción del almacén

Número con el que el almacén registra la entrada.

Tipo: `identifier` · Nivel: `document`

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 944 W17-03 | `W17:3` |
| EDIFACT / EANCOM | RECADV BGM 1004; RFF+ALO o RFF+WR cuando se referencia | `RFF+ALO:1.2`, `RFF+WR:1.2` |
| GS1 XML | warehousingInboundNotificationIdentification |  |

### `ref_shipment_id` · Identificador del envío

Identificador único del envío de origen a destino (no cambia por el camino).

Tipo: `identifier` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 943/945 W06-04; 944 W17-05; 856 BSN02 | `W06:4`, `W17:5`, `BSN:2` |
| EDIFACT / EANCOM | RFF+SRN | `RFF+SRN:1.2` |
| GS1 XML | GSIN (GS1 AI 402) |  |

### `ref_load_id` · Carga / viaje / ruta

Identificador de la carga o ruta que agrupa varias órdenes.

Tipo: `identifier` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W05-05 / W06-07 (número maestro de enlace) si se usa para agrupar; si no, N9 acordado | `W05:5`, `W06:7` |
| EDIFACT / EANCOM | RFF+LO (n.º de planificación de carga) | `RFF+LO:1.2` |
| GS1 XML | — |  |

### `ref_bill_of_lading` · Carta de porte / CMR

Número del documento de transporte.

Tipo: `identifier` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*BM | `N9*BM:2`, `REF*BM:2` |
| EDIFACT / EANCOM | RFF+BM; RFF+CMR (carta de porte por carretera) | `RFF+BM:1.2`, `RFF+CMR:1.2` |
| GS1 XML | — |  |

### `ref_carrier_tracking` · Número de seguimiento del transportista

Número con el que el transportista identifica el envío o cada bulto.

Tipo: `identifier` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*CN; MAN*CP (por bulto) | `N9*CN:2`, `MAN*CP:2` |
| EDIFACT / EANCOM | RFF+CN | `RFF+CN:1.2` |
| GS1 XML | — |  |

### `ref_previous_message` · Mensaje anterior

Referencia al mensaje que este corrige, sustituye, anula o acusa.

Tipo: `identifier` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Acuse técnico

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9 acordado; 997 AK1/AK2 | `AK2:2` |
| EDIFACT / EANCOM | RFF+ACW; CONTRL UCI | `RFF+ACW:1.2` |
| GS1 XML | — |  |

## Interlocutores

### `party_role` · Rol del interlocutor

Papel de la empresa o lugar en la operación (depositante, almacén, destino, transportista…).

Tipo: `code` · Nivel: `party` · Lista de códigos: [`w2w_party_role`](listas-de-codigos.md#w2w-party-role)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N1-01 (98) | `N1*DE:1`, `N1*WH:1`, `N1*SF:1`, `N1*ST:1`, `N1*CN:1`, `N1*BY:1`, `N1*VN:1`, `N1*SU:1`, `N1*MF:1`, `N1*CA:1`, `N1*BT:1` |
| EDIFACT / EANCOM | NAD 3035 | `NAD+DE:1.1`, `NAD+GO:1.1`, `NAD+WH:1.1`, `NAD+SF:1.1`, `NAD+CZ:1.1`, `NAD+ST:1.1`, `NAD+DP:1.1`, `NAD+CN:1.1`, `NAD+UC:1.1`, `NAD+BY:1.1`, `NAD+SU:1.1`, `NAD+MF:1.1`, `NAD+CA:1.1` |
| GS1 XML | Nombre de la clase (inventoryOwner, shipTo…) |  |

> En 3PL muchos EDIFACT usan NAD+BY para el depositante: choca con BY = comprador de la mercancía. Lo resuelve el contrato.

### `party_id` · Código del interlocutor

Código que identifica al interlocutor en ese rol; siempre con su esquema.

Tipo: `identifier` · Nivel: `party` · Lista de códigos: [`w2w_id_scheme`](listas-de-codigos.md#w2w-id-scheme)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N1-04 (calificador N1-03); W27-02 / W66-10 (SCAC del transportista); LOC+7 (lugar de entrega) | `N1*DE:4`, `N1*SF:4`, `N1*ST:4`, `N1*CN:4`, `N1*BY:4`, `N1*VN:4`, `N1*SU:4`, `N1*MF:4`, `N1*CA:4`, `N1*BT:4`, `W27:2`, `W66:10` |
| EDIFACT / EANCOM | NAD C082 3039 (agencia 3055); TDT C040 (transportista); LOC+7 | `NAD+DE:2.1`, `NAD+GO:2.1`, `NAD+WH:2.1`, `NAD+SF:2.1`, `NAD+CZ:2.1`, `NAD+ST:2.1`, `NAD+DP:2.1`, `NAD+CN:2.1`, `NAD+UC:2.1`, `NAD+BY:2.1`, `NAD+SU:2.1`, `NAD+MF:2.1`, `NAD+CA:2.1`, `TDT+20:5.1`, `LOC+7:2.1` |
| GS1 XML | gln / additionalPartyIdentification |  |

### `party_id_scheme` · Esquema del código del interlocutor

Quién asignó el código: GLN, DUNS, código del depositante, del almacén, del comprador…

Tipo: `code` · Nivel: `party` · Lista de códigos: [`w2w_id_scheme`](listas-de-codigos.md#w2w-id-scheme)

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N1-03 (66) | `N1*DE:3`, `N1*WH:3`, `N1*SF:3`, `N1*ST:3`, `N1*CN:3`, `N1*BY:3`, `N1*VN:3`, `N1*SU:3`, `N1*MF:3`, `N1*CA:3`, `N1*BT:3` |
| EDIFACT / EANCOM | NAD C082 3055 | `NAD+DE:2.3`, `NAD+GO:2.3`, `NAD+WH:2.3`, `NAD+SF:2.3`, `NAD+CZ:2.3`, `NAD+ST:2.3`, `NAD+DP:2.3`, `NAD+CN:2.3`, `NAD+UC:2.3`, `NAD+BY:2.3`, `NAD+SU:2.3`, `NAD+MF:2.3`, `NAD+CA:2.3` |
| GS1 XML | additionalPartyIdentificationTypeCode |  |

### `party_name` · Nombre del interlocutor

Razón social o nombre del punto.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N1-02 (+ N2) | `N1*DE:2`, `N1*WH:2`, `N1*SF:2`, `N1*ST:2`, `N1*CN:2`, `N1*BY:2`, `N1*VN:2`, `N1*SU:2`, `N1*MF:2`, `N1*CA:2`, `N1*BT:2`, `N2:1` |
| EDIFACT / EANCOM | NAD C080 3036 | `NAD+DE:4.1`, `NAD+GO:4.1`, `NAD+WH:4.1`, `NAD+SF:4.1`, `NAD+CZ:4.1`, `NAD+ST:4.1`, `NAD+DP:4.1`, `NAD+CN:4.1`, `NAD+UC:4.1`, `NAD+BY:4.1`, `NAD+SU:4.1`, `NAD+MF:4.1`, `NAD+CA:4.1` |
| GS1 XML | organisationName |  |

### `party_street` · Dirección (calle y número)

Calle, número y resto de la dirección.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N3-01, N3-02 | `N3:1`, `N3:2` |
| EDIFACT / EANCOM | NAD C059 3042 | `NAD+DE:5.1`, `NAD+GO:5.1`, `NAD+WH:5.1`, `NAD+SF:5.1`, `NAD+CZ:5.1`, `NAD+ST:5.1`, `NAD+DP:5.1`, `NAD+CN:5.1`, `NAD+UC:5.1`, `NAD+BY:5.1`, `NAD+SU:5.1`, `NAD+MF:5.1`, `NAD+CA:5.1` |
| GS1 XML | address/streetAddressOne |  |

### `party_city` · Población

Municipio.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N4-01 | `N4:1` |
| EDIFACT / EANCOM | NAD 3164 | `NAD+DE:6.1`, `NAD+GO:6.1`, `NAD+WH:6.1`, `NAD+SF:6.1`, `NAD+CZ:6.1`, `NAD+ST:6.1`, `NAD+DP:6.1`, `NAD+CN:6.1`, `NAD+UC:6.1`, `NAD+BY:6.1`, `NAD+SU:6.1`, `NAD+MF:6.1`, `NAD+CA:6.1` |
| GS1 XML | address/city |  |

### `party_region` · Provincia / región

Provincia o región; código ISO 3166-2 si se conoce.

Tipo: `text` · Nivel: `party` · Unidad canónica: ISO 3166-2

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N4-02 | `N4:2` |
| EDIFACT / EANCOM | NAD C819 3229 | `NAD+DE:7.1`, `NAD+GO:7.1`, `NAD+WH:7.1`, `NAD+SF:7.1`, `NAD+CZ:7.1`, `NAD+ST:7.1`, `NAD+DP:7.1`, `NAD+CN:7.1`, `NAD+UC:7.1`, `NAD+BY:7.1`, `NAD+SU:7.1`, `NAD+MF:7.1`, `NAD+CA:7.1` |
| GS1 XML | address/state |  |

### `party_postal_code` · Código postal

Código postal.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N4-03 | `N4:3` |
| EDIFACT / EANCOM | NAD 3251 | `NAD+DE:8.1`, `NAD+GO:8.1`, `NAD+WH:8.1`, `NAD+SF:8.1`, `NAD+CZ:8.1`, `NAD+ST:8.1`, `NAD+DP:8.1`, `NAD+CN:8.1`, `NAD+UC:8.1`, `NAD+BY:8.1`, `NAD+SU:8.1`, `NAD+MF:8.1`, `NAD+CA:8.1` |
| GS1 XML | address/postalCode |  |

### `party_country` · País

País en ISO 3166-1 alfa-2.

Tipo: `code` · Nivel: `party` · Unidad canónica: ISO 3166-1 alfa-2

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N4-04 | `N4:4` |
| EDIFACT / EANCOM | NAD 3207 | `NAD+DE:9.1`, `NAD+GO:9.1`, `NAD+WH:9.1`, `NAD+SF:9.1`, `NAD+CZ:9.1`, `NAD+ST:9.1`, `NAD+DP:9.1`, `NAD+CN:9.1`, `NAD+UC:9.1`, `NAD+BY:9.1`, `NAD+SU:9.1`, `NAD+MF:9.1`, `NAD+CA:9.1` |
| GS1 XML | address/countryCode |  |

### `party_tax_id` · NIF / CIF / VAT

Identificador fiscal del interlocutor.

Tipo: `identifier` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9/REF con calificador acordado |  |
| EDIFACT / EANCOM | RFF+VA dentro del grupo NAD | `RFF+VA:1.2` |
| GS1 XML | dutyFeeTaxRegistration |  |

### `party_contact_name` · Persona de contacto

Nombre de la persona de contacto.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | PER-02; G61-02 | `PER*{any}:2`, `G61:2` |
| EDIFACT / EANCOM | CTA C056 3412 | `CTA+{any}:2.2` |
| GS1 XML | contact/personName |  |

### `party_phone` · Teléfono

Teléfono de contacto (formato E.164 cuando se pueda).

Tipo: `text` · Nivel: `party` · Unidad canónica: E.164

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | PER-03 = TE + PER-04 | `PER*{any}:4` |
| EDIFACT / EANCOM | COM 3148 con 3155 = TE | `COM:1.1` |
| GS1 XML | communicationChannel (TELEPHONE) |  |

### `party_email` · Correo electrónico

Correo de contacto.

Tipo: `text` · Nivel: `party`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | PER con calificador EM |  |
| EDIFACT / EANCOM | COM 3148 con 3155 = EM |  |
| GS1 XML | communicationChannel (EMAIL) |  |

### `party_receiving_hours` · Horario de recepción

Franjas en que el punto acepta entregas o recogidas.

Tipo: `text` · Nivel: `party` · Unidad canónica: días + franjas hh:mm

Mensajes: Maestro de clientes (destinos), Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (NTE o maestro) |  |
| EDIFACT / EANCOM | — (FTX o maestro) |  |
| GS1 XML | — |  |

> Sin campo estándar en X12 ni EDIFACT; en España es habitual en el maestro de destinos.

## Fechas y plazos

### `date_order` · Fecha del pedido del comprador

Fecha en que el comprador hizo su pedido.

Tipo: `date` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*04 | `G62*04:2` |
| EDIFACT / EANCOM | DTM+4 | `DTM+4:1.2` |
| GS1 XML | — |  |

### `date_ship_requested` · Salida solicitada

Fecha (y hora) en que se pide que la mercancía salga del almacén o sea recogida.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*10 (fecha en G62-02, hora en G62-04) | `G62*10:2`, `G62*10:4` |
| EDIFACT / EANCOM | DTM+10; DTM+200 (recogida) | `DTM+10:1.2`, `DTM+200:1.2` |
| GS1 XML | plannedDespatch |  |

> Es lo pedido, no lo real (date_despatch_actual).

### `date_ship_not_before` · No salir antes de

Primera fecha admisible de salida.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*37 | `G62*37:2` |
| EDIFACT / EANCOM | DTM+81 | `DTM+81:1.2` |
| GS1 XML | — |  |

### `date_ship_not_after` · No salir después de

Última fecha admisible de salida.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*38 | `G62*38:2` |
| EDIFACT / EANCOM | DTM+84 | `DTM+84:1.2` |
| GS1 XML | — |  |

### `date_delivery_requested` · Entrega solicitada

Fecha (y hora) en que el destinatario quiere recibir.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*02; G62*68 | `G62*02:2`, `G62*68:2` |
| EDIFACT / EANCOM | DTM+2 | `DTM+2:1.2` |
| GS1 XML | requestedDeliveryDateTime |  |

### `date_delivery_earliest` · Entregar no antes de

Inicio de la ventana de entrega.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*53 | `G62*53:2` |
| EDIFACT / EANCOM | DTM+64 | `DTM+64:1.2` |
| GS1 XML | — |  |

### `date_delivery_latest` · Entregar no después de

Fin de la ventana de entrega.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*54 | `G62*54:2` |
| EDIFACT / EANCOM | DTM+63 | `DTM+63:1.2` |
| GS1 XML | — |  |

### `date_cancel_after` · Anular si no sale antes de

Si no se ha expedido en esta fecha, la orden se anula.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*01 | `G62*01:2` |
| EDIFACT / EANCOM | DTM+153 | `DTM+153:1.2` |
| GS1 XML | — |  |

### `date_delivery_scheduled` · Cita de entrega

Fecha y hora de entrega acordada (cita).

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*78; G62*70 | `G62*78:2`, `G62*70:2` |
| EDIFACT / EANCOM | DTM+76; DTM+232 (llegada programada) | `DTM+76:1.2`, `DTM+232:1.2` |
| GS1 XML | — |  |

### `date_despatch_actual` · Salida real

Fecha y hora en que la mercancía salió realmente del almacén.

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Confirmación de salida, Aviso de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 945 W06-03 (fecha); G62*11; DTM*011 | `W06:3`, `G62*11:2`, `G62*11:4`, `DTM*011:2` |
| EDIFACT / EANCOM | DTM+11 | `DTM+11:1.2` |
| GS1 XML | actualDespatchDateTime |  |

> Error frecuente: tomar W06-03 como fecha del documento; es la fecha real de salida.

### `date_loading_completed` · Fin de carga

Momento en que terminó la carga del vehículo.

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*CL | `G62*CL:2` |
| EDIFACT / EANCOM | DTM+404 (carga real) | `DTM+404:1.2` |
| GS1 XML | — |  |

### `date_delivery_estimated` · Llegada prevista (ETA)

Fecha y hora previstas de llegada al destino según quien envía.

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Aviso de entrada, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*17; DTM*017 | `G62*17:2`, `DTM*017:2` |
| EDIFACT / EANCOM | DTM+17 (entrega estimada); DTM+132 (llegada estimada) | `DTM+17:1.2`, `DTM+132:1.2` |
| GS1 XML | estimatedDelivery |  |

### `date_arrival_actual` · Llegada real del vehículo

Momento en que el camión llegó al almacén o al destino (antes de descargar).

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (W08 / G62 acordado) |  |
| EDIFACT / EANCOM | DTM+178 | `DTM+178:1.2` |
| GS1 XML | — |  |

### `date_unloading_completed` · Fin de descarga

Momento en que terminó la descarga.

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*19 | `G62*19:2` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `date_goods_receipt` · Recepción registrada

Momento en que el almacén da la mercancía por recibida en su sistema.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 944 W17-02 (fecha) + W17-06/07 (hora) | `W17:2`, `W17:7` |
| EDIFACT / EANCOM | DTM+50 | `DTM+50:1.2` |
| GS1 XML | receivingDateTime |  |

> Distinto de la llegada del camión y del fin de descarga.

### `date_delivered_actual` · Entrega real al destinatario

Momento de la entrega al destinatario (prueba de entrega).

Tipo: `datetime` · Nivel: `transport` · Unidad canónica: ISO 8601

Mensajes: Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*35 | `G62*35:2` |
| EDIFACT / EANCOM | DTM+35 | `DTM+35:1.2` |
| GS1 XML | — |  |

### `date_stock_snapshot` · Momento de la foto de stock

Instante al que corresponden las existencias informadas.

Tipo: `datetime` · Nivel: `document` · Unidad canónica: ISO 8601

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 BIA04 + BIA05 | `BIA:4`, `BIA:5` |
| EDIFACT / EANCOM | DTM+366 | `DTM+366:1.2` |
| GS1 XML | inventory report date |  |

### `date_movement` · Momento del movimiento

Instante en que se produjo el ajuste o el cambio de estado.

Tipo: `datetime` · Nivel: `movement` · Unidad canónica: ISO 8601

Mensajes: Ajuste de inventario (+/−), Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W15-01 (+ G62 del detalle) | `W15:1` |
| EDIFACT / EANCOM | DTM del grupo INV (calificador acordado) |  |
| GS1 XML | eventTime (EPCIS) |  |

## Transporte

### `transp_mode` · Modo de transporte

Carretera, mar, aire, ferrocarril, paquetería o recogida por el cliente.

Tipo: `code` · Nivel: `transport` · Lista de códigos: [`w2w_transport_mode`](listas-de-codigos.md#w2w-transport-mode)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W66-02; W27-01 (91) | `W66:2`, `W27:1` |
| EDIFACT / EANCOM | TDT C220 8067 | `TDT+20:3.1` |
| GS1 XML | transportModeTypeCode |  |

### `transp_service_level` · Servicio de transporte

Servicio contratado (24 h, grupaje, carga completa, express…).

Tipo: `text` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W66-05 / W27-03 (ruta, texto) | `W66:5`, `W27:3` |
| EDIFACT / EANCOM | TDT (acordado) |  |
| GS1 XML | transportServiceLevelCode |  |

### `transp_freight_payment` · Pago del transporte

Quién paga el transporte: pagado, debido o tercero.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_freight_payment`](listas-de-codigos.md#w2w-freight-payment)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W66-01; W27-04 (146) | `W66:1`, `W27:4` |
| EDIFACT / EANCOM | TOD 4215 (PP pagado, CC debido, TP tercero) | `TOD:2.1` |
| GS1 XML | deliveryTerms (Prepaid / Collect / ThirdPartyToPay) |  |

### `transp_incoterm` · Incoterm

Condición de entrega Incoterms y lugar.

Tipo: `code` · Nivel: `document` · Unidad canónica: Incoterms 2020

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (W66-06/07 es punto FOB) |  |
| EDIFACT / EANCOM | TOD C100 4053 | `TOD:3.1` |
| GS1 XML | incotermsCode |  |

### `transp_vehicle_plate` · Matrícula del vehículo

Matrícula de la cabeza tractora o del camión.

Tipo: `text` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (W08 en 944 según acuerdo) |  |
| EDIFACT / EANCOM | TDT C222 8213 | `TDT+20:8.1` |
| GS1 XML | transportMeans id |  |

### `transp_trailer_id` · Remolque / equipo

Matrícula del remolque o número de equipo.

Tipo: `text` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W27-06 + W27-07 | `W27:6`, `W27:7` |
| EDIFACT / EANCOM | EQD+TE C237 8260 | `EQD+TE:2.1` |
| GS1 XML | transportEquipment id |  |

### `transp_container_id` · Contenedor

Número de contenedor marítimo.

Tipo: `text` · Nivel: `transport` · Unidad canónica: ISO 6346

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W27-06 + W27-07 |  |
| EDIFACT / EANCOM | EQD+CN C237 8260 | `EQD+CN:2.1` |
| GS1 XML | — |  |

### `transp_seal_number` · Precinto

Número de precinto del vehículo o contenedor.

Tipo: `text` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*SN | `N9*SN:2` |
| EDIFACT / EANCOM | SEL 9308 | `SEL:1.1` |
| GS1 XML | — |  |

### `transp_equipment_type` · Tipo de equipo

Tipo de vehículo o equipo (lona, frigorífico…).

Tipo: `code` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W09-01; W27-05 (40) | `W09:1`, `W27:5` |
| EDIFACT / EANCOM | EQD C224 8155 | `EQD:3.1` |
| GS1 XML | transportEquipmentTypeCode |  |

### `transp_pallet_exchange` · Intercambio de palés

Si el transportista debe intercambiar palés en la entrega.

Tipo: `code` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W66-03 (399) | `W66:3` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `transp_cod_amount` · Contra reembolso

Importe a cobrar en la entrega.

Tipo: `amount` · Nivel: `document` · Unidad canónica: ISO 4217

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W66-09 (+ W66-08 forma de pago) | `W66:9` |
| EDIFACT / EANCOM | MOA (calificador acordado) |  |
| GS1 XML | — |  |

## Temperatura y cadena de frío

### `temp_regime` · Régimen de temperatura

Etiqueta del régimen exigido (ambiente, refrigerado, congelado…). Lo normativo son temp_min_c y temp_max_c.

Tipo: `code` · Nivel: `document` · Lista de códigos: [`w2w_temp_regime`](listas-de-codigos.md#w2w-temp-regime)

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W09-01 (equipo frigorífico) + rango |  |
| EDIFACT / EANCOM | TMP + RNG; HAN |  |
| GS1 XML | temperatura de transporte/almacenaje (GDSN: tradeItemTemperatureInformation) |  |

### `temp_min_c` · Temperatura mínima

Temperatura mínima admisible durante el transporte o la operación.

Tipo: `measure` · Nivel: `document` · Unidad canónica: °C

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W09-02 (+ W09-03 unidad) | `W09:2` |
| EDIFACT / EANCOM | RNG (mínimo) con TMP |  |
| GS1 XML | minimumTemperature |  |

> Convertir desde Fahrenheit si W09-03 = FA.

### `temp_max_c` · Temperatura máxima

Temperatura máxima admisible durante el transporte o la operación.

Tipo: `measure` · Nivel: `document` · Unidad canónica: °C

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W09-04 (+ W09-05 unidad) | `W09:4` |
| EDIFACT / EANCOM | RNG (máximo) con TMP |  |
| GS1 XML | maximumTemperature |  |

### `temp_measured_receipt_c` · Temperatura medida en recepción

Temperatura medida al recibir la mercancía.

Tipo: `measure` · Nivel: `document` · Unidad canónica: °C

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 944 W18-02 (+ W18-03 unidad) | `W18:2` |
| EDIFACT / EANCOM | — en RECADV (FTX o acuerdo); TMP en HANMOV |  |
| GS1 XML | — |  |

> Clave en frío: con temp_min_c/temp_max_c permite abrir una diferencia de temperatura.

### `temp_probe_location` · Punto de medición

Dónde se midió la temperatura (producto, palé, vehículo…).

Tipo: `code` · Nivel: `document`

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 944 W18-01 (456) | `W18:1` |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

## Artículo en el documento

### `item_code_depositor` · Código de artículo del depositante

Código (SKU) con el que el propietario de la mercancía identifica el artículo.

Tipo: `identifier` · Nivel: `line`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Pares calificador/ID con VN o SK: W01-04/05, W04-04/05, W07-04/05, W12-07/08, W19-05/06; 846 LIN-02/03 | `W01:5`, `W04:5`, `W07:5`, `W07:7`, `W01:7`, `W04:7`, `W12:8`, `W19:6`, `LIN:3` |
| EDIFACT / EANCOM | PIA con 7143 = SA (artículo del proveedor) si el depositante es el proveedor; si no, acordado | `PIA+5:2.1`, `PIA+1:2.1` |
| GS1 XML | additionalTradeItemIdentification (SUPPLIER_ASSIGNED) |  |

> «Código de artículo» sin dueño no existe en w2w: siempre se sabe de quién es el código.

### `item_code_warehouse` · Código de artículo del almacén

Código del artículo en el SGA del almacén, si es distinto del del depositante.

Tipo: `identifier` · Nivel: `line`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Par calificador/ID acordado |  |
| EDIFACT / EANCOM | PIA con 7143 acordado |  |
| GS1 XML | additionalTradeItemIdentification (acordado) |  |

### `item_code_buyer` · Código de artículo del comprador

Código del artículo según el cliente final.

Tipo: `identifier` · Nivel: `line`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Calificadores BP / IN |  |
| EDIFACT / EANCOM | PIA con 7143 = IN o BP |  |
| GS1 XML | additionalTradeItemIdentification (BUYER_ASSIGNED) |  |

### `item_gtin` · GTIN (EAN)

GTIN de la unidad comercial indicada en la línea, normalizado a 14 dígitos y con dígito de control validado.

Tipo: `identifier` · Nivel: `line` · Unidad canónica: GTIN-14

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-03, W04-03, W07-03, W12-06, W19-04 (UPC de caja, 12 díg.) o pares con UK (GTIN-14), EN (EAN-13), UP (UPC) | `W01:3`, `W04:3`, `W07:3`, `W12:6`, `W19:4` |
| EDIFACT / EANCOM | LIN C212 7140 con 7143 = SRV (GTIN) o EN | `LIN:3.1` |
| GS1 XML | gtin (GS1 AI 01) |  |

> El UPC de caja de X12 tiene 12 dígitos: un EAN-13 o GTIN-14 tiene que ir en el par calificador/ID.

### `item_gtin_level` · Nivel de embalaje del GTIN

Si el GTIN corresponde a la unidad de consumo, a la caja o al palé.

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_pack_level`](listas-de-codigos.md#w2w-pack-level)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (se deduce del maestro) |  |
| EDIFACT / EANCOM | — (QTY+59 indica unidades de consumo por unidad comercial) |  |
| GS1 XML | tradeItemUnitDescriptorCode |  |

### `item_description` · Descripción del artículo

Descripción legible.

Tipo: `text` · Nivel: `line`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−), Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G69-01 | `G69:1` |
| EDIFACT / EANCOM | IMD C273 7008 | `IMD:3.4` |
| GS1 XML | tradeItemDescription |  |

### `item_category` · Familia del artículo

Familia o categoría según el emisor.

Tipo: `text` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | IMD codificado o acordado |  |
| GS1 XML | gpcCategoryCode |  |

### `item_hs_code` · Código arancelario (HS/TARIC)

Clasificación arancelaria.

Tipo: `code` · Nivel: `master` · Unidad canónica: HS / NC / TARIC

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-10/11 (calificador de mercancía) | `W01:11` |
| EDIFACT / EANCOM | PIA con 7143 = HS |  |
| GS1 XML | importClassificationValue |  |

### `item_country_of_origin` · País de origen

País de origen de la mercancía.

Tipo: `code` · Nivel: `master` · Unidad canónica: ISO 3166-1 alfa-2

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | ALI 3239 |  |
| GS1 XML | countryOfOrigin |  |

### `item_un_number` · N.º ONU (mercancía peligrosa)

Número ONU de la mercancía peligrosa (ADR).

Tipo: `text` · Nivel: `master` · Unidad canónica: UN + 4 díg.

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Segmentos de mercancía peligrosa del detalle del 940 |  |
| EDIFACT / EANCOM | DGS (número UNDG) |  |
| GS1 XML | dangerousGoodsUNIdentifier |  |

### `item_adr_class` · Clase ADR

Clase de peligro ADR.

Tipo: `text` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Segmentos de mercancía peligrosa |  |
| EDIFACT / EANCOM | DGS C205 |  |
| GS1 XML | dangerousGoodsHazardousCode |  |

## Maestro de artículo y embalaje

### `pack_base_uom` · Unidad base de inventario

Unidad en la que se cuenta el stock del artículo; todas las demás se convierten a ella.

Tipo: `code` · Nivel: `master` · Unidad canónica: UN/ECE Rec 20

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | Unidad de la línea del 888/832 |  |
| EDIFACT / EANCOM | PRICAT (unidad de QTY/MEA) |  |
| GS1 XML | tradeItemUnitDescriptor BASE_UNIT_OR_EACH |  |

### `pack_level` · Nivel de embalaje

Nivel que describe la fila: unidad, envase interior, caja, capa o palé.

Tipo: `code` · Nivel: `master` · Lista de códigos: [`w2w_pack_level`](listas-de-codigos.md#w2w-pack-level)

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | PAC / acordado |  |
| GS1 XML | tradeItemUnitDescriptorCode |  |

### `pack_qty_base_units` · Unidades base por nivel

Cuántas unidades base contiene una unidad de este nivel (p. ej. unidades por caja).

Tipo: `decimal` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W20-01 (unidades interiores por exterior) | `W20:1` |
| EDIFACT / EANCOM | QTY+59 (unidades de consumo en la unidad comercial); QTY+52 (cantidad por envase) | `QTY+59:1.2`, `QTY+52:1.2` |
| GS1 XML | quantityOfNextLowerLevelTradeItem |  |

### `pack_cases_per_layer` · Cajas por capa

Cajas en cada capa del palé.

Tipo: `integer` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-12 / W04-12 (3 primeros dígitos de «Pallet Block and Tiers») | `W01:12`, `W04:12` |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfTradeItemsPerPalletLayer |  |

> Un solo elemento X12 (6 dígitos) se reparte en dos campos w2w.

### `pack_layers_per_pallet` · Capas por palé

Número de capas del palé.

Tipo: `integer` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-12 / W04-12 (3 últimos dígitos) | `W01:12`, `W04:12` |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfLayersPerPallet |  |

### `pack_cases_per_pallet` · Cajas por palé

Cajas por palé completo.

Tipo: `integer` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (cajas por capa × capas) |  |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfTradeItemsPerPallet |  |

### `pack_gross_weight_kg` · Peso bruto del nivel

Peso bruto de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: kg

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W20-04/05/06 (peso, calificador G, unidad) | `W20:4` |
| EDIFACT / EANCOM | MEA 6313 = AAB (peso bruto unitario) | `MEA+PD+AAB:3.2`, `MEA+PD+AAB:3.1` |
| GS1 XML | grossWeight |  |

### `pack_net_weight_kg` · Peso neto del nivel

Peso neto de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: kg

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W20-04/05/06 (calificador N); W20-07 (peso unitario) | `W20:7` |
| EDIFACT / EANCOM | MEA 6313 = AAA (peso neto unitario) | `MEA+PD+AAA:3.2`, `MEA+PD+AAA:3.1` |
| GS1 XML | netWeight |  |

> Error frecuente: llevar AAA (neto) y AAB (bruto) al mismo campo.

### `pack_length_m` · Largo

Largo (profundidad) de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: m

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = LN | `MEA+PD+LN:3.2` |
| GS1 XML | depth |  |

### `pack_width_m` · Ancho

Ancho de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: m

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = WD | `MEA+PD+WD:3.2` |
| GS1 XML | width |  |

### `pack_height_m` · Alto

Alto de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: m

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = HT | `MEA+PD+HT:3.2` |
| GS1 XML | height |  |

### `pack_volume_m3` · Volumen del nivel

Volumen de una unidad de este nivel.

Tipo: `measure` · Nivel: `master` · Unidad canónica: m³

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W20-08/09 | `W20:8` |
| EDIFACT / EANCOM | MEA 6313 = AAW (bruto) o ABJ |  |
| GS1 XML | — |  |

### `pack_pallet_type` · Tipo de palé

Tipo y medida de palé (EUR 800×1200, ISO 1000×1200…).

Tipo: `code` · Nivel: `master` · Lista de códigos: [`w2w_pallet_type`](listas-de-codigos.md#w2w-pallet-type)

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas, Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (PAL / acordado) |  |
| EDIFACT / EANCOM | PAC 7065 (Rec 21 o acordado) |  |
| GS1 XML | platformTypeCode |  |

### `pack_pallet_height_m` · Altura del palé completo

Altura total del palé cargado, incluida la base.

Tipo: `measure` · Nivel: `master` · Unidad canónica: m

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | MEA HT a nivel palé |  |
| GS1 XML | height (nivel PALLET) |  |

### `item_shelf_life_total_s` · Vida útil total

Vida útil desde la fabricación.

Tipo: `duration` · Nivel: `master` · Unidad canónica: s

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+363 (periodo de vida útil total) | `DTM+363:1.2` |
| GS1 XML | minimumTradeItemLifespanFromTimeOfProduction (días) |  |

> Si llega en días, se multiplica por 86 400.

### `item_min_shelf_life_despatch_s` · Vida útil mínima al expedir

Vida útil restante mínima que debe tener la mercancía al salir del almacén.

Tipo: `duration` · Nivel: `master` · Unidad canónica: s

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+364 | `DTM+364:1.2` |
| GS1 XML | — |  |

### `item_min_shelf_life_receipt_s` · Vida útil mínima al recibir

Vida útil restante mínima que debe tener la mercancía al llegar al destino.

Tipo: `duration` · Nivel: `master` · Unidad canónica: s

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+418 | `DTM+418:1.2` |
| GS1 XML | minimumTradeItemLifespanFromTimeOfArrival (días) |  |

### `item_lot_controlled` · Control de lote

El artículo se gestiona por lote.

Tipo: `boolean` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | indicador de lote (GDSN) |  |

### `item_expiry_controlled` · Control de fecha de producto

El artículo exige fecha de caducidad o de consumo preferente.

Tipo: `boolean` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `item_serial_controlled` · Control de número de serie

El artículo se gestiona por número de serie.

Tipo: `boolean` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `item_variable_weight` · Peso variable

El artículo se vende o se factura por peso real.

Tipo: `boolean` · Nivel: `master`

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | isTradeItemAVariableUnit |  |

### `item_storage_temp_min_c` · Temperatura mínima de almacenaje

Temperatura mínima de conservación del artículo.

Tipo: `measure` · Nivel: `master` · Unidad canónica: °C

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — (PRICAT acordado) |  |
| GS1 XML | tradeItemTemperatureInformation (mínima) |  |

### `item_storage_temp_max_c` · Temperatura máxima de almacenaje

Temperatura máxima de conservación del artículo.

Tipo: `measure` · Nivel: `master` · Unidad canónica: °C

Mensajes: Maestro de artículos, Maestro de embalajes y unidades logísticas

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — (PRICAT acordado) |  |
| GS1 XML | tradeItemTemperatureInformation (máxima) |  |

## Línea

### `line_number` · Número de línea

Número de la línea en este documento.

Tipo: `integer` · Nivel: `line`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | LX-01 | `LX:1` |
| EDIFACT / EANCOM | LIN 1082 | `LIN:1.1` |
| GS1 XML | lineItemNumber |  |

### `line_ref_original` · Línea del documento original

Número de línea de la orden o del aviso a los que responde esta línea.

Tipo: `integer` · Nivel: `line`

Mensajes: Confirmación de salida, Confirmación de entrada, Estado del pedido

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*LI | `N9*LI:2` |
| EDIFACT / EANCOM | RFF+LI; o número de línea en RFF C506 1156 | `RFF+LI:1.2`, `RFF+ON:1.3` |
| GS1 XML | parentLineItemNumber |  |

### `line_status` · Estado de la línea

Resultado de la línea: completa, parcial con o sin pendiente, anulada, sustituida, sin stock.

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_line_status`](listas-de-codigos.md#w2w-line-status)

Mensajes: Confirmación de salida, Estado del pedido

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W12-01 (368) | `W12:1` |
| EDIFACT / EANCOM | OSTRPT STS; en DESADV se deduce de QTY+12 frente a la orden |  |
| GS1 XML | — |  |

### `line_change_reason` · Motivo de la diferencia

Por qué la línea no sale o no entra como se pidió o avisó.

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_line_change_reason`](listas-de-codigos.md#w2w-line-change-reason)

Mensajes: Confirmación de salida, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W12-19 (892) | `W12:19` |
| EDIFACT / EANCOM | QVR (4221 tipo de discrepancia, 4295 motivo) |  |
| GS1 XML | — |  |

### `line_requested_stock_status` · Estado de stock pedido

De qué estado de stock hay que expedir (disponible, segunda calidad, dañado…).

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_stock_status`](listas-de-codigos.md#w2w-stock-status)

Mensajes: Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-14 (286) | `W01:14` |
| EDIFACT / EANCOM | INV 7491 (acordado) |  |
| GS1 XML | — |  |

### `line_requested_lot` · Lote pedido

Lote concreto que se pide expedir.

Tipo: `text` · Nivel: `line`

Mensajes: Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-13 o N9*LT | `W01:13` |
| EDIFACT / EANCOM | GIN+BX en la línea |  |
| GS1 XML | batchNumber |  |

### `line_min_shelf_life_s` · Vida útil mínima exigida en la línea

Vida útil restante mínima que exige el destinatario para esta línea concreta.

Tipo: `duration` · Nivel: `line` · Unidad canónica: s

Mensajes: Orden de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+364 en la línea |  |
| GS1 XML | — |  |

> Sustituye al valor del maestro solo para esta línea.

## Cantidades

### `qty_uom` · Unidad de la cantidad

Unidad de la cantidad a la que acompaña. Nunca va sola: siempre pertenece a una cantidad concreta.

Tipo: `code` · Nivel: `line` · Unidad canónica: UN/ECE Rec 20

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W01-02, W04-02, W07-02, W12-05, W19-03, W13-02, QTY-03 (355) | `W01:2`, `W04:2`, `W07:2`, `W12:5`, `W19:3`, `W13:2` |
| EDIFACT / EANCOM | QTY C186 6411 | `QTY+{any}:1.3` |
| GS1 XML | measurementUnitCode |  |

> X12 usa su lista 355 (EA, CA, PL, KG…): w2w la convierte a Rec 20.

### `qty_instructed` · Cantidad a expedir

Cantidad que el depositante ordena expedir al almacén.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Orden de salida, Modificación o cancelación de orden, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 940 W01-01; 945 W12-02 (eco de la orden) | `W01:1`, `W12:2` |
| EDIFACT / EANCOM | INSDES QTY+113 (o QTY+21 por acuerdo); QTY+1 en la orden | `QTY+113:1.2`, `QTY+1:1.2` |
| GS1 XML | requestedQuantity / plannedDespatchQuantity |  |

### `qty_ordered_buyer` · Cantidad pedida por el comprador

Cantidad del pedido original del cliente final; puede diferir de la instruida al almacén.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+21 | `QTY+21:1.2` |
| GS1 XML | requestedQuantity (pedido) |  |

### `qty_announced` · Cantidad avisada

Cantidad que el aviso de entrada dice que llegará.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 943 W04-01; 944 W14-02 (total enviado) | `W04:1`, `W14:2` |
| EDIFACT / EANCOM | DESADV QTY+12 cuando el DESADV es aviso de entrada | `QTY+12:1.2`, `QTY+1:1.2` |
| GS1 XML | despatchedQuantity (instrucción de entrada) |  |

### `qty_received` · Cantidad recibida

Cantidad física recibida, antes de separar aceptada y no aceptada.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W07-01; W14-01 (total) | `W07:1` |
| EDIFACT / EANCOM | QTY+48 | `QTY+48:1.2`, `QTY+1:1.2` |
| GS1 XML | receivedQuantity |  |

### `qty_received_accepted` · Recibida y aceptada

Cantidad recibida que entra en stock aceptado.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (W07-01 menos las excepciones W13 01/08/09) |  |
| EDIFACT / EANCOM | QTY+194 | `QTY+194:1.2` |
| GS1 XML | acceptedQuantity |  |

### `qty_received_rejected` · Recibida y rechazada

Cantidad recibida no aceptada (a devolver o destruir).

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 08 |  |
| EDIFACT / EANCOM | QTY+195 (a devolver); QTY+196 (a destruir) | `QTY+195:1.2`, `QTY+196:1.2` |
| GS1 XML | rejectedQuantity |  |

### `qty_received_damaged` · Recibida dañada

Cantidad recibida en mal estado.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 01; W14-03 (total dañado o retenido) | `W14:3` |
| EDIFACT / EANCOM | QTY+124 | `QTY+124:1.2` |
| GS1 XML | — |  |

### `qty_received_on_hold` · Recibida y retenida

Cantidad recibida que queda retenida pendiente de decisión.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 09 |  |
| EDIFACT / EANCOM | QTY+253 (en cuarentena) | `QTY+253:1.2` |
| GS1 XML | — |  |

### `qty_shipped` · Cantidad expedida

Cantidad que salió realmente del almacén.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de salida, Estado del pedido

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 945 W12-03; W03-01 (total) | `W12:3` |
| EDIFACT / EANCOM | DESADV QTY+12 cuando es confirmación de salida; OSTRPT QTY | `QTY+12:1.2`, `QTY+1:1.2` |
| GS1 XML | despatchedQuantity (notificación de salida) |  |

### `qty_not_shipped` · Cantidad no expedida

Diferencia entre lo instruido y lo expedido.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de salida

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W12-04 (diferencia) | `W12:4` |
| EDIFACT / EANCOM | QTY+119 (servida de menos) | `QTY+119:1.2` |
| GS1 XML | — |  |

### `qty_backordered` · Cantidad pendiente

Parte no expedida que saldrá más tarde.

Tipo: `quantity` · Nivel: `line` · Unidad canónica: Rec 20

Mensajes: Confirmación de salida, Estado del pedido

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W12-04 con W12-01 = BP o BO |  |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `qty_on_hand` · Existencias físicas

Total físico en el almacén, en cualquier estado.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 QTY*17 | `QTY*17:2` |
| EDIFACT / EANCOM | INVRPT QTY+145 (stock real) | `QTY+145:1.2`, `QTY+1:1.2` |
| GS1 XML | inventory quantity (on hand) |  |

### `qty_available` · Disponible

Cantidad libre para expedir.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 QTY*33 | `QTY*33:2` |
| EDIFACT / EANCOM | QTY+145 con INV 7491 = 1 (producto aceptado) |  |
| GS1 XML | sellable_accessible (disposición CBV) |  |

### `qty_reserved` · Reservada

Cantidad comprometida para órdenes.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 QTY*27 (comprometida) | `QTY*27:2` |
| EDIFACT / EANCOM | QTY+248 | `QTY+248:1.2` |
| GS1 XML | — |  |

### `qty_quarantine` · En cuarentena / retenida por calidad

Cantidad retenida pendiente de calidad.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (947 con 05/08 como movimiento) |  |
| EDIFACT / EANCOM | QTY+253 | `QTY+253:1.2` |
| GS1 XML | non_sellable_quarantined (disposición CBV) |  |

### `qty_blocked_owner` · Retenida por el propietario

Cantidad bloqueada por decisión del depositante.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+254 | `QTY+254:1.2` |
| GS1 XML | — |  |

### `qty_damaged_stock` · Stock dañado

Cantidad en stock en mal estado.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846 QTY*74 | `QTY*74:2` |
| EDIFACT / EANCOM | QTY+124 con INV 7491 = 2 | `QTY+124:1.2` |
| GS1 XML | non_sellable_damaged (disposición CBV) |  |

### `qty_in_transit` · En tránsito

Cantidad en camino entre almacenes o al almacén.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+198 | `QTY+198:1.2` |
| GS1 XML | in_transit (disposición CBV) |  |

### `qty_counted` · Cantidad contada

Resultado de un recuento físico.

Tipo: `quantity` · Nivel: `stock` · Unidad canónica: Rec 20

Mensajes: Ajuste de inventario (+/−), Foto de stock

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W19-02 con W19-01 = AA |  |
| EDIFACT / EANCOM | QTY+257 (en inventario físico) | `QTY+257:1.2` |
| GS1 XML | — |  |

### `qty_adjustment` · Variación de stock (con signo)

Cambio del total de stock: positivo entra, negativo sale.

Tipo: `quantity` · Nivel: `movement` · Unidad canónica: Rec 20, con signo

Mensajes: Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W19-02 (sin signo: lo da W19-01, 0x resta y 5x suma) | `W19:2` |
| EDIFACT / EANCOM | QTY+156 + INV 4501 (1 salida, 2 entrada) | `QTY+156:1.2`, `INV+{any}:1.1` |
| GS1 XML | inventory event quantity |  |

> w2w guarda siempre el signo; no depende de que el lector conozca la lista de motivos.

### `qty_status_changed` · Cantidad que cambia de estado

Cantidad que pasa de un estado a otro sin cambiar el total.

Tipo: `quantity` · Nivel: `movement` · Unidad canónica: Rec 20

Mensajes: Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W19-02 con W19-01 = 05/55/08/88 |  |
| EDIFACT / EANCOM | INVRPT (pareja de grupos INV) o HANMOV QTY |  |
| GS1 XML | Operations Instruction quantity |  |

### `qty_lu_count` · Número de palés

Número de unidades logísticas (palés) del envío.

Tipo: `integer` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W03-06/07 o W14-04/05 con unidad PL | `W03:6`, `W14:4` |
| EDIFACT / EANCOM | PAC 7224 con tipo palé | `PAC:1.1` |
| GS1 XML | — |  |

### `qty_package_count` · Número de bultos

Número de bultos (cajas) del envío.

Tipo: `integer` · Nivel: `transport`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W03-06/07 con unidad CT/CA |  |
| EDIFACT / EANCOM | PAC 7224 con tipo caja; CNT |  |
| GS1 XML | — |  |

## Lote, series y fechas de producto

### `lot_number` · Lote

Lote o partida de fabricación asignado por el fabricante (GS1 AI 10).

Tipo: `text` · Nivel: `batch_detail` · Unidad canónica: hasta 20 caracteres

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*LT; los elementos «Warehouse Lot Number» (451) solo si el acuerdo los usa para el lote del fabricante | `N9*LT:2`, `REF*LT:2` |
| EDIFACT / EANCOM | GIN+BX | `GIN+BX:2.1` |
| GS1 XML | batchNumber (GS1 AI 10) |  |

> El 451 de X12 admite como mucho 12 caracteres y lo asigna el almacén: riesgo de truncar un lote GS1 de 20.

### `lot_warehouse` · Lote interno del almacén

Partida que asigna el almacén a la entrada.

Tipo: `text` · Nivel: `batch_detail`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W07-08, W12-09, W19-09, W13-04, W01-13 (451) | `W07:8`, `W12:9`, `W19:9`, `W13:4` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

> Error frecuente: leer el lote en W07-07, que es un código de producto; el lote es W07-08.

### `serial_number` · Número de serie

Número de serie de la unidad (GS1 AI 21).

Tipo: `text` · Nivel: `batch_detail`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N9*SE; bucle LX de números de serie |  |
| EDIFACT / EANCOM | GIN+BN | `GIN+BN:2.1` |
| GS1 XML | serialNumber (GS1 AI 21) |  |

### `date_expiry` · Fecha de caducidad

Fecha límite de consumo por seguridad (GS1 AI 17). Pasada, el producto no se puede vender.

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*36; DTM*036 | `G62*36:2`, `DTM*036:2` |
| EDIFACT / EANCOM | DTM+36 | `DTM+36:1.2` |
| GS1 XML | itemExpirationDate (GS1 AI 17) |  |

> Caducidad y consumo preferente son distintas por ley (Reglamento UE 1169/2011): no deben ir en el mismo campo.

### `date_best_before` · Consumo preferente

Fecha de consumo preferente (GS1 AI 15).

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (sin calificador propio; acordar G62*36, BJ o FD) |  |
| EDIFACT / EANCOM | DTM+361 | `DTM+361:1.2` |
| GS1 XML | bestBeforeDate (GS1 AI 15) |  |

### `date_sell_by` · Fecha límite de venta

Última fecha de venta (GS1 AI 16).

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+360 | `DTM+360:1.2` |
| GS1 XML | sellByDate (GS1 AI 16) |  |

### `date_production` · Fecha de fabricación

Fecha de fabricación (GS1 AI 11).

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*BL | `G62*BL:2` |
| EDIFACT / EANCOM | DTM+94 | `DTM+94:1.2` |
| GS1 XML | productionDate (GS1 AI 11) |  |

### `date_packaging` · Fecha de envasado

Fecha de envasado (GS1 AI 13).

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | G62*BF | `G62*BF:2` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | packagingDate (GS1 AI 13) |  |

### `date_first_freeze` · Fecha de congelación

Fecha de (primera) congelación (GS1 AI 7006). Obligatoria en la etiqueta para carne, preparados de carne y pesca sin transformar congelados.

Tipo: `date` · Nivel: `batch_detail` · Unidad canónica: ISO 8601

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (acordado) |  |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | GS1 AI 7006 |  |

### `net_weight_actual_kg` · Peso neto real

Peso neto real de la línea o unidad (artículos de peso variable).

Tipo: `measure` · Nivel: `line` · Unidad canónica: kg

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W12-10/11/12 (peso, calificador, unidad); W19-10 | `W12:10`, `W19:10` |
| EDIFACT / EANCOM | MEA 6313 = N (peso neto real) |  |
| GS1 XML | netWeight (GS1 AI 310n) |  |

## Unidad logística (palé / bulto)

### `lu_sscc` · SSCC

Código de la unidad logística (matrícula del palé, GS1 AI 00).

Tipo: `identifier` · Nivel: `logistic_unit` · Unidad canónica: 18 dígitos

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | MAN*GM; MAN*AA | `MAN*GM:2`, `MAN*AA:2` |
| EDIFACT / EANCOM | GIN+BJ (grupo PCI-GIN) | `GIN+BJ:2.1` |
| GS1 XML | sscc (GS1 AI 00) |  |

### `lu_parent_sscc` · SSCC de la unidad contenedora

SSCC de la unidad que contiene a esta (palé que contiene la caja).

Tipo: `identifier` · Nivel: `logistic_unit` · Unidad canónica: 18 dígitos

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 856 HL-02 (jerarquía) |  |
| EDIFACT / EANCOM | CPS 7166 (secuencia padre) |  |
| GS1 XML | parentLogisticUnit |  |

### `lu_type` · Tipo de unidad logística

Palé (y su tipo), caja, contenedor rodante…

Tipo: `code` · Nivel: `logistic_unit` · Unidad canónica: Rec 21 + w2w_pallet_type · Lista de códigos: [`w2w_pallet_type`](listas-de-codigos.md#w2w-pallet-type)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (unidad PL en W03/W14; PAL) |  |
| EDIFACT / EANCOM | PAC 7065 | `PAC:3.1` |
| GS1 XML | packageTypeCode |  |

### `lu_gross_weight_kg` · Peso bruto de la unidad logística

Peso bruto del palé o bulto.

Tipo: `measure` · Nivel: `logistic_unit` · Unidad canónica: kg

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | MEA en el bucle de bultos del 945 |  |
| EDIFACT / EANCOM | MEA 6313 = AAB o G en el grupo del bulto |  |
| GS1 XML | grossWeight |  |

### `lu_height_m` · Altura de la unidad logística

Altura del palé o bulto.

Tipo: `measure` · Nivel: `logistic_unit` · Unidad canónica: m

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | MEA |  |
| EDIFACT / EANCOM | MEA 6313 = HT en el grupo del bulto |  |
| GS1 XML | height |  |

## Stock y movimientos

### `stock_status` · Estado del stock

Estado de la cantidad informada: disponible, cuarentena, retenido, dañado…

Tipo: `code` · Nivel: `stock` · Lista de códigos: [`w2w_stock_status`](listas-de-codigos.md#w2w-stock-status)

Mensajes: Foto de stock, Ajuste de inventario (+/−), Confirmación de salida, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 846: calificador de QTY; 947: W19-16 (529) | `W19:16` |
| EDIFACT / EANCOM | INV 7491; calificadores QTY (253, 254…); STS | `INV+{any}:2.1`, `STS+{any}:2.1` |
| GS1 XML | disposición CBV (sellable_accessible, non_sellable_quarantined…) |  |

### `stock_status_from` · Estado de origen

Estado del que sale la cantidad en un cambio de estado.

Tipo: `code` · Nivel: `movement` · Lista de códigos: [`w2w_stock_status`](listas-de-codigos.md#w2w-stock-status)

Mensajes: Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W19-01 (05/55 retención, 08/88 inspección) |  |
| EDIFACT / EANCOM | INVRPT: grupo INV de salida |  |
| GS1 XML | Operations Instruction (estado actual) |  |

### `stock_status_to` · Estado de destino

Estado al que pasa la cantidad en un cambio de estado.

Tipo: `code` · Nivel: `movement` · Lista de códigos: [`w2w_stock_status`](listas-de-codigos.md#w2w-stock-status)

Mensajes: Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 947 W19-01 |  |
| EDIFACT / EANCOM | INVRPT: grupo INV de entrada |  |
| GS1 XML | Operations Instruction (estado nuevo) |  |

### `stock_location` · Ubicación en el almacén

Hueco o zona dentro del almacén.

Tipo: `text` · Nivel: `stock`

Mensajes: Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — (N9 acordado) |  |
| EDIFACT / EANCOM | LOC+14 (ubicación de la mercancía) en el grupo INV | `LOC+14:2.1` |
| GS1 XML | — |  |

### `warehouse_site_id` · Centro / almacén físico

Instalación concreta del operador (no la empresa).

Tipo: `identifier` · Nivel: `document` · Lista de códigos: [`w2w_id_scheme`](listas-de-codigos.md#w2w-id-scheme)

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | N1*WH (N1-04) | `N1*WH:4` |
| EDIFACT / EANCOM | LOC+18 (almacén) | `LOC+18:2.1` |
| GS1 XML | inventoryLocation (GLN) |  |

> Los estándares son por almacén: este campo decide qué perfil aplica.

### `mov_type` · Tipo de movimiento

Recepción, expedición, ajuste, cambio de estado, traspaso, cambio de propietario…

Tipo: `code` · Nivel: `movement` · Lista de códigos: [`w2w_movement_type`](listas-de-codigos.md#w2w-movement-type)

Mensajes: Ajuste de inventario (+/−), Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W19-16 (529); W15-05 (640); 514 (A, B, O, S) | `W15:5` |
| EDIFACT / EANCOM | INV 4499 (1 recepción, 2 entrega, 5 traspaso de propiedad…) |  |
| GS1 XML | bizStep (CBV: receiving, shipping, holding…) |  |

### `mov_reason` · Motivo del movimiento

Por qué cambia el stock: recuento, rotura, caducidad, hallazgo, error…

Tipo: `code` · Nivel: `movement` · Lista de códigos: [`w2w_adjustment_reason`](listas-de-codigos.md#w2w-adjustment-reason)

Mensajes: Ajuste de inventario (+/−), Cambio de estado (bloqueo / desbloqueo)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W19-01 (181) | `W19:1` |
| EDIFACT / EANCOM | INV 4499 (motivo) | `INV+{any}:3.1` |
| GS1 XML | — |  |

> Error frecuente: leer el motivo en INV-01, que es la dirección del movimiento (4501).

### `receipt_condition` · Estado de la recepción

Cómo llegó la mercancía: bien, dañada, falta, sobra, rechazada, retenida…

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_receipt_condition`](listas-de-codigos.md#w2w-receipt-condition)

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W13-03 (412) | `W13:3` |
| EDIFACT / EANCOM | QVR 4221 / STS (acordado) |  |
| GS1 XML | — |  |

### `damage_reason` · Causa del daño

Causa del daño detectado en recepción.

Tipo: `code` · Nivel: `line` · Lista de códigos: [`w2w_damage_reason`](listas-de-codigos.md#w2w-damage-reason)

Mensajes: Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W13-05 (853) | `W13:5` |
| EDIFACT / EANCOM | QVR 4295 (acordado) |  |
| GS1 XML | — |  |

## Totales de control

### `total_line_count` · Número de líneas

Total de líneas del documento (control).

Tipo: `integer` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | CTT-01 | `CTT:1` |
| EDIFACT / EANCOM | CNT+2 | `CNT+2:1.2` |
| GS1 XML | — |  |

### `total_quantity` · Cantidad total

Suma de cantidades del documento (control).

Tipo: `decimal` · Nivel: `document`

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada, Foto de stock, Cambio de estado (bloqueo / desbloqueo), Ajuste de inventario (+/−)

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W76-01 (940); W03-01 (943/945); W14-01 (944) | `W76:1`, `W03:1`, `W14:1` |
| EDIFACT / EANCOM | CNT+1 | `CNT+1:1.2` |
| GS1 XML | — |  |

### `total_gross_weight_kg` · Peso bruto total

Peso bruto total del envío.

Tipo: `measure` · Nivel: `transport` · Unidad canónica: kg

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W03-02/03; W76 | `W03:2`, `W03:3` |
| EDIFACT / EANCOM | MEA 6313 = AAD (peso bruto total) |  |
| GS1 XML | totalGrossWeight |  |

### `total_volume_m3` · Volumen total

Volumen total del envío.

Tipo: `measure` · Nivel: `transport` · Unidad canónica: m³

Mensajes: Orden de salida, Modificación o cancelación de orden, Expedición (carga y transporte), Estado del pedido, Confirmación de salida, Aviso de entrada, Confirmación de entrada

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | W03-04/05 | `W03:4`, `W03:5` |
| EDIFACT / EANCOM | MEA 6313 = AAW |  |
| GS1 XML | totalVolume |  |

## Técnico

### `tech_record_type` · Tipo de registro

Identificador del tipo de registro en ficheros planos (cabecera, línea…).

Tipo: `text` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> No es un dato de negocio.

### `tech_control_count` · Recuento de control

Número de segmentos, mensajes o grupos que declara el segmento de cierre de cada sobre. w2w lo usa para comprobar que el mensaje llegó entero; no es un dato de negocio.

Tipo: `integer` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | SE-01 (segmentos), GE-01 (transacciones), IEA-01 (grupos) | `SE:1`, `GE:1`, `IEA:1` |
| EDIFACT / EANCOM | UNT 0074 (segmentos), UNZ 0036 (mensajes) | `UNT:1.1`, `UNZ:1.1` |
| GS1 XML | — |  |

> La referencia de cierre (SE-02, UNT 0062…) no va aquí: repite msg_id.

### `tech_filler` · Relleno

Espacios o ceros de relleno en formatos de ancho fijo.

Tipo: `text` · Nivel: `message`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `tech_ack_status` · Resultado del acuse

Aceptado, aceptado con errores o rechazado.

Tipo: `code` · Nivel: `message`

Mensajes: Acuse técnico

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 997 AK5 / AK9; 999 IK5 | `AK9:1`, `AK5:1` |
| EDIFACT / EANCOM | CONTRL UCI 0083; APERAK |  |
| GS1 XML | — |  |

### `tech_error_text` · Error del acuse

Código y texto del error comunicado.

Tipo: `text` · Nivel: `message`

Mensajes: Acuse técnico

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | 997 AK3/AK4; 824 TED |  |
| EDIFACT / EANCOM | APERAK ERC + FTX |  |
| GS1 XML | — |  |

### `x_extension` · Extensión del emisor

Campo de un emisor sin equivalente en el estándar. Se conserva y se transporta con el nombre x_<emisor>_<campo>.

Tipo: `text` · Nivel: `any`

Mensajes: los 17 mensajes

| Norma | Equivalencia | Claves |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> Si dos emisores lo usan, pasa a ser campo del estándar en la siguiente versión.
