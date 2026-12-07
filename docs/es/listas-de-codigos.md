# Listas de códigos

_Generado a partir de `w2w-standard.json`. No se edita a mano._ [Volver al LEEME](../../LEEME.md)

## w2w-doc-purpose

`w2w_doc_purpose` · Propósito del documento

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `original` | Original | 473 N; 353 00 | 1225 9 | ORIGINAL + ADD |
| `replace` | Sustituye completo | 353 05 | 1225 5 | CHANGE_BY_REFRESH |
| `change` | Modifica | 473 R, G, L; 353 04 | 1225 4 | CHANGE_BY_REFRESH |
| `cancel` | Anula | 473 F; 353 01 | 1225 1 | DELETE |
| `delete` | Borra | 473 D; 353 03 | 1225 3 | DELETE |
| `confirmation` | Confirma | 473 C; 353 06 | 1225 6 | — |
| `informational` | Solo informativo | 473 A | — | — |
| `simulation` | Prueba / simulación | 473 X; ISA15 T | UNB 0035 = 1 | — |

## w2w-reporting-scope

`w2w_reporting_scope` · Alcance de la confirmación

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `full_detail` | Detalle completo | 514 F | — | — |
| `exceptions_only` | Solo excepciones | 514 X | — | — |
| `no_exceptions` | Sin excepciones | 514 N | — | — |

## w2w-party-role

`w2w_party_role` · Rol del interlocutor

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `depositor` | Depositante (cliente del almacén) | N1*DE | NAD+DE (a menudo BY u OB por costumbre) | logisticServicesBuyer |
| `goods_owner` | Propietario de la mercancía | — (suele ser N1*DE) | NAD+GO | inventoryOwner |
| `warehouse_operator` | Operador del almacén (3PL) | N1*WH | NAD+WH (warehouse keeper) | logisticServicesSeller |
| `ship_from` | Origen físico | N1*SF | NAD+SF; NAD+CZ (expedidor) | shipFrom |
| `ship_to` | Destino de entrega | N1*ST | NAD+ST; NAD+DP (EANCOM); LOC+7 | shipTo |
| `consignee` | Destinatario / consignatario | N1*CN | NAD+CN | — |
| `ultimate_consignee` | Destinatario final | — | NAD+UC | ultimateConsignee |
| `buyer` | Comprador | N1*BY | NAD+BY | buyer |
| `supplier` | Proveedor | N1*VN; N1*SU | NAD+SU | seller |
| `manufacturer` | Fabricante | N1*MF | NAD+MF | manufacturer |
| `carrier` | Transportista | N1*CA; W27-02 / W66-10 (SCAC) | NAD+CA; TDT C040 | carrier |
| `freight_payer` | Paga el transporte | N1*BT + W66-01 | NAD (acordado) | freightPayer |

## w2w-id-scheme

`w2w_id_scheme` · Esquema de identificación

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `gln` | GLN (GS1) | 66 UL | 3055 9 | GLN |
| `gtin` | GTIN (GS1) | 235 UK, EN, UP | 7143 SRV, EN | GTIN |
| `sscc` | SSCC (GS1) | 88 GM, AA | 7405 BJ | SSCC |
| `duns` | DUNS | 66 1; 66 9 | 3055 16 | DUNS |
| `scac` | SCAC (transportistas EE. UU.) | 140 | — | — |
| `vat` | NIF / VAT | acordado | RFF+VA | VAT |
| `depositor_assigned` | Asignado por el depositante | 66 91 o 92 según su papel; 235 VN, SK | 3055 91 o 92; 7143 SA | SUPPLIER_ASSIGNED |
| `warehouse_assigned` | Asignado por el almacén | acordado | acordado | acordado |
| `buyer_assigned` | Asignado por el comprador | 66 92; 235 BP, IN | 3055 92; 7143 IN, BP | BUYER_ASSIGNED |
| `supplier_assigned` | Asignado por el proveedor | 66 91; 235 VN | 3055 91; 7143 SA | SUPPLIER_ASSIGNED |
| `manufacturer_assigned` | Asignado por el fabricante | 235 MG | 7143 MF | MANUFACTURER_ASSIGNED |
| `mutually_defined` | Acordado entre las partes | ZZ | ZZZ | — |

## w2w-order-type

