# Mensajes

_Generado a partir de `w2w-standard.json`. No se edita a mano._ [Volver al LEEME](../../LEEME.md)

## Maestro de artículos (`item_master`)

**Lo envía:** Depositante

Alta y cambios de artículos: identificación, descripción, unidad base, temperatura, vida útil, control de lote/caducidad/serie.

> El maestro es la base para convertir unidades y validar lotes; sin él no se pueden comparar cantidades.

**Obligatorios:** `item_code_depositor`, `item_description`, `pack_base_uom`

**Recomendados:** `item_gtin`, `pack_level`, `pack_qty_base_units`, `temp_regime`, `item_storage_temp_min_c`, `item_storage_temp_max_c`, `item_shelf_life_total_s`, `item_lot_controlled`, `item_expiry_controlled`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 888 Item Maintenance; 832 Price/Sales Catalog |
| EDIFACT / EANCOM | PRICAT; PRODAT |
| GS1 XML | Item Data Notification; GDSN (catalogue) |
| TRADACOMS | PROINF (Product Information) |
| Odette | PRODAT (OM26) |
| VDA | — |
| SAP EWM | MATMAS |
| Oracle WMS Cloud | item, item_barcode, item_facility |
| Dynamics 365 | Released products (data entities) |

## Maestro de embalajes y unidades logísticas (`packaging_master`)

**Lo envía:** Depositante

Jerarquía de embalaje por artículo: unidades por caja, cajas por capa, capas por palé, pesos y medidas de cada nivel, tipo de palé.

> Puede venir dentro del maestro de artículos o aparte.

**Obligatorios:** `item_code_depositor`, `pack_level`, `pack_qty_base_units`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 888 / 832 (W20, W01-12 en documentos) |
| EDIFACT / EANCOM | PRICAT (PAC, MEA, QTY) |
| GS1 XML | GDSN (jerarquía de unidades comerciales) |
| TRADACOMS | PROINF |
| Odette | PRODAT |
| VDA | — |
| SAP EWM | MATMAS (unidades alternativas) |
| Oracle WMS Cloud | item_prepack |
| Dynamics 365 | Unidades por artículo |

## Maestro de clientes (destinos) (`customer_master`)

**Lo envía:** Depositante

Puntos de entrega: código, nombre, dirección, contacto, horario de recepción.

> Si el depositante no manda maestro, el destino viaja completo dentro de cada orden.

**Obligatorios:** `party_id`, `party_name`, `party_street`, `party_city`, `party_postal_code`, `party_country`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 816 Organizational Relationships |
| EDIFACT / EANCOM | PARTIN |
| GS1 XML | — (GLN / GEPIR) |
| TRADACOMS | CUSINF (Customer Information) |
| Odette | — |
| VDA | — |
| SAP EWM | DEBMAS |
| Oracle WMS Cloud | store, site |
| Dynamics 365 | Clientes |

## Maestro de proveedores (`supplier_master`)

**Lo envía:** Depositante

Proveedores de los que el almacén recibirá mercancía.

**Obligatorios:** `party_id`, `party_name`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 816 |
| EDIFACT / EANCOM | PARTIN |
| GS1 XML | — |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | CREMAS |
| Oracle WMS Cloud | vendor |
| Dynamics 365 | Proveedores |

## Otro maestro (tipos, transportistas…) (`other_master`)

**Lo envía:** Depositante

Tablas auxiliares: transportistas, tipos de pedido, motivos, estados.

> Se modela como lista de códigos del contrato.

**Obligatorios:** 

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | — |
| EDIFACT / EANCOM | — |
| GS1 XML | — |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | — |
| Oracle WMS Cloud | — |
| Dynamics 365 | — |

## Orden de salida (`outbound_order`)

**Lo envía:** Depositante

El depositante ordena al almacén preparar y expedir mercancía a un destino.

> X12 940 es específico depositante→almacén. En EDIFACT el rol lo dicen los NAD (DE/GO/WH frente a BY/SU).

**Obligatorios:** `doc_number`, `doc_purpose`, `ref_order_depositor`, `['party_id', 'party_street']`, `['date_ship_requested', 'date_delivery_requested']`, `line_number`, `['item_code_depositor', 'item_gtin']`, `qty_instructed`

**Recomendados:** `ref_po_buyer`, `party_name`, `party_city`, `party_postal_code`, `party_country`, `line_requested_lot`, `line_min_shelf_life_s`, `temp_regime`, `transp_freight_payment`, `doc_note_delivery`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 940 Warehouse Shipping Order (grupo OW) |
| EDIFACT / EANCOM | INSDES (instrucción de expedición); ORDERS si el almacén recibe el pedido del comprador; HANMOV si se piden servicios de manipulación |
| GS1 XML | Warehousing Outbound Instruction (LIM: instrucción de salida) |
| TRADACOMS | PICKER (Picking Instructions) |
| Odette | — (DELINS y CALDEL son programas de entrega cliente→proveedor, no órdenes a un almacén) |
| VDA | — |
| SAP EWM | SHP_OBDLV_SAVE_REPLICA |
| Oracle WMS Cloud | order |
| Dynamics 365 | Outbound shipment order message |

