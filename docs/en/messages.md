# Messages

_Generated from `w2w-standard.json`. Do not edit by hand._ [Back to the README](../../README.md)

## Item master (`item_master`)

**Sent by:** Depositor

Creation and changes of items: identification, description, base unit, temperature, shelf life, batch/expiry/serial control.

> The master is the basis for converting units and validating batches; without it quantities cannot be compared.

**Required:** `item_code_depositor`, `item_description`, `pack_base_uom`

**Recommended:** `item_gtin`, `pack_level`, `pack_qty_base_units`, `temp_regime`, `item_storage_temp_min_c`, `item_storage_temp_max_c`, `item_shelf_life_total_s`, `item_lot_controlled`, `item_expiry_controlled`

| Standard | Equivalents |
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

## Packaging & logistic units master (`packaging_master`)

**Sent by:** Depositor

Packaging hierarchy per item: units per case, cases per layer, layers per pallet, weights and dimensions of each level, pallet type.

> It may come inside the item master or separately.

**Required:** `item_code_depositor`, `pack_level`, `pack_qty_base_units`

**Recommended:** 

| Standard | Equivalents |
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

## Customer master (ship-to points) (`customer_master`)

**Sent by:** Depositor

Delivery points: code, name, address, contact, receiving hours.

> If the depositor sends no master, the full destination travels inside each order.

**Required:** `party_id`, `party_name`, `party_street`, `party_city`, `party_postal_code`, `party_country`

**Recommended:** 

| Standard | Equivalents |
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

## Supplier master (`supplier_master`)

**Sent by:** Depositor

Suppliers the warehouse will receive goods from.

**Required:** `party_id`, `party_name`

**Recommended:** 

| Standard | Equivalents |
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

## Other master table (`other_master`)

**Sent by:** Depositor

Auxiliary tables: carriers, order types, reasons, statuses.

> Modelled as code lists of the contract.

**Required:** 

**Recommended:** 

| Standard | Equivalents |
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

## Outbound order (`outbound_order`)

**Sent by:** Depositor

The depositor instructs the warehouse to pick and ship goods to a destination.

> X12 940 is specific to depositor→warehouse. In EDIFACT the role is given by the NAD segments (DE/GO/WH versus BY/SU).

**Required:** `doc_number`, `doc_purpose`, `ref_order_depositor`, `['party_id', 'party_street']`, `['date_ship_requested', 'date_delivery_requested']`, `line_number`, `['item_code_depositor', 'item_gtin']`, `qty_instructed`

**Recommended:** `ref_po_buyer`, `party_name`, `party_city`, `party_postal_code`, `party_country`, `line_requested_lot`, `line_min_shelf_life_s`, `temp_regime`, `transp_freight_payment`, `doc_note_delivery`

| Standard | Equivalents |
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

## Order change or cancellation (`order_change`)

**Sent by:** Depositor

Change or cancellation of an order already sent. Same message as the order with a different “document purpose”.

**Required:** `doc_purpose`, `ref_order_depositor`

**Recommended:** 

| Standard | Equivalents |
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

## Shipment (load & transport) (`shipment`)

**Sent by:** Depositor

Grouping of orders into a load, and instruction to the carrier.

> IFTMIN belongs here: it is an instruction to the carrier, not to the warehouse.

**Required:** `ref_load_id`, `ref_order_depositor`, `date_ship_requested`

**Recommended:** 

| Standard | Equivalents |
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

## Order status (`order_status`)

**Sent by:** Warehouse

Status of an order in the warehouse (received, being picked, picked, loaded, issue).

> Some operators use OSTRPT as an outbound confirmation.

**Required:** `ref_order_depositor`, `line_status`

**Recommended:** 

| Standard | Equivalents |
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

## Outbound confirmation (`outbound_confirmation`)

**Sent by:** Warehouse

The warehouse confirms what it actually shipped: lines, quantities, batches, product dates, SSCC, transport.

> A DESADV from the warehouse to the depositor is an outbound confirmation; the same DESADV from the depositor to the warehouse is an inbound notice.

**Required:** `ref_order_depositor`, `date_despatch_actual`, `['item_code_depositor', 'item_gtin']`, `qty_shipped`

**Recommended:** `line_ref_original`, `line_status`, `qty_instructed`, `qty_not_shipped`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `transp_vehicle_plate`, `ref_carrier_tracking`

| Standard | Equivalents |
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

## Inbound advance notice (`inbound_notice`)

**Sent by:** Depositor

The depositor (or its supplier) notifies the warehouse of goods that will arrive.

> The notice may be based on a shipment (ASN) or on an open purchase order: field inbound_type.

**Required:** `['doc_number', 'ref_shipment_id']`, `date_delivery_estimated`, `['item_code_depositor', 'item_gtin']`, `qty_announced`

**Recommended:** `ref_po_buyer`, `inbound_type`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `qty_lu_count`, `transp_vehicle_plate`

| Standard | Equivalents |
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

## Inbound confirmation (`inbound_confirmation`)

**Sent by:** Warehouse

The warehouse confirms what it received: accepted, damaged and rejected quantities, batches, SSCC, temperature.

> Same RECADV as buyer→seller; the role is given by the NAD segments.

**Required:** `['ref_order_depositor', 'ref_shipment_id', 'ref_despatch_advice']`, `date_goods_receipt`, `['item_code_depositor', 'item_gtin']`, `qty_received`

**Recommended:** `qty_received_accepted`, `qty_received_damaged`, `qty_received_rejected`, `receipt_condition`, `lot_number`, `date_expiry`, `date_best_before`, `lu_sscc`, `temp_measured_receipt_c`, `date_arrival_actual`

| Standard | Equivalents |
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

## Stock snapshot request (`stock_request`)

**Sent by:** Depositor

One-off request for a stock snapshot.

**Required:** `doc_issued_at`

**Recommended:** 

| Standard | Equivalents |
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

## Stock snapshot (`stock_snapshot`)

**Sent by:** Warehouse

Stock at a given moment, by item, batch, status and, if agreed, location.

**Required:** `date_stock_snapshot`, `['item_code_depositor', 'item_gtin']`, `qty_on_hand`

**Recommended:** `stock_status`, `lot_number`, `date_expiry`, `date_best_before`, `qty_available`, `qty_quarantine`, `qty_blocked_owner`, `qty_damaged_stock`

| Standard | Equivalents |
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

## Stock status change (`status_change`)

**Sent by:** Both

A quantity moves from one status to another without changing the total (hold, release, quality inspection).

> It may be sent by the depositor (as an order) or by the warehouse (as a notice).

**Required:** `date_movement`, `['item_code_depositor', 'item_gtin']`, `qty_status_changed`, `stock_status_from`, `stock_status_to`

**Recommended:** `lot_number`, `mov_reason`

| Standard | Equivalents |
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

## Inventory adjustment (`inventory_adjustment`)

**Sent by:** Warehouse

Change in total stock due to a count, breakage, destruction, found goods, error…

**Required:** `date_movement`, `['item_code_depositor', 'item_gtin']`, `qty_adjustment`, `mov_reason`

**Recommended:** `lot_number`, `stock_status`, `doc_number`, `mov_type`

| Standard | Equivalents |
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

## Technical acknowledgement (`ack`)

**Sent by:** Both

Syntax and application acknowledgement.

**Required:** `ref_previous_message`, `tech_ack_status`

**Recommended:** 

| Standard | Equivalents |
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