`w2w_order_type` · Tipo de orden de salida

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `sale` | Venta a cliente | acordado | acordado | WAREHOUSE_SHIPMENT |
| `transfer` | Traslado entre almacenes | acordado | acordado | — |
| `return_to_supplier` | Devolución a proveedor | acordado | acordado | — |
| `sample` | Muestra | acordado | acordado | — |
| `destruction` | Destrucción | acordado | acordado | — |
| `replenishment` | Reposición | acordado | acordado | — |
| `crossdock` | Cross-docking | acordado | acordado | — |
| `other` | Otro |  |  |  |

## w2w-inbound-type

`w2w_inbound_type` · Tipo de entrada

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `purchase_receipt` | Compra a proveedor | 514 F | — | — |
| `transfer_receipt` | Traslado entre almacenes | 514 B (traspaso contable) | — | — |
| `customer_return` | Devolución de cliente | 514 C | — | returned (CBV) |
| `production_receipt` | Entrada de producción | 514 P | — | — |
| `other` | Otra |  |  |  |

## w2w-line-status

`w2w_line_status` · Estado de la línea

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `shipped_complete` | Expedida completa | 368 CC | STS (acordado) | — |
| `shipped_partial_backorder` | Parcial, el resto queda pendiente | 368 BP; PR | acordado | — |
| `shipped_partial_no_backorder` | Parcial, el resto se anula | 368 CP | acordado | — |
| `cancelled` | Anulada | 368 CU; IC | acordado | — |
| `substituted` | Sustituida por otro artículo | 368 IS; CS | acordado | — |
| `out_of_stock` | Sin stock | 368 DS; OR | acordado | — |
| `in_process` | En preparación | 368 IN | acordado | in_progress (CBV) |

## w2w-line-change-reason

`w2w_line_change_reason` · Motivo de diferencia en la línea

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `no_stock` | Sin stock | 892 (acordado) | 4295 (acordado) |  |
| `damaged` | Dañado |  |  |  |
| `short_life` | Vida útil insuficiente |  |  |  |
| `quality_hold` | Retenido por calidad |  |  |  |
| `customer_request` | Petición del cliente |  |  |  |
| `in_other_shipment` | Sale / llega en otro envío |  |  |  |
| `notice_error` | Error en el aviso o en la orden |  |  |  |
| `other` | Otro |  |  |  |

## w2w-stock-status

`w2w_stock_status` · Estado del stock

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `available` | Disponible | 529 SA; 846 QTY 33 | 7491 1 | sellable_accessible |
| `quality_inspection` | En inspección de calidad | 529 QI; 181 08/88 | — | non_sellable_quarantined |
| `quarantine` | En cuarentena / retenido | 529 QU; 181 05/55; 844 01 | QTY 253 | non_sellable_quarantined |
| `blocked_owner` | Bloqueado por el propietario | — | QTY 254 | non_sellable_other |
| `damaged` | Dañado | 529 DM; 846 QTY 74 | 7491 2; QTY 124 | non_sellable_damaged |
| `expired` | Caducado | 181 AX (obsolescencia) | — | non_sellable_expired |
| `recalled` | Retirado (recall) | 181 AW | — | non_sellable_recalled |
| `reserved` | Reservado | 846 QTY 27 | 7491 4; QTY 248 | — |
| `in_transit` | En tránsito | 529 IT | QTY 198 | in_transit |
| `bonded` | En depósito aduanero | 529 BO | 7491 3 | — |
| `returned_pending` | Devuelto pendiente de revisar | 181 CR | — | returned |
| `other` | Otro |  |  | non_sellable_other |

## w2w-adjustment-reason

`w2w_adjustment_reason` · Motivo del movimiento

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `physical_count` | Recuento físico | 181 AA | 4499 4 (diferencia) | cycle_counting / stock_taking |
| `damaged_in_warehouse` | Dañado en el almacén | 181 AU | 4499 8 (defectos) | — |
| `damaged_in_transit` | Dañado en el transporte | 181 AV | — | — |
| `destroyed` | Destruido | 181 07 | 4499 3 (desguazado) | destroying |
| `expired` | Caducidad / obsolescencia | 181 AX | — | — |
| `found` | Mercancía encontrada | 181 51 | — | — |
| `receipt_error` | Error de recepción | 181 AY; 04 / 54 | — | — |
| `shipment_error` | Error de expedición | 181 AR; 53 / 03 | — | — |
| `book_adjustment` | Ajuste contable | 181 06 / 56 | — | — |
| `quality_hold` | Retención de calidad | 181 05; 08 | — | holding |
| `quality_release` | Liberación de calidad | 181 55; 88 | — | — |
| `ownership_change` | Cambio de propietario | 181 AG | 4499 5 | — |
| `item_change` | Cambio de artículo (reidentificación) | 181 AE; AF | 4499 10 (conversión) | — |
| `sample` | Muestras | 181 CS | — | sampling |
| `recall` | Retirada (recall) | 181 AW | — | — |
| `customer_return` | Devolución de cliente | 181 CR | — | — |
| `reversal` | Anulación de un movimiento anterior | — | 4499 7 | — |
| `other` | Otro | 181 AH | — | — |