## Modificación o cancelación de orden (`order_change`)

**Lo envía:** Depositante

Cambio o anulación de una orden ya enviada. Mismo mensaje que la orden con otro «propósito del documento».

**Obligatorios:** `doc_purpose`, `ref_order_depositor`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 940 con W05-01 = R (cambio), F (cancelar), D (borrar) |
| EDIFACT / EANCOM | INSDES / ORDERS con BGM 1225 = 4, 5, 1, 3; ORDCHG |
| GS1 XML | Outbound Instruction con documentActionCode CHANGE_BY_REFRESH / DELETE |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | SHP_OBDLV_SAVE_REPLICA (nueva versión) |
| Oracle WMS Cloud | order (action code) |
| Dynamics 365 | Mensaje de orden actualizado |

## Expedición (carga y transporte) (`shipment`)

**Lo envía:** Depositante

Agrupación de órdenes en una carga e instrucción al transportista.

> Aquí va IFTMIN: es una instrucción al transportista, no al almacén.

**Obligatorios:** `ref_load_id`, `ref_order_depositor`, `date_ship_requested`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 204 Motor Carrier Load Tender; 753/754 (routing) |
| EDIFACT / EANCOM | IFTMIN (instrucción de transporte); IFCSUM |
| GS1 XML | Transport Instruction |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | — |
| Oracle WMS Cloud | planned_ob_load, outbound_load |
| Dynamics 365 | Cargas |

## Estado del pedido (`order_status`)

**Lo envía:** Almacén

Situación de una orden en el almacén (recibida, en preparación, preparada, cargada, incidencia).

> Algunos operadores usan OSTRPT como confirmación de salida.

**Obligatorios:** `ref_order_depositor`, `line_status`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 870 Order Status Report |
| EDIFACT / EANCOM | OSTRPT; IFTSTA para estados de transporte |
| GS1 XML | — |
| TRADACOMS | — |
| Odette | IFTSTA (OM41) |
| VDA | — |
| SAP EWM | — |
| Oracle WMS Cloud | — |
| Dynamics 365 | Business events |

## Confirmación de salida (`outbound_confirmation`)

**Lo envía:** Almacén

El almacén confirma qué ha expedido realmente: líneas, cantidades, lotes, fechas de producto, SSCC, transporte.

> Un DESADV del almacén al depositante es confirmación de salida; el mismo DESADV del depositante al almacén es aviso de entrada.

**Obligatorios:** `ref_order_depositor`, `date_despatch_actual`, `['item_code_depositor', 'item_gtin']`, `qty_shipped`

**Recomendados:** `line_ref_original`, `line_status`, `qty_instructed`, `qty_not_shipped`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `transp_vehicle_plate`, `ref_carrier_tracking`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 945 Warehouse Shipping Advice (grupo SW); 856 si el almacén avisa al destinatario |
| EDIFACT / EANCOM | DESADV almacén→depositante (u OSTRPT, según operador) |
| GS1 XML | Warehousing Outbound Notification |
| TRADACOMS | UCNDET (Uplift Confirmation) — exact usage to be confirmed |
| Odette | AVIEXP / DESADV (contexto proveedor→cliente) |
| VDA | VDA 4913 / 4987 (contexto proveedor→cliente) |
| SAP EWM | SHP_OBDLV_CONFIRM_DECENTRAL |
| Oracle WMS Cloud | salida de confirmación de expedición |
| Dynamics 365 | Shipment packing slip |

## Aviso de entrada (`inbound_notice`)

**Lo envía:** Depositante

El depositante (o su proveedor) avisa al almacén de mercancía que va a llegar.

> El aviso puede basarse en un envío (ASN) o en un pedido de compra pendiente: campo inbound_type.

**Obligatorios:** `['doc_number', 'ref_shipment_id']`, `date_delivery_estimated`, `['item_code_depositor', 'item_gtin']`, `qty_announced`

**Recomendados:** `ref_po_buyer`, `inbound_type`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `qty_lu_count`, `transp_vehicle_plate`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 943 Warehouse Stock Transfer Shipment Advice (grupo AR); 856 ASN |
| EDIFACT / EANCOM | DESADV proveedor/depositante→almacén |
| GS1 XML | Warehousing Inbound Instruction (LIM: notificación de expedición = DESADV) |
| TRADACOMS | DELIVR (Delivery Notification) |
| Odette | AVIEXP / DESADV (JM03) |
| VDA | VDA 4913 / 4987 |
| SAP EWM | SHP_IBDLV_SAVE_REPLICA |
| Oracle WMS Cloud | ib_shipment (o purchase_order) |
| Dynamics 365 | Inbound shipment order / importación de ASN |

## Confirmación de entrada (`inbound_confirmation`)

**Lo envía:** Almacén

El almacén confirma lo recibido: cantidades aceptadas, dañadas, rechazadas, lotes, SSCC, temperatura.

> Mismo RECADV que comprador→vendedor; el rol lo dan los NAD.

