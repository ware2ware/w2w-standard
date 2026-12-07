# Code lists

_Generated from `w2w-standard.json`. Do not edit by hand._ [Back to the README](../../README.md)

## w2w-doc-purpose

`w2w_doc_purpose` · Document purpose

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `original` | Original | 473 N; 353 00 | 1225 9 | ORIGINAL + ADD |
| `replace` | Full replacement | 353 05 | 1225 5 | CHANGE_BY_REFRESH |
| `change` | Change | 473 R, G, L; 353 04 | 1225 4 | CHANGE_BY_REFRESH |
| `cancel` | Cancel | 473 F; 353 01 | 1225 1 | DELETE |
| `delete` | Delete | 473 D; 353 03 | 1225 3 | DELETE |
| `confirmation` | Confirmation | 473 C; 353 06 | 1225 6 | — |
| `informational` | Information only | 473 A | — | — |
| `simulation` | Test / simulation | 473 X; ISA15 T | UNB 0035 = 1 | — |

## w2w-reporting-scope

`w2w_reporting_scope` · Confirmation scope

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `full_detail` | Full detail | 514 F | — | — |
| `exceptions_only` | Exceptions only | 514 X | — | — |
| `no_exceptions` | No exceptions | 514 N | — | — |

## w2w-party-role