## w2w-receipt-condition

`w2w_receipt_condition` · Estado de la recepción

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `good` | En buen estado | 412 07 | acordado |  |
| `damaged` | Dañado | 412 01 | acordado | non_sellable_damaged |
| `short` | Falta cantidad | 412 02 | acordado |  |
| `over` | Sobra cantidad | 412 03 | acordado |  |
| `quality_problem` | Problema de calidad | 412 04 | acordado |  |
| `wrong_item` | Artículo equivocado | 412 05 | acordado |  |
| `non_standard_packaging` | Embalaje no estándar | 412 06 | acordado |  |
| `rejected` | Rechazado | 412 08 | acordado |  |
| `on_hold` | Retenido | 412 09 | acordado | non_sellable_quarantined |
| `scrapped` | Desechado | 412 10 | acordado |  |
| `no_notice` | Recibido sin aviso | 412 13; 14 | acordado |  |

## w2w-damage-reason

`w2w_damage_reason` · Causa del daño

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `case_crushed` | Caja aplastada | 853 CC |  |  |
| `temperature_exposure` | Exposición a temperatura | 853 TE |  |  |
| `wet_or_stained` | Mojado o manchado | 853 WC |  |  |
| `loading_damage` | Daño en la carga | 853 DL |  |  |
| `unloading_damage` | Descarga inadecuada | 853 IU |  |  |
| `load_shift` | Carga desplazada | 853 LS |  |  |
| `defective_pallet` | Palé defectuoso | 853 DP |  |  |
| `hidden_damage` | Daño oculto | 853 HD |  |  |
| `vehicle_impact` | Impacto de vehículo | 853 VI |  |  |
| `other` | Otra | 853 NR |  |  |

## w2w-temp-regime

`w2w_temp_regime` · Régimen de temperatura (orientativo: lo normativo son mín. y máx.)

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `ambient` | Ambiente, sin control | — | — |  |
| `controlled_ambient` | Ambiente controlado (15–25 °C) |  |  |  |
| `chilled` | Refrigerado (0–4 °C o 2–8 °C) |  |  |  |
| `frozen` | Congelado (≤ −18 °C) |  |  |  |
| `deep_frozen` | Ultracongelado (≤ −25 °C) |  |  |  |
| `other` | Otro |  |  |  |

## w2w-transport-mode

`w2w_transport_mode` · Modo de transporte (códigos X12 91 a verificar en la versión del socio)

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `road` | Carretera | 91 M (y otros de carretera) | 8067 3 |  |
| `sea` | Marítimo | 91 O | 8067 1 |  |
| `air` | Aéreo | 91 A | 8067 4 |  |
| `rail` | Ferrocarril | 91 R | 8067 2 |  |
| `parcel` | Paquetería | 91 U | 8067 5 (correo) o acordado |  |
| `customer_pickup` | Recoge el cliente | 91 H | acordado |  |
| `multimodal` | Multimodal | — | 8067 6 |  |

## w2w-freight-payment

`w2w_freight_payment` · Pago del transporte

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `prepaid` | Pagado por el remitente | 146 PP | 4215 PP | Prepaid |
| `collect` | Debido (paga el destinatario) | 146 CC | 4215 CC | Collect |
| `third_party` | Paga un tercero | 146 TP | 4215 TP | ThirdPartyToPay |

## w2w-pack-level

`w2w_pack_level` · Nivel de embalaje

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `base_unit` | Unidad base / de consumo | EA | — | BASE_UNIT_OR_EACH |
| `inner` | Envase interior | — | — | PACK_OR_INNER_PACK |
| `case` | Caja | CA | — | CASE |
| `layer` | Capa | — | — | — |
| `pallet` | Palé | PL | — | PALLET |

## w2w-pallet-type

`w2w_pallet_type` · Tipo de palé

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `eur_800x1200` | Europalé 800×1200 | acordado | 7065 acordado (Rec 21 PX) |  |
| `iso_1000x1200` | Palé ISO / americano 1000×1200 | acordado | acordado |  |
| `half_600x800` | Medio palé 600×800 | acordado | acordado |  |
| `quarter_400x600` | Cuarto de palé 400×600 | acordado | acordado |  |
| `carton` | Bulto / caja suelta | CT, CA | Rec 21 CT |  |
| `other` | Otro |  |  |  |