**Obligatorios:** `['ref_order_depositor', 'ref_shipment_id', 'ref_despatch_advice']`, `date_goods_receipt`, `['item_code_depositor', 'item_gtin']`, `qty_received`

**Recomendados:** `qty_received_accepted`, `qty_received_damaged`, `qty_received_rejected`, `receipt_condition`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `temp_measured_receipt_c`, `date_arrival_actual`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 944 Warehouse Stock Transfer Receipt Advice (grupo RE); 861 Receiving Advice |
| EDIFACT / EANCOM | RECADV |
| GS1 XML | Warehousing Inbound Notification (LIM: notificación de recepción = RECADV) |
| TRADACOMS | DLCDET (Delivery Confirmation) |
| Odette | RECADV (JM05) |
| VDA | — (VDA 4947 es solo para envases) |
| SAP EWM | SHP_IBDLV_CONFIRM_DECENTRAL |
| Oracle WMS Cloud | salida de verificación de recepción |
| Dynamics 365 | Shipment receipts |

## Solicitud de foto de stock (`stock_request`)

**Lo envía:** Depositante

Petición puntual de foto de stock.

**Obligatorios:** `doc_issued_at`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 846 con BIA-01 de consulta |
| EDIFACT / EANCOM | — (sin mensaje propio; acordado) |
| GS1 XML | Logistics Inventory Report Request |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | — |
| Oracle WMS Cloud | — |
| Dynamics 365 | — |

## Foto de stock (`stock_snapshot`)

**Lo envía:** Almacén

Existencias en un momento dado, por artículo, lote, estado y, si se acuerda, ubicación.

**Obligatorios:** `date_stock_snapshot`, `['item_code_depositor', 'item_gtin']`, `qty_on_hand`

**Recomendados:** `stock_status`, `lot_number`, `date_expiry`, `date_best_before`, `qty_available`, `qty_quarantine`, `qty_blocked_owner`, `qty_damaged_stock`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 846 Inventory Inquiry/Advice (grupo IB) |
| EDIFACT / EANCOM | INVRPT (QTY 145 y calificadores de estado) |
| GS1 XML | Logistics Inventory Report |
| TRADACOMS | SNPSTS (Stock Snapshot) |
| Odette | INVRPT (JM08) |
| VDA | — |
| SAP EWM | — |
| Oracle WMS Cloud | salida de inventario |
| Dynamics 365 | WarehouseInventoryOnhandReports |

## Cambio de estado (bloqueo / desbloqueo) (`status_change`)

**Lo envía:** Ambos

Paso de una cantidad de un estado a otro sin que cambie el total (retener, liberar, inspección de calidad).

> Puede enviarlo el depositante (orden) o el almacén (aviso).

**Obligatorios:** `date_movement`, `['item_code_depositor', 'item_gtin']`, `qty_status_changed`, `stock_status_from`, `stock_status_to`

**Recomendados:** `lot_number`, `mov_reason`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 947 con W19-01 = 05/55 (retener/liberar), 08/88 (a/desde inspección) |
| EDIFACT / EANCOM | INVRPT (cambio de INV/STS); HANMOV como instrucción |
| GS1 XML | Warehousing Operations Instruction & Notification |
| TRADACOMS | — |
| Odette | — |
| VDA | — |
| SAP EWM | MBGMCR (cambio de estado de stock) |
| Oracle WMS Cloud | salida de historial de inventario |
| Dynamics 365 | WHSInventoryUpdateLog |

## Ajuste de inventario (+/−) (`inventory_adjustment`)

**Lo envía:** Almacén

Variación del total de stock por recuento, rotura, destrucción, hallazgo, error…

**Obligatorios:** `date_movement`, `['item_code_depositor', 'item_gtin']`, `qty_adjustment`, `mov_reason`

**Recomendados:** `lot_number`, `stock_status`, `doc_number`, `mov_type`

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 947 Warehouse Inventory Adjustment Advice (grupo AW) |
| EDIFACT / EANCOM | INVRPT (INV 4501/4499 + QTY 156) |
| GS1 XML | Logistics Inventory Report (eventos de inventario) |
| TRADACOMS | SADDET (Stock Adjustment) |
| Odette | — |
| VDA | — |
| SAP EWM | MBGMCR |
| Oracle WMS Cloud | salida de historial de inventario |
| Dynamics 365 | WarehouseInventoryUpdateLogs |

## Acuse técnico (`ack`)

**Lo envía:** Ambos

Acuse de sintaxis y de aplicación.

**Obligatorios:** `ref_previous_message`, `tech_ack_status`

**Recomendados:** 

| Norma | Equivalencias |
|---|---|
| ANSI X12 | 997 / 999 (sintaxis); 824 (aplicación) |
| EDIFACT / EANCOM | CONTRL (sintaxis); APERAK (aplicación) |
| GS1 XML | Application Receipt Acknowledgement |
| TRADACOMS | — |
| Odette | APERAK (OM44) |
| VDA | — |
| SAP EWM | ALEAUD / STATUS |
| Oracle WMS Cloud | — |
| Dynamics 365 | — |