`w2w_party_role` · Party role

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `depositor` | Depositor (the warehouse's customer) | N1*DE | NAD+DE (a menudo BY u OB por costumbre) | logisticServicesBuyer |
| `goods_owner` | Owner of the goods | — (suele ser N1*DE) | NAD+GO | inventoryOwner |
| `warehouse_operator` | Warehouse operator (3PL) | N1*WH | NAD+WH (warehouse keeper) | logisticServicesSeller |
| `ship_from` | Physical origin | N1*SF | NAD+SF; NAD+CZ (expedidor) | shipFrom |
| `ship_to` | Delivery destination | N1*ST | NAD+ST; NAD+DP (EANCOM); LOC+7 | shipTo |
| `consignee` | Consignee | N1*CN | NAD+CN | — |
| `ultimate_consignee` | Ultimate consignee | — | NAD+UC | ultimateConsignee |
| `buyer` | Buyer | N1*BY | NAD+BY | buyer |
| `supplier` | Supplier | N1*VN; N1*SU | NAD+SU | seller |
| `manufacturer` | Manufacturer | N1*MF | NAD+MF | manufacturer |
| `carrier` | Carrier | N1*CA; W27-02 / W66-10 (SCAC) | NAD+CA; TDT C040 | carrier |
| `freight_payer` | Freight payer | N1*BT + W66-01 | NAD (acordado) | freightPayer |

## w2w-id-scheme

`w2w_id_scheme` · Identification scheme

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `gln` | GLN (GS1) | 66 UL | 3055 9 | GLN |
| `gtin` | GTIN (GS1) | 235 UK, EN, UP | 7143 SRV, EN | GTIN |
| `sscc` | SSCC (GS1) | 88 GM, AA | 7405 BJ | SSCC |
| `duns` | DUNS | 66 1; 66 9 | 3055 16 | DUNS |
| `scac` | SCAC (US carriers) | 140 | — | — |
| `vat` | Tax id / VAT | acordado | RFF+VA | VAT |
| `depositor_assigned` | Assigned by the depositor | 66 91 o 92 según su papel; 235 VN, SK | 3055 91 o 92; 7143 SA | SUPPLIER_ASSIGNED |
| `warehouse_assigned` | Assigned by the warehouse | acordado | acordado | acordado |
| `buyer_assigned` | Assigned by the buyer | 66 92; 235 BP, IN | 3055 92; 7143 IN, BP | BUYER_ASSIGNED |
| `supplier_assigned` | Assigned by the supplier | 66 91; 235 VN | 3055 91; 7143 SA | SUPPLIER_ASSIGNED |
| `manufacturer_assigned` | Assigned by the manufacturer | 235 MG | 7143 MF | MANUFACTURER_ASSIGNED |
| `mutually_defined` | Mutually defined | ZZ | ZZZ | — |

## w2w-order-type

`w2w_order_type` · Outbound order type

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `sale` | Sale to customer | acordado | acordado | WAREHOUSE_SHIPMENT |
| `transfer` | Transfer between warehouses | acordado | acordado | — |
| `return_to_supplier` | Return to supplier | acordado | acordado | — |
| `sample` | Sample | acordado | acordado | — |
| `destruction` | Destruction | acordado | acordado | — |
| `replenishment` | Replenishment | acordado | acordado | — |
| `crossdock` | Cross-docking | acordado | acordado | — |
| `other` | Other |  |  |  |

## w2w-inbound-type

`w2w_inbound_type` · Inbound type

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `purchase_receipt` | Purchase from supplier | 514 F | — | — |
| `transfer_receipt` | Transfer between warehouses | 514 B (traspaso contable) | — | — |
| `customer_return` | Customer return | 514 C | — | returned (CBV) |
| `production_receipt` | Production receipt | 514 P | — | — |
| `other` | Other |  |  |  |

## w2w-line-status

`w2w_line_status` · Line status

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `shipped_complete` | Shipped complete | 368 CC | STS (acordado) | — |
| `shipped_partial_backorder` | Partial, rest backordered | 368 BP; PR | acordado | — |
| `shipped_partial_no_backorder` | Partial, rest cancelled | 368 CP | acordado | — |
| `cancelled` | Cancelled | 368 CU; IC | acordado | — |
| `substituted` | Substituted by another item | 368 IS; CS | acordado | — |
| `out_of_stock` | Out of stock | 368 DS; OR | acordado | — |
| `in_process` | Being picked | 368 IN | acordado | in_progress (CBV) |

## w2w-line-change-reason

`w2w_line_change_reason` · Line discrepancy reason

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `no_stock` | No stock | 892 (acordado) | 4295 (acordado) |  |
| `damaged` | Damaged |  |  |  |
| `short_life` | Insufficient shelf life |  |  |  |
| `quality_hold` | Quality hold |  |  |  |
| `customer_request` | Customer request |  |  |  |
| `in_other_shipment` | Ships / arrives in another shipment |  |  |  |
| `notice_error` | Error in the notice or order |  |  |  |
| `other` | Other |  |  |  |

## w2w-stock-status

`w2w_stock_status` · Stock status

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `available` | Available | 529 SA; 846 QTY 33 | 7491 1 | sellable_accessible |
| `quality_inspection` | Under quality inspection | 529 QI; 181 08/88 | — | non_sellable_quarantined |
| `quarantine` | Quarantine / on hold | 529 QU; 181 05/55; 844 01 | QTY 253 | non_sellable_quarantined |
| `blocked_owner` | Blocked by owner | — | QTY 254 | non_sellable_other |
| `damaged` | Damaged | 529 DM; 846 QTY 74 | 7491 2; QTY 124 | non_sellable_damaged |
| `expired` | Expired | 181 AX (obsolescencia) | — | non_sellable_expired |
| `recalled` | Recalled | 181 AW | — | non_sellable_recalled |
| `reserved` | Reserved | 846 QTY 27 | 7491 4; QTY 248 | — |
| `in_transit` | In transit | 529 IT | QTY 198 | in_transit |
| `bonded` | Bonded (customs warehouse) | 529 BO | 7491 3 | — |
| `returned_pending` | Returned, pending inspection | 181 CR | — | returned |
| `other` | Other |  |  | non_sellable_other |

## w2w-adjustment-reason

`w2w_adjustment_reason` · Movement reason

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `physical_count` | Physical count | 181 AA | 4499 4 (diferencia) | cycle_counting / stock_taking |
| `damaged_in_warehouse` | Damaged in warehouse | 181 AU | 4499 8 (defectos) | — |
| `damaged_in_transit` | Damaged in transit | 181 AV | — | — |
| `destroyed` | Destroyed | 181 07 | 4499 3 (desguazado) | destroying |
| `expired` | Expired | 181 AX | — | — |
| `found` | Goods found | 181 51 | — | — |
| `receipt_error` | Receipt error | 181 AY; 04 / 54 | — | — |
| `shipment_error` | Shipment error | 181 AR; 53 / 03 | — | — |
| `book_adjustment` | Book adjustment | 181 06 / 56 | — | — |
| `quality_hold` | Quality hold | 181 05; 08 | — | holding |
| `quality_release` | Quality release | 181 55; 88 | — | — |
| `ownership_change` | Change of owner | 181 AG | 4499 5 | — |
| `item_change` | Item change (re-identification) | 181 AE; AF | 4499 10 (conversión) | — |
| `sample` | Sample | 181 CS | — | sampling |
| `recall` | Recall | 181 AW | — | — |
| `customer_return` | Customer return | 181 CR | — | — |
| `reversal` | Reversal of a previous movement | — | 4499 7 | — |
| `other` | Other | 181 AH | — | — |

## w2w-receipt-condition

`w2w_receipt_condition` · Receipt condition

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `good` | Good condition | 412 07 | acordado |  |
| `damaged` | Damaged | 412 01 | acordado | non_sellable_damaged |
| `short` | Short | 412 02 | acordado |  |
| `over` | Over | 412 03 | acordado |  |
| `quality_problem` | Quality problem | 412 04 | acordado |  |
| `wrong_item` | Wrong item | 412 05 | acordado |  |
| `non_standard_packaging` | Non-standard packaging | 412 06 | acordado |  |
| `rejected` | Rejected | 412 08 | acordado |  |
| `on_hold` | On hold | 412 09 | acordado | non_sellable_quarantined |
| `scrapped` | Scrapped | 412 10 | acordado |  |
| `no_notice` | Received without notice | 412 13; 14 | acordado |  |

## w2w-damage-reason

`w2w_damage_reason` · Damage cause

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `case_crushed` | Case crushed | 853 CC |  |  |
| `temperature_exposure` | Temperature exposure | 853 TE |  |  |
| `wet_or_stained` | Wet or stained | 853 WC |  |  |
| `loading_damage` | Loading damage | 853 DL |  |  |
| `unloading_damage` | Improper unloading | 853 IU |  |  |
| `load_shift` | Load shift | 853 LS |  |  |
| `defective_pallet` | Defective pallet | 853 DP |  |  |
| `hidden_damage` | Concealed damage | 853 HD |  |  |
| `vehicle_impact` | Vehicle impact | 853 VI |  |  |
| `other` | Other | 853 NR |  |  |

## w2w-temp-regime

`w2w_temp_regime` · Temperature regime (indicative: min and max are binding)

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `ambient` | Ambient, uncontrolled | — | — |  |
| `controlled_ambient` | Controlled ambient (15–25 °C) |  |  |  |
| `chilled` | Chilled (0–4 °C or 2–8 °C) |  |  |  |
| `frozen` | Frozen (≤ −18 °C) |  |  |  |
| `deep_frozen` | Deep frozen (≤ −25 °C) |  |  |  |
| `other` | Other |  |  |  |

## w2w-transport-mode

`w2w_transport_mode` · Transport mode (X12 code 91 values to be checked against the partner's version)

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `road` | Road | 91 M (y otros de carretera) | 8067 3 |  |
| `sea` | Sea | 91 O | 8067 1 |  |
| `air` | Air | 91 A | 8067 4 |  |
| `rail` | Rail | 91 R | 8067 2 |  |
| `parcel` | Parcel | 91 U | 8067 5 (correo) o acordado |  |
| `customer_pickup` | Customer pickup | 91 H | acordado |  |
| `multimodal` | Multimodal | — | 8067 6 |  |

## w2w-freight-payment

`w2w_freight_payment` · Freight payment

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `prepaid` | Prepaid by shipper | 146 PP | 4215 PP | Prepaid |
| `collect` | Collect (consignee pays) | 146 CC | 4215 CC | Collect |
| `third_party` | Third party pays | 146 TP | 4215 TP | ThirdPartyToPay |

## w2w-pack-level

`w2w_pack_level` · Packaging level

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `base_unit` | Base / consumer unit | EA | — | BASE_UNIT_OR_EACH |
| `inner` | Inner pack | — | — | PACK_OR_INNER_PACK |
| `case` | Case | CA | — | CASE |
| `layer` | Layer | — | — | — |
| `pallet` | Pallet | PL | — | PALLET |

## w2w-pallet-type

`w2w_pallet_type` · Pallet type

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `eur_800x1200` | EUR pallet 800×1200 | acordado | 7065 acordado (Rec 21 PX) |  |
| `iso_1000x1200` | ISO / US pallet 1000×1200 | acordado | acordado |  |
| `half_600x800` | Half pallet 600×800 | acordado | acordado |  |
| `quarter_400x600` | Quarter pallet 400×600 | acordado | acordado |  |
| `carton` | Loose case | CT, CA | Rec 21 CT |  |
| `other` | Other |  |  |  |

## w2w-movement-type

`w2w_movement_type` · Movement type

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `receipt` | Receipt | 529 RC | 4499 1 | receiving |
| `shipment` | Shipment | — | 4499 2 | shipping |
| `adjustment` | Adjustment | 529 AD, AJ, PA | 4499 4 | — |
| `status_change` | Status change | 181 05/55, 08/88 | — | holding / inspecting |
| `internal_transfer` | Internal transfer (location change) | — | — | storing |
| `ownership_change` | Change of owner | 181 AG | 4499 5 | — |
| `item_change` | Item change (re-identification) | 181 AE | 4499 10 | — |
| `count` | Count | 514 O / S | — | cycle_counting |
| `return` | Return | 514 C | — | — |

## w2w-message

`w2w_message` · w2w messages

| Code | Name | X12 | EDIFACT | GS1 |
|---|---|---|---|---|
| `item_master` | Item master | 888 Item Maintenance; 832 Price/Sales Catalog | PRICAT; PRODAT | Item Data Notification; GDSN (catalogue) |
| `packaging_master` | Packaging & logistic units master | 888 / 832 (W20, W01-12 en documentos) | PRICAT (PAC, MEA, QTY) | GDSN (jerarquía de unidades comerciales) |
| `customer_master` | Customer master (ship-to points) | 816 Organizational Relationships | PARTIN | — (GLN / GEPIR) |
| `supplier_master` | Supplier master | 816 | PARTIN | — |
| `other_master` | Other master table | — | — | — |
| `outbound_order` | Outbound order | 940 Warehouse Shipping Order (grupo OW) | INSDES (instrucción de expedición); ORDERS si el almacén recibe el pedido del comprador; HANMOV si se piden servicios de manipulación | Warehousing Outbound Instruction (LIM: instrucción de salida) |
| `order_change` | Order change or cancellation | 940 con W05-01 = R (cambio), F (cancelar), D (borrar) | INSDES / ORDERS con BGM 1225 = 4, 5, 1, 3; ORDCHG | Outbound Instruction con documentActionCode CHANGE_BY_REFRESH / DELETE |
| `shipment` | Shipment (load & transport) | 204 Motor Carrier Load Tender; 753/754 (routing) | IFTMIN (instrucción de transporte); IFCSUM | Transport Instruction |
| `order_status` | Order status | 870 Order Status Report | OSTRPT; IFTSTA para estados de transporte | — |
| `outbound_confirmation` | Outbound confirmation | 945 Warehouse Shipping Advice (grupo SW); 856 si el almacén avisa al destinatario | DESADV almacén→depositante (u OSTRPT, según operador) | Warehousing Outbound Notification |
| `inbound_notice` | Inbound advance notice | 943 Warehouse Stock Transfer Shipment Advice (grupo AR); 856 ASN | DESADV proveedor/depositante→almacén | Warehousing Inbound Instruction (LIM: notificación de expedición = DESADV) |
| `inbound_confirmation` | Inbound confirmation | 944 Warehouse Stock Transfer Receipt Advice (grupo RE); 861 Receiving Advice | RECADV | Warehousing Inbound Notification (LIM: notificación de recepción = RECADV) |
| `stock_request` | Stock snapshot request | 846 con BIA-01 de consulta | — (sin mensaje propio; acordado) | Logistics Inventory Report Request |
| `stock_snapshot` | Stock snapshot | 846 Inventory Inquiry/Advice (grupo IB) | INVRPT (QTY 145 y calificadores de estado) | Logistics Inventory Report |
| `status_change` | Stock status change | 947 con W19-01 = 05/55 (retener/liberar), 08/88 (a/desde inspección) | INVRPT (cambio de INV/STS); HANMOV como instrucción | Warehousing Operations Instruction & Notification |
| `inventory_adjustment` | Inventory adjustment | 947 Warehouse Inventory Adjustment Advice (grupo AW) | INVRPT (INV 4501/4499 + QTY 156) | Logistics Inventory Report (eventos de inventario) |
| `ack` | Technical acknowledgement | 997 / 999 (sintaxis); 824 (aplicación) | CONTRL (sintaxis); APERAK (aplicación) | Application Receipt Acknowledgement |