## w2w-movement-type

`w2w_movement_type` · Tipo de movimiento

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `receipt` | Recepción | 529 RC | 4499 1 | receiving |
| `shipment` | Expedición | — | 4499 2 | shipping |
| `adjustment` | Ajuste | 529 AD, AJ, PA | 4499 4 | — |
| `status_change` | Cambio de estado | 181 05/55, 08/88 | — | holding / inspecting |
| `internal_transfer` | Traspaso interno (cambio de ubicación) | — | — | storing |
| `ownership_change` | Cambio de propietario | 181 AG | 4499 5 | — |
| `item_change` | Cambio de artículo | 181 AE | 4499 10 | — |
| `count` | Recuento | 514 O / S | — | cycle_counting |
| `return` | Devolución | 514 C | — | — |

## w2w-message

`w2w_message` · Mensajes w2w

| Código | Nombre | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `item_master` | Maestro de artículos | 888 Item Maintenance; 832 Price/Sales Catalog | PRICAT; PRODAT | Item Data Notification; GDSN (catalogue) |
| `packaging_master` | Maestro de embalajes y unidades logísticas | 888 / 832 (W20, W01-12 en documentos) | PRICAT (PAC, MEA, QTY) | GDSN (jerarquía de unidades comerciales) |
| `customer_master` | Maestro de clientes (destinos) | 816 Organizational Relationships | PARTIN | — (GLN / GEPIR) |
| `supplier_master` | Maestro de proveedores | 816 | PARTIN | — |
| `other_master` | Otro maestro (tipos, transportistas…) | — | — | — |
| `outbound_order` | Orden de salida | 940 Warehouse Shipping Order (grupo OW) | INSDES (instrucción de expedición); ORDERS si el almacén recibe el pedido del comprador; HANMOV si se piden servicios de manipulación | Warehousing Outbound Instruction (LIM: instrucción de salida) |
| `order_change` | Modificación o cancelación de orden | 940 con W05-01 = R (cambio), F (cancelar), D (borrar) | INSDES / ORDERS con BGM 1225 = 4, 5, 1, 3; ORDCHG | Outbound Instruction con documentActionCode CHANGE_BY_REFRESH / DELETE |
| `shipment` | Expedición (carga y transporte) | 204 Motor Carrier Load Tender; 753/754 (routing) | IFTMIN (instrucción de transporte); IFCSUM | Transport Instruction |
| `order_status` | Estado del pedido | 870 Order Status Report | OSTRPT; IFTSTA para estados de transporte | — |
| `outbound_confirmation` | Confirmación de salida | 945 Warehouse Shipping Advice (grupo SW); 856 si el almacén avisa al destinatario | DESADV almacén→depositante (u OSTRPT, según operador) | Warehousing Outbound Notification |
| `inbound_notice` | Aviso de entrada | 943 Warehouse Stock Transfer Shipment Advice (grupo AR); 856 ASN | DESADV proveedor/depositante→almacén | Warehousing Inbound Instruction (LIM: notificación de expedición = DESADV) |
| `inbound_confirmation` | Confirmación de entrada | 944 Warehouse Stock Transfer Receipt Advice (grupo RE); 861 Receiving Advice | RECADV | Warehousing Inbound Notification (LIM: notificación de recepción = RECADV) |
| `stock_request` | Solicitud de foto de stock | 846 con BIA-01 de consulta | — (sin mensaje propio; acordado) | Logistics Inventory Report Request |
| `stock_snapshot` | Foto de stock | 846 Inventory Inquiry/Advice (grupo IB) | INVRPT (QTY 145 y calificadores de estado) | Logistics Inventory Report |
| `status_change` | Cambio de estado (bloqueo / desbloqueo) | 947 con W19-01 = 05/55 (retener/liberar), 08/88 (a/desde inspección) | INVRPT (cambio de INV/STS); HANMOV como instrucción | Warehousing Operations Instruction & Notification |
| `inventory_adjustment` | Ajuste de inventario (+/−) | 947 Warehouse Inventory Adjustment Advice (grupo AW) | INVRPT (INV 4501/4499 + QTY 156) | Logistics Inventory Report (eventos de inventario) |
| `ack` | Acuse técnico | 997 / 999 (sintaxis); 824 (aplicación) | CONTRL (sintaxis); APERAK (aplicación) | Application Receipt Acknowledgement |
