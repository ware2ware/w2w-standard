# Trampas frecuentes al mapear mensajes de almacén

_Generado a partir de `w2w-standard.json`. No se edita a mano._ [Volver al LEEME](../../LEEME.md)

## EDIFACT no distingue la relación

_Mensaje_

DESADV, RECADV e INSDES tienen la misma estructura entre comprador y vendedor que entre fabricante y 3PL. El mensaje w2w se decide por la dirección y por los NAD (DE, GO, WH frente a BY, SU).

## NAD+BY usado como depositante

_Interlocutores_

Muchos 3PL reciben al depositante como NAD+BY u OB. Choca con el comprador de la mercancía; el contrato fija qué rol es.

## «Warehouse Lot Number» de X12

_Lote_

El elemento 451 lo asigna el almacén y admite 12 caracteres, pero se usa a menudo para el lote del fabricante (que en GS1 admite 20).

## Fecha del documento que no lo es

_Fechas_

X12 W06-03 es la fecha real de salida y W17-02 la de recepción; UNB S004 es la fecha del intercambio.

## UPC de caja de 12 dígitos

_Artículo_

W01-03, W12-06, W07-03 solo admiten UPC de 12 dígitos; un EAN-13 o GTIN-14 va en el par calificador/ID (EN, UK).

## Un elemento, dos campos

_Embalaje_

X12 W01-12 «Pallet Block and Tiers»: 3 dígitos de cajas por capa + 3 de capas por palé.

## El 514 de X12 mezcla dos cosas

_Documento_

F/X/N es alcance; C/P/B/O/S es tipo de transacción.

## Signo implícito en el 947

_Movimientos_

W19-02 no tiene signo: lo da el motivo (06 resta, 56 suma; 05 retiene, 55 libera).

## Stock y movimientos en el mismo INVRPT

_Movimientos_

QTY+145 es existencia; QTY+156 es movimiento con INV 4501 (dirección). En w2w son dos mensajes.

## Caducidad frente a consumo preferente

_Fechas de producto_

DTM+36 / AI 17 frente a DTM+361 / AI 15. X12 no tiene calificador propio para consumo preferente.

## Llegada frente a recepción

_Fechas_

DTM+178 llegada real, DTM+50 recepción registrada, G62*19 fin de descarga, DTM+132 llegada estimada.

## Pedida frente a instruida

_Cantidades_

QTY+21 es la del pedido del comprador; QTY+113 la que se ordena expedir.

## Unidades de X12 frente a Rec 20

_Unidades_

EA/CA/PL/KG/LB de X12 (355) frente a C62/H87, XCS, XPX, KGM, LBR de Rec 20. Temperatura FA/CE.

## Código de artículo sin dueño

_Artículo_

El mismo artículo tiene código del depositante, del almacén y del comprador. Sin esquema no se puede emparejar.

## Sin zona horaria

_Fechas_

G62 de X12 y DTM de EDIFACT (formatos 102/203) no llevan zona: se aplica la del almacén.

## Punto de entrega duplicado

_Interlocutores_

EANCOM prefiere NAD+DP; otros mandan NAD+ST o LOC+7. Los tres son ship_to.
