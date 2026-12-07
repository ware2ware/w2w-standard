# Fields

_Generated from `w2w-standard.json`. Do not edit by hand._ [Back to the README](../../README.md)

_Mapping comments are in Spanish in this version; the keys are language-neutral._

## Message & envelope

### `msg_id` · Message control id

Technical control number that identifies the interchange, the group or the message; used for acknowledgements and to detect duplicates.

Type: `identifier` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA13 (intercambio), GS06 (grupo), ST02 (transacción); SE-02, GE-02 e IEA-02 lo repiten al cerrar | `ISA:13`, `GS:6`, `ST:2`, `SE:2`, `GE:2`, `IEA:2` |
| EDIFACT / EANCOM | UNB 0020 (intercambio), UNH 0062 (mensaje); UNT y UNZ lo repiten al cerrar | `UNB:5.1`, `UNH:1.1`, `UNT:2.1`, `UNZ:2.1` |
| GS1 XML | SBDH DocumentIdentification/InstanceIdentifier |  |

> It is not the business document number (that is doc_number).

### `msg_type` · w2w message type

Which w2w message this is (outbound order, inbound confirmation…), decided by the event and the roles.

Type: `code` · Level: `message` · Code list: [`w2w_message`](codelists.md#w2w-message)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ST01 (+ GS01: OW=940, SW=945, AR=943, RE=944, AW=947, IB=846) | `ST:1` |
| EDIFACT / EANCOM | UNH S009 0065 (tipo) y BGM 1001 (nombre del documento) — el rol lo dan los NAD | `UNH:2.1`, `BGM:1.1` |
| GS1 XML | SBDH DocumentIdentification/Type |  |

> The same EDIFACT type (DESADV, RECADV) can be two different w2w messages depending on who sends it.

### `msg_created_at` · Interchange timestamp

Moment the envelope or file was generated. Not the business document date.

Type: `datetime` · Level: `message` · Canonical unit: ISO 8601

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA09+ISA10; GS04+GS05 | `ISA:9`, `ISA:10`, `GS:4`, `GS:5` |
| EDIFACT / EANCOM | UNB S004 (0017 fecha, 0019 hora) | `UNB:4.1`, `UNB:4.2` |
| GS1 XML | SBDH CreationDateAndTime |  |

> A common mistake is to read UNB:4.1 as the document date: it is the interchange date.

### `msg_sender_id` · Technical sender id

Identifier of the mailbox or system that sends (not necessarily the company on the document).

Type: `identifier` · Level: `message` · Code list: [`w2w_id_scheme`](codelists.md#w2w-id-scheme)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA06 (calificador ISA05); GS02 | `ISA:6`, `GS:2` |
| EDIFACT / EANCOM | UNB S002 0004 (calificador 0007) | `UNB:2.1` |
| GS1 XML | SBDH Sender/Identifier (GLN) |  |

### `msg_receiver_id` · Technical receiver id

Identifier of the mailbox or system that receives.

Type: `identifier` · Level: `message` · Code list: [`w2w_id_scheme`](codelists.md#w2w-id-scheme)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA08 (calificador ISA07); GS03 | `ISA:8`, `GS:3` |
| EDIFACT / EANCOM | UNB S003 0010 (calificador 0007) | `UNB:3.1` |
| GS1 XML | SBDH Receiver/Identifier (GLN) |  |

### `msg_test_indicator` · Test indicator

True if the message is a test and must not affect real stock or orders.

Type: `boolean` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA15 (T prueba / P producción) | `ISA:15` |
| EDIFACT / EANCOM | UNB 0035 (1 = prueba) | `UNB:11.1` |
| GS1 XML | — |  |

### `msg_syntax_version` · Source syntax version

Standard and version of the source message (e.g. X12 004010, EDIFACT D96A EAN008).

Type: `text` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA12; GS08 | `ISA:12`, `GS:8` |
| EDIFACT / EANCOM | UNH S009 0052/0054/0051/0057 | `UNH:2.2`, `UNH:2.3`, `UNH:2.5` |
| GS1 XML | SBDH TypeVersion |  |

### `msg_ack_requested` · Acknowledgement requested

The sender requests a technical acknowledgement.

Type: `boolean` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | ISA14 | `ISA:14` |
| EDIFACT / EANCOM | UNB 0031 | `UNB:9.1` |
| GS1 XML | — |  |

## Document

### `doc_number` · Document number

Identifier the sender gives to this business document (this order, this notice, this confirmation, this report).

Type: `identifier` · Level: `document`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 940 W05-02; 943 W06-04 (el identificador del envío hace de número del aviso); 944 W17-03; 945 sin número propio (W06-04 es el envío); 947 W15-02 (almacén) o W15-03 (depositante); 846 BIA03 | `W15:2`, `BIA:3` |
| EDIFACT / EANCOM | BGM C106 1004 | `BGM:2.1` |
| GS1 XML | …Identification/entityIdentification del mensaje |  |

> In the outbound order it equals ref_order_depositor: they are two fields because they mean different things in response messages.

### `doc_issued_at` · Document issue date

Date and time the sender created the business document.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 BIA04+BIA05; en 940/945/943/944 no hay campo propio (GS04/GS05 como sustituto) |  |
| EDIFACT / EANCOM | DTM+137 | `DTM+137:1.2` |
| GS1 XML | creationDateTime |  |

> X12 W06-03 is not the document date: it is the actual despatch date.

### `doc_purpose` · Document purpose

Whether the document is an original or replaces, changes, cancels or confirms another one.

Type: `code` · Level: `document` · Code list: [`w2w_doc_purpose`](codelists.md#w2w-doc-purpose)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 940 W05-01 (473); 947 W15-04 y 846 BIA01 (353) | `W05:1`, `W15:4`, `BIA:1` |
| EDIFACT / EANCOM | BGM 1225 | `BGM:3.1` |
| GS1 XML | documentStatusCode + documentActionCode (ADD, CHANGE_BY_REFRESH, DELETE) |  |

> A common mistake is to read W05-01 as “order status”: it is the purpose (original, change, cancellation).

### `doc_reporting_scope` · Reporting scope

Whether the confirmation details everything, only exceptions, or states there are no exceptions.

Type: `code` · Level: `document` · Code list: [`w2w_reporting_scope`](codelists.md#w2w-reporting-scope)

Messages: Outbound confirmation, Inbound confirmation, Inbound advance notice

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W06-01, W17-01 (514: F, X, N) | `W06:1`, `W17:1` |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> X12 element 514 mixes scope and transaction type (C return, P production…): it is split between this field and inbound_type.

### `doc_currency` · Currency

Currency of the amounts in the document.

Type: `code` · Level: `document` · Canonical unit: ISO 4217

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | CUR02 (846) | `CUR:2` |
| EDIFACT / EANCOM | CUX C504 6345 | `CUX:1.2` |
| GS1 XML | currencyCode |  |

### `doc_note_general` · General note

Free text with no specific addressee.

Type: `text` · Level: `document`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | NTE (NTE01 GEN) | `NTE:2` |
| EDIFACT / EANCOM | FTX+AAI | `FTX+AAI:4.1` |
| GS1 XML | note |  |

> Free text: w2w carries it but does not interpret it for operations.

### `doc_note_delivery` · Delivery instructions

Instructions for the carrier or consignee (booking required, dock, call ahead…).

Type: `text` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | NTE con NTE01 = DEL (según acuerdo) |  |
| EDIFACT / EANCOM | FTX+DEL | `FTX+DEL:4.1` |
| GS1 XML | deliveryInstructions |  |

### `doc_note_warehouse` · Warehouse instructions

Picking, labelling or packing instructions for the warehouse.

Type: `text` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | NTE con NTE01 = WHI (según acuerdo) |  |
| EDIFACT / EANCOM | FTX con calificador acordado |  |
| GS1 XML | handlingInstructions |  |

### `inbound_type` · Inbound type

Origin of the receipt: purchase from a supplier, transfer between warehouses, customer return, production or other.

Type: `code` · Level: `document` · Code list: [`w2w_inbound_type`](codelists.md#w2w-inbound-type)

Messages: Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W17-01 / W06-01 (514: C devolución, P producción, B traspaso contable) |  |
| EDIFACT / EANCOM | BGM 1001 + acuerdo |  |
| GS1 XML | inboundType (acordado) |  |

### `order_type` · Outbound order type

Nature of the outbound: sale, transfer, return to supplier, sample, destruction, replenishment, cross-docking.

Type: `code` · Level: `document` · Code list: [`w2w_order_type`](codelists.md#w2w-order-type)

Messages: Outbound order, Order change or cancellation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W05-06 (640) / W05-08 (92), según acuerdo | `W05:6`, `W05:8` |
| EDIFACT / EANCOM | BGM 1001 + acuerdo |  |
| GS1 XML | despatchTypeCode (p. ej. WAREHOUSE_SHIPMENT) |  |

### `order_priority` · Priority

Urgency of the order (normal, urgent).

Type: `code` · Level: `document`

Messages: Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (W6 manipulación especial o acuerdo) |  |
| EDIFACT / EANCOM | — (FTX/HAN o acuerdo) |  |
| GS1 XML | — |  |

## References

### `ref_order_depositor` · Depositor order number

Number with which the depositor (the warehouse's customer) identifies the inbound or outbound order.

Type: `identifier` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 940 W05-02; 945 W06-02; 943 W06-02; 944 W17-04 | `W05:2`, `W06:2`, `W17:4` |
| EDIFACT / EANCOM | INSDES: BGM 1004; en DESADV/RECADV/OSTRPT: RFF+CU (o RFF+VN si el depositante es el vendedor; RFF+ON por acuerdo) | `BGM:2.1`, `RFF+CU:1.2`, `RFF+VN:1.2` |
| GS1 XML | …InstructionIdentification |  |

> It is the key to match order and confirmation.

### `ref_order_warehouse` · Warehouse order number

Number the warehouse assigns to the order or shipment in its WMS.

Type: `identifier` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 945 W06-05 (Agent Shipment ID) | `W06:5` |
| EDIFACT / EANCOM | RFF con calificador acordado |  |
| GS1 XML | — |  |

### `ref_po_buyer` · Buyer purchase order number

Purchase order number of the depositor's end customer (their PO).

Type: `identifier` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 940 W05-03; 945 W06-06; N9*PO | `W05:3`, `W06:6`, `N9*PO:2`, `REF*PO:2` |
| EDIFACT / EANCOM | RFF+ON | `RFF+ON:1.2` |
| GS1 XML | purchaseOrder |  |

### `ref_customer_reference` · Customer reference

Additional consignee reference that is not their purchase order.

Type: `identifier` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*CR | `N9*CR:2` |
| EDIFACT / EANCOM | RFF+CR | `RFF+CR:1.2` |
| GS1 XML | — |  |

### `ref_despatch_advice` · Despatch advice number

Number of the despatch advice (ASN/DESADV) this document refers to.

Type: `identifier` · Level: `document`

Messages: Inbound advance notice, Inbound confirmation, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 856 BSN02 (en 943/944 usar ref_shipment_id) |  |
| EDIFACT / EANCOM | RFF+AAK | `RFF+AAK:1.2` |
| GS1 XML | despatchAdvice |  |

> In the DESADV itself its number is doc_number; this field is the reference from another document.

### `ref_delivery_note` · Delivery note number

Number of the delivery note that travels with the goods.

Type: `identifier` · Level: `document`

Messages: Inbound advance notice, Inbound confirmation, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9 con calificador acordado |  |
| EDIFACT / EANCOM | RFF+DQ | `RFF+DQ:1.2` |
| GS1 XML | — |  |

### `ref_receipt_warehouse` · Warehouse receipt number

Number with which the warehouse records the receipt.

Type: `identifier` · Level: `document`

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 944 W17-03 | `W17:3` |
| EDIFACT / EANCOM | RECADV BGM 1004; RFF+ALO o RFF+WR cuando se referencia | `RFF+ALO:1.2`, `RFF+WR:1.2` |
| GS1 XML | warehousingInboundNotificationIdentification |  |

### `ref_shipment_id` · Shipment id

Unique identifier of the shipment from origin to destination (does not change along the way).

Type: `identifier` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 943/945 W06-04; 944 W17-05; 856 BSN02 | `W06:4`, `W17:5`, `BSN:2` |
| EDIFACT / EANCOM | RFF+SRN | `RFF+SRN:1.2` |
| GS1 XML | GSIN (GS1 AI 402) |  |

### `ref_load_id` · Load id

Identifier of the load or route grouping several orders.

Type: `identifier` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W05-05 / W06-07 (número maestro de enlace) si se usa para agrupar; si no, N9 acordado | `W05:5`, `W06:7` |
| EDIFACT / EANCOM | RFF+LO (n.º de planificación de carga) | `RFF+LO:1.2` |
| GS1 XML | — |  |

### `ref_bill_of_lading` · Bill of lading / CMR

Number of the transport document.

Type: `identifier` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*BM | `N9*BM:2`, `REF*BM:2` |
| EDIFACT / EANCOM | RFF+BM; RFF+CMR (carta de porte por carretera) | `RFF+BM:1.2`, `RFF+CMR:1.2` |
| GS1 XML | — |  |

### `ref_carrier_tracking` · Carrier tracking number

Number with which the carrier identifies the shipment or each package.

Type: `identifier` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*CN; MAN*CP (por bulto) | `N9*CN:2`, `MAN*CP:2` |
| EDIFACT / EANCOM | RFF+CN | `RFF+CN:1.2` |
| GS1 XML | — |  |

### `ref_previous_message` · Previous message reference

Reference to the message this one corrects, replaces, cancels or acknowledges.

Type: `identifier` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Technical acknowledgement

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9 acordado; 997 AK1/AK2 | `AK2:2` |
| EDIFACT / EANCOM | RFF+ACW; CONTRL UCI | `RFF+ACW:1.2` |
| GS1 XML | — |  |

## Parties

### `party_role` · Party role

Role of the company or location in the operation (depositor, warehouse, destination, carrier…).

Type: `code` · Level: `party` · Code list: [`w2w_party_role`](codelists.md#w2w-party-role)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N1-01 (98) | `N1*DE:1`, `N1*WH:1`, `N1*SF:1`, `N1*ST:1`, `N1*CN:1`, `N1*BY:1`, `N1*VN:1`, `N1*SU:1`, `N1*MF:1`, `N1*CA:1`, `N1*BT:1` |
| EDIFACT / EANCOM | NAD 3035 | `NAD+DE:1.1`, `NAD+GO:1.1`, `NAD+WH:1.1`, `NAD+SF:1.1`, `NAD+CZ:1.1`, `NAD+ST:1.1`, `NAD+DP:1.1`, `NAD+CN:1.1`, `NAD+UC:1.1`, `NAD+BY:1.1`, `NAD+SU:1.1`, `NAD+MF:1.1`, `NAD+CA:1.1` |
| GS1 XML | Nombre de la clase (inventoryOwner, shipTo…) |  |

> In 3PL flows many EDIFACT senders use NAD+BY for the depositor: this clashes with BY = buyer of the goods. The contract resolves it.

### `party_id` · Party id

Code identifying the party in that role; always with its scheme.

Type: `identifier` · Level: `party` · Code list: [`w2w_id_scheme`](codelists.md#w2w-id-scheme)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N1-04 (calificador N1-03); W27-02 / W66-10 (SCAC del transportista); LOC+7 (lugar de entrega) | `N1*DE:4`, `N1*SF:4`, `N1*ST:4`, `N1*CN:4`, `N1*BY:4`, `N1*VN:4`, `N1*SU:4`, `N1*MF:4`, `N1*CA:4`, `N1*BT:4`, `W27:2`, `W66:10` |
| EDIFACT / EANCOM | NAD C082 3039 (agencia 3055); TDT C040 (transportista); LOC+7 | `NAD+DE:2.1`, `NAD+GO:2.1`, `NAD+WH:2.1`, `NAD+SF:2.1`, `NAD+CZ:2.1`, `NAD+ST:2.1`, `NAD+DP:2.1`, `NAD+CN:2.1`, `NAD+UC:2.1`, `NAD+BY:2.1`, `NAD+SU:2.1`, `NAD+MF:2.1`, `NAD+CA:2.1`, `TDT+20:5.1`, `LOC+7:2.1` |
| GS1 XML | gln / additionalPartyIdentification |  |

### `party_id_scheme` · Party id scheme

Who assigned the code: GLN, DUNS, depositor, warehouse, buyer code…

Type: `code` · Level: `party` · Code list: [`w2w_id_scheme`](codelists.md#w2w-id-scheme)

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N1-03 (66) | `N1*DE:3`, `N1*WH:3`, `N1*SF:3`, `N1*ST:3`, `N1*CN:3`, `N1*BY:3`, `N1*VN:3`, `N1*SU:3`, `N1*MF:3`, `N1*CA:3`, `N1*BT:3` |
| EDIFACT / EANCOM | NAD C082 3055 | `NAD+DE:2.3`, `NAD+GO:2.3`, `NAD+WH:2.3`, `NAD+SF:2.3`, `NAD+CZ:2.3`, `NAD+ST:2.3`, `NAD+DP:2.3`, `NAD+CN:2.3`, `NAD+UC:2.3`, `NAD+BY:2.3`, `NAD+SU:2.3`, `NAD+MF:2.3`, `NAD+CA:2.3` |
| GS1 XML | additionalPartyIdentificationTypeCode |  |

### `party_name` · Party name

Legal name or name of the location.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N1-02 (+ N2) | `N1*DE:2`, `N1*WH:2`, `N1*SF:2`, `N1*ST:2`, `N1*CN:2`, `N1*BY:2`, `N1*VN:2`, `N1*SU:2`, `N1*MF:2`, `N1*CA:2`, `N1*BT:2`, `N2:1` |
| EDIFACT / EANCOM | NAD C080 3036 | `NAD+DE:4.1`, `NAD+GO:4.1`, `NAD+WH:4.1`, `NAD+SF:4.1`, `NAD+CZ:4.1`, `NAD+ST:4.1`, `NAD+DP:4.1`, `NAD+CN:4.1`, `NAD+UC:4.1`, `NAD+BY:4.1`, `NAD+SU:4.1`, `NAD+MF:4.1`, `NAD+CA:4.1` |
| GS1 XML | organisationName |  |

### `party_street` · Street address

Street, number and rest of the address.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N3-01, N3-02 | `N3:1`, `N3:2` |
| EDIFACT / EANCOM | NAD C059 3042 | `NAD+DE:5.1`, `NAD+GO:5.1`, `NAD+WH:5.1`, `NAD+SF:5.1`, `NAD+CZ:5.1`, `NAD+ST:5.1`, `NAD+DP:5.1`, `NAD+CN:5.1`, `NAD+UC:5.1`, `NAD+BY:5.1`, `NAD+SU:5.1`, `NAD+MF:5.1`, `NAD+CA:5.1` |
| GS1 XML | address/streetAddressOne |  |

### `party_city` · City

City or municipality.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N4-01 | `N4:1` |
| EDIFACT / EANCOM | NAD 3164 | `NAD+DE:6.1`, `NAD+GO:6.1`, `NAD+WH:6.1`, `NAD+SF:6.1`, `NAD+CZ:6.1`, `NAD+ST:6.1`, `NAD+DP:6.1`, `NAD+CN:6.1`, `NAD+UC:6.1`, `NAD+BY:6.1`, `NAD+SU:6.1`, `NAD+MF:6.1`, `NAD+CA:6.1` |
| GS1 XML | address/city |  |

### `party_region` · Region

Province or region; ISO 3166-2 code if known.

Type: `text` · Level: `party` · Canonical unit: ISO 3166-2

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N4-02 | `N4:2` |
| EDIFACT / EANCOM | NAD C819 3229 | `NAD+DE:7.1`, `NAD+GO:7.1`, `NAD+WH:7.1`, `NAD+SF:7.1`, `NAD+CZ:7.1`, `NAD+ST:7.1`, `NAD+DP:7.1`, `NAD+CN:7.1`, `NAD+UC:7.1`, `NAD+BY:7.1`, `NAD+SU:7.1`, `NAD+MF:7.1`, `NAD+CA:7.1` |
| GS1 XML | address/state |  |

### `party_postal_code` · Postal code

Postal code.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N4-03 | `N4:3` |
| EDIFACT / EANCOM | NAD 3251 | `NAD+DE:8.1`, `NAD+GO:8.1`, `NAD+WH:8.1`, `NAD+SF:8.1`, `NAD+CZ:8.1`, `NAD+ST:8.1`, `NAD+DP:8.1`, `NAD+CN:8.1`, `NAD+UC:8.1`, `NAD+BY:8.1`, `NAD+SU:8.1`, `NAD+MF:8.1`, `NAD+CA:8.1` |
| GS1 XML | address/postalCode |  |

### `party_country` · Country

Country in ISO 3166-1 alpha-2.

Type: `code` · Level: `party` · Canonical unit: ISO 3166-1 alfa-2

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N4-04 | `N4:4` |
| EDIFACT / EANCOM | NAD 3207 | `NAD+DE:9.1`, `NAD+GO:9.1`, `NAD+WH:9.1`, `NAD+SF:9.1`, `NAD+CZ:9.1`, `NAD+ST:9.1`, `NAD+DP:9.1`, `NAD+CN:9.1`, `NAD+UC:9.1`, `NAD+BY:9.1`, `NAD+SU:9.1`, `NAD+MF:9.1`, `NAD+CA:9.1` |
| GS1 XML | address/countryCode |  |

### `party_tax_id` · Tax id

Tax identifier of the party.

Type: `identifier` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9/REF con calificador acordado |  |
| EDIFACT / EANCOM | RFF+VA dentro del grupo NAD | `RFF+VA:1.2` |
| GS1 XML | dutyFeeTaxRegistration |  |

### `party_contact_name` · Contact name

Name of the contact person.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | PER-02; G61-02 | `PER*{any}:2`, `G61:2` |
| EDIFACT / EANCOM | CTA C056 3412 | `CTA+{any}:2.2` |
| GS1 XML | contact/personName |  |

### `party_phone` · Phone

Contact phone (E.164 format when possible).

Type: `text` · Level: `party` · Canonical unit: E.164

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | PER-03 = TE + PER-04 | `PER*{any}:4` |
| EDIFACT / EANCOM | COM 3148 con 3155 = TE | `COM:1.1` |
| GS1 XML | communicationChannel (TELEPHONE) |  |

### `party_email` · Email

Contact email.

Type: `text` · Level: `party`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | PER con calificador EM |  |
| EDIFACT / EANCOM | COM 3148 con 3155 = EM |  |
| GS1 XML | communicationChannel (EMAIL) |  |

### `party_receiving_hours` · Receiving hours

Time windows in which the location accepts deliveries or collections.

Type: `text` · Level: `party` · Canonical unit: días + franjas hh:mm

Messages: Customer master (ship-to points), Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (NTE o maestro) |  |
| EDIFACT / EANCOM | — (FTX o maestro) |  |
| GS1 XML | — |  |

> No standard field in X12 or EDIFACT; common in Spanish destination masters.

## Dates & time windows

### `date_order` · Order date

Date the buyer placed the order.

Type: `date` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*04 | `G62*04:2` |
| EDIFACT / EANCOM | DTM+4 | `DTM+4:1.2` |
| GS1 XML | — |  |

### `date_ship_requested` · Requested ship date

Date (and time) the goods are requested to leave the warehouse or be collected.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*10 (fecha en G62-02, hora en G62-04) | `G62*10:2`, `G62*10:4` |
| EDIFACT / EANCOM | DTM+10; DTM+200 (recogida) | `DTM+10:1.2`, `DTM+200:1.2` |
| GS1 XML | plannedDespatch |  |

> This is what was requested, not what happened (date_despatch_actual).

### `date_ship_not_before` · Ship not before

Earliest acceptable despatch date.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*37 | `G62*37:2` |
| EDIFACT / EANCOM | DTM+81 | `DTM+81:1.2` |
| GS1 XML | — |  |

### `date_ship_not_after` · Ship not later than

Latest acceptable despatch date.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*38 | `G62*38:2` |
| EDIFACT / EANCOM | DTM+84 | `DTM+84:1.2` |
| GS1 XML | — |  |

### `date_delivery_requested` · Requested delivery date

Date (and time) the consignee wants to receive.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*02; G62*68 | `G62*02:2`, `G62*68:2` |
| EDIFACT / EANCOM | DTM+2 | `DTM+2:1.2` |
| GS1 XML | requestedDeliveryDateTime |  |

### `date_delivery_earliest` · Deliver not before

Start of the delivery window.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*53 | `G62*53:2` |
| EDIFACT / EANCOM | DTM+64 | `DTM+64:1.2` |
| GS1 XML | — |  |

### `date_delivery_latest` · Deliver no later than

End of the delivery window.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*54 | `G62*54:2` |
| EDIFACT / EANCOM | DTM+63 | `DTM+63:1.2` |
| GS1 XML | — |  |

### `date_cancel_after` · Cancel after

If not shipped by this date, the order is cancelled.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*01 | `G62*01:2` |
| EDIFACT / EANCOM | DTM+153 | `DTM+153:1.2` |
| GS1 XML | — |  |

### `date_delivery_scheduled` · Delivery appointment

Agreed delivery date and time (appointment).

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*78; G62*70 | `G62*78:2`, `G62*70:2` |
| EDIFACT / EANCOM | DTM+76; DTM+232 (llegada programada) | `DTM+76:1.2`, `DTM+232:1.2` |
| GS1 XML | — |  |

### `date_despatch_actual` · Actual despatch

Date and time the goods actually left the warehouse.

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Outbound confirmation, Inbound advance notice

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 945 W06-03 (fecha); G62*11; DTM*011 | `W06:3`, `G62*11:2`, `G62*11:4`, `DTM*011:2` |
| EDIFACT / EANCOM | DTM+11 | `DTM+11:1.2` |
| GS1 XML | actualDespatchDateTime |  |

> A common mistake is to read W06-03 as the document date: it is the actual despatch date.

### `date_loading_completed` · Loading completed

Moment loading of the vehicle finished.

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*CL | `G62*CL:2` |
| EDIFACT / EANCOM | DTM+404 (carga real) | `DTM+404:1.2` |
| GS1 XML | — |  |

### `date_delivery_estimated` · Estimated arrival

Estimated date and time of arrival at destination according to the sender.

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Inbound advance notice, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*17; DTM*017 | `G62*17:2`, `DTM*017:2` |
| EDIFACT / EANCOM | DTM+17 (entrega estimada); DTM+132 (llegada estimada) | `DTM+17:1.2`, `DTM+132:1.2` |
| GS1 XML | estimatedDelivery |  |

### `date_arrival_actual` · Actual arrival

Moment the truck arrived at the warehouse or destination (before unloading).

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (W08 / G62 acordado) |  |
| EDIFACT / EANCOM | DTM+178 | `DTM+178:1.2` |
| GS1 XML | — |  |

### `date_unloading_completed` · Unloading completed

Moment unloading finished.

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*19 | `G62*19:2` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `date_goods_receipt` · Goods receipt

Moment the warehouse books the goods as received in its system.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 944 W17-02 (fecha) + W17-06/07 (hora) | `W17:2`, `W17:7` |
| EDIFACT / EANCOM | DTM+50 | `DTM+50:1.2` |
| GS1 XML | receivingDateTime |  |

> Different from truck arrival and from end of unloading.

### `date_delivered_actual` · Actual delivery

Moment of delivery to the consignee (proof of delivery).

Type: `datetime` · Level: `transport` · Canonical unit: ISO 8601

Messages: Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*35 | `G62*35:2` |
| EDIFACT / EANCOM | DTM+35 | `DTM+35:1.2` |
| GS1 XML | — |  |

### `date_stock_snapshot` · Stock snapshot time

Instant the reported stock refers to.

Type: `datetime` · Level: `document` · Canonical unit: ISO 8601

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 BIA04 + BIA05 | `BIA:4`, `BIA:5` |
| EDIFACT / EANCOM | DTM+366 | `DTM+366:1.2` |
| GS1 XML | inventory report date |  |

### `date_movement` · Movement time

Instant the adjustment or status change happened.

Type: `datetime` · Level: `movement` · Canonical unit: ISO 8601

Messages: Inventory adjustment, Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W15-01 (+ G62 del detalle) | `W15:1` |
| EDIFACT / EANCOM | DTM del grupo INV (calificador acordado) |  |
| GS1 XML | eventTime (EPCIS) |  |

## Transport

### `transp_mode` · Transport mode

Road, sea, air, rail, parcel or customer pickup.

Type: `code` · Level: `transport` · Code list: [`w2w_transport_mode`](codelists.md#w2w-transport-mode)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W66-02; W27-01 (91) | `W66:2`, `W27:1` |
| EDIFACT / EANCOM | TDT C220 8067 | `TDT+20:3.1` |
| GS1 XML | transportModeTypeCode |  |

### `transp_service_level` · Transport service level

Service contracted (24 h, groupage, full truck load, express…).

Type: `text` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W66-05 / W27-03 (ruta, texto) | `W66:5`, `W27:3` |
| EDIFACT / EANCOM | TDT (acordado) |  |
| GS1 XML | transportServiceLevelCode |  |

### `transp_freight_payment` · Freight payment terms

Who pays the freight: prepaid, collect or third party.

Type: `code` · Level: `document` · Code list: [`w2w_freight_payment`](codelists.md#w2w-freight-payment)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W66-01; W27-04 (146) | `W66:1`, `W27:4` |
| EDIFACT / EANCOM | TOD 4215 (PP pagado, CC debido, TP tercero) | `TOD:2.1` |
| GS1 XML | deliveryTerms (Prepaid / Collect / ThirdPartyToPay) |  |

### `transp_incoterm` · Incoterm

Incoterms delivery condition and place.

Type: `code` · Level: `document` · Canonical unit: Incoterms 2020

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (W66-06/07 es punto FOB) |  |
| EDIFACT / EANCOM | TOD C100 4053 | `TOD:3.1` |
| GS1 XML | incotermsCode |  |

### `transp_vehicle_plate` · Vehicle plate

Registration plate of the tractor unit or truck.

Type: `text` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (W08 en 944 según acuerdo) |  |
| EDIFACT / EANCOM | TDT C222 8213 | `TDT+20:8.1` |
| GS1 XML | transportMeans id |  |

### `transp_trailer_id` · Trailer / equipment id

Trailer registration or equipment number.

Type: `text` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W27-06 + W27-07 | `W27:6`, `W27:7` |
| EDIFACT / EANCOM | EQD+TE C237 8260 | `EQD+TE:2.1` |
| GS1 XML | transportEquipment id |  |

### `transp_container_id` · Container number

Shipping container number.

Type: `text` · Level: `transport` · Canonical unit: ISO 6346

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W27-06 + W27-07 |  |
| EDIFACT / EANCOM | EQD+CN C237 8260 | `EQD+CN:2.1` |
| GS1 XML | — |  |

### `transp_seal_number` · Seal number

Seal number of the vehicle or container.

Type: `text` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*SN | `N9*SN:2` |
| EDIFACT / EANCOM | SEL 9308 | `SEL:1.1` |
| GS1 XML | — |  |

### `transp_equipment_type` · Equipment type

Type of vehicle or equipment (curtain-sider, reefer…).

Type: `code` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W09-01; W27-05 (40) | `W09:1`, `W27:5` |
| EDIFACT / EANCOM | EQD C224 8155 | `EQD:3.1` |
| GS1 XML | transportEquipmentTypeCode |  |

### `transp_pallet_exchange` · Pallet exchange

Whether the carrier must exchange pallets on delivery.

Type: `code` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W66-03 (399) | `W66:3` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `transp_cod_amount` · Cash on delivery

Amount to collect on delivery.

Type: `amount` · Level: `document` · Canonical unit: ISO 4217

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W66-09 (+ W66-08 forma de pago) | `W66:9` |
| EDIFACT / EANCOM | MOA (calificador acordado) |  |
| GS1 XML | — |  |

## Temperature & cold chain

### `temp_regime` · Temperature regime

Label of the required regime (ambient, chilled, frozen…). The binding values are temp_min_c and temp_max_c.

Type: `code` · Level: `document` · Code list: [`w2w_temp_regime`](codelists.md#w2w-temp-regime)

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W09-01 (equipo frigorífico) + rango |  |
| EDIFACT / EANCOM | TMP + RNG; HAN |  |
| GS1 XML | temperatura de transporte/almacenaje (GDSN: tradeItemTemperatureInformation) |  |

### `temp_min_c` · Minimum temperature

Minimum temperature allowed during transport or handling.

Type: `measure` · Level: `document` · Canonical unit: °C

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W09-02 (+ W09-03 unidad) | `W09:2` |
| EDIFACT / EANCOM | RNG (mínimo) con TMP |  |
| GS1 XML | minimumTemperature |  |

> Convert from Fahrenheit if W09-03 = FA.

### `temp_max_c` · Maximum temperature

Maximum temperature allowed during transport or handling.

Type: `measure` · Level: `document` · Canonical unit: °C

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W09-04 (+ W09-05 unidad) | `W09:4` |
| EDIFACT / EANCOM | RNG (máximo) con TMP |  |
| GS1 XML | maximumTemperature |  |

### `temp_measured_receipt_c` · Temperature at receipt

Temperature measured when the goods are received.

Type: `measure` · Level: `document` · Canonical unit: °C

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 944 W18-02 (+ W18-03 unidad) | `W18:2` |
| EDIFACT / EANCOM | — en RECADV (FTX o acuerdo); TMP en HANMOV |  |
| GS1 XML | — |  |

> Key in cold chain: together with temp_min_c/temp_max_c it allows a temperature discrepancy to be raised.

### `temp_probe_location` · Probe location

Where the temperature was measured (product, pallet, vehicle…).

Type: `code` · Level: `document`

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 944 W18-01 (456) | `W18:1` |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

## Item on the document

### `item_code_depositor` · Depositor item code

Code (SKU) with which the owner of the goods identifies the item.

Type: `identifier` · Level: `line`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Pares calificador/ID con VN o SK: W01-04/05, W04-04/05, W07-04/05, W12-07/08, W19-05/06; 846 LIN-02/03 | `W01:5`, `W04:5`, `W07:5`, `W07:7`, `W01:7`, `W04:7`, `W12:8`, `W19:6`, `LIN:3` |
| EDIFACT / EANCOM | PIA con 7143 = SA (artículo del proveedor) si el depositante es el proveedor; si no, acordado | `PIA+5:2.1`, `PIA+1:2.1` |
| GS1 XML | additionalTradeItemIdentification (SUPPLIER_ASSIGNED) |  |

> An “item code” without an owner does not exist in w2w: it is always known whose code it is.

### `item_code_warehouse` · Warehouse item code

Item code in the warehouse WMS, if different from the depositor's.

Type: `identifier` · Level: `line`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Par calificador/ID acordado |  |
| EDIFACT / EANCOM | PIA con 7143 acordado |  |
| GS1 XML | additionalTradeItemIdentification (acordado) |  |

### `item_code_buyer` · Buyer item code

Item code according to the end customer.

Type: `identifier` · Level: `line`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Calificadores BP / IN |  |
| EDIFACT / EANCOM | PIA con 7143 = IN o BP |  |
| GS1 XML | additionalTradeItemIdentification (BUYER_ASSIGNED) |  |

### `item_gtin` · GTIN

GTIN of the trade item given on the line, normalised to 14 digits with a validated check digit.

Type: `identifier` · Level: `line` · Canonical unit: GTIN-14

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-03, W04-03, W07-03, W12-06, W19-04 (UPC de caja, 12 díg.) o pares con UK (GTIN-14), EN (EAN-13), UP (UPC) | `W01:3`, `W04:3`, `W07:3`, `W12:6`, `W19:4` |
| EDIFACT / EANCOM | LIN C212 7140 con 7143 = SRV (GTIN) o EN | `LIN:3.1` |
| GS1 XML | gtin (GS1 AI 01) |  |

> The X12 case UPC has 12 digits: an EAN-13 or GTIN-14 must go in the qualifier/ID pair.

### `item_gtin_level` · GTIN packaging level

Whether the GTIN is for the consumer unit, the case or the pallet.

Type: `code` · Level: `line` · Code list: [`w2w_pack_level`](codelists.md#w2w-pack-level)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (se deduce del maestro) |  |
| EDIFACT / EANCOM | — (QTY+59 indica unidades de consumo por unidad comercial) |  |
| GS1 XML | tradeItemUnitDescriptorCode |  |

### `item_description` · Item description

Human-readable description.

Type: `text` · Level: `line`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment, Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G69-01 | `G69:1` |
| EDIFACT / EANCOM | IMD C273 7008 | `IMD:3.4` |
| GS1 XML | tradeItemDescription |  |

### `item_category` · Item category

Family or category according to the sender.

Type: `text` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | IMD codificado o acordado |  |
| GS1 XML | gpcCategoryCode |  |

### `item_hs_code` · HS code

Customs tariff classification.

Type: `code` · Level: `master` · Canonical unit: HS / NC / TARIC

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-10/11 (calificador de mercancía) | `W01:11` |
| EDIFACT / EANCOM | PIA con 7143 = HS |  |
| GS1 XML | importClassificationValue |  |

### `item_country_of_origin` · Country of origin

Country of origin of the goods.

Type: `code` · Level: `master` · Canonical unit: ISO 3166-1 alfa-2

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | ALI 3239 |  |
| GS1 XML | countryOfOrigin |  |

### `item_un_number` · UN number

UN number of dangerous goods (ADR).

Type: `text` · Level: `master` · Canonical unit: UN + 4 díg.

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Segmentos de mercancía peligrosa del detalle del 940 |  |
| EDIFACT / EANCOM | DGS (número UNDG) |  |
| GS1 XML | dangerousGoodsUNIdentifier |  |

### `item_adr_class` · ADR class

ADR hazard class.

Type: `text` · Level: `master`

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Segmentos de mercancía peligrosa |  |
| EDIFACT / EANCOM | DGS C205 |  |
| GS1 XML | dangerousGoodsHazardousCode |  |

## Item & packaging master

### `pack_base_uom` · Base unit of measure

Unit in which the item's stock is counted; all others are converted to it.

Type: `code` · Level: `master` · Canonical unit: UN/ECE Rec 20

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | Unidad de la línea del 888/832 |  |
| EDIFACT / EANCOM | PRICAT (unidad de QTY/MEA) |  |
| GS1 XML | tradeItemUnitDescriptor BASE_UNIT_OR_EACH |  |

### `pack_level` · Packaging level

Level the row describes: unit, inner pack, case, layer or pallet.

Type: `code` · Level: `master` · Code list: [`w2w_pack_level`](codelists.md#w2w-pack-level)

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | PAC / acordado |  |
| GS1 XML | tradeItemUnitDescriptorCode |  |

### `pack_qty_base_units` · Base units per level

How many base units one unit of this level contains (e.g. units per case).

Type: `decimal` · Level: `master`

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W20-01 (unidades interiores por exterior) | `W20:1` |
| EDIFACT / EANCOM | QTY+59 (unidades de consumo en la unidad comercial); QTY+52 (cantidad por envase) | `QTY+59:1.2`, `QTY+52:1.2` |
| GS1 XML | quantityOfNextLowerLevelTradeItem |  |

### `pack_cases_per_layer` · Cases per layer

Cases in each layer of the pallet.

Type: `integer` · Level: `master`

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-12 / W04-12 (3 primeros dígitos de «Pallet Block and Tiers») | `W01:12`, `W04:12` |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfTradeItemsPerPalletLayer |  |

> A single X12 element (6 digits) is split into two w2w fields.

### `pack_layers_per_pallet` · Layers per pallet

Number of layers on the pallet.

Type: `integer` · Level: `master`

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-12 / W04-12 (3 últimos dígitos) | `W01:12`, `W04:12` |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfLayersPerPallet |  |

### `pack_cases_per_pallet` · Cases per pallet

Cases per full pallet.

Type: `integer` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (cajas por capa × capas) |  |
| EDIFACT / EANCOM | PRICAT (acordado) |  |
| GS1 XML | quantityOfTradeItemsPerPallet |  |

### `pack_gross_weight_kg` · Gross weight of level

Gross weight of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: kg

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W20-04/05/06 (peso, calificador G, unidad) | `W20:4` |
| EDIFACT / EANCOM | MEA 6313 = AAB (peso bruto unitario) | `MEA+PD+AAB:3.2`, `MEA+PD+AAB:3.1` |
| GS1 XML | grossWeight |  |

### `pack_net_weight_kg` · Net weight of level

Net weight of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: kg

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W20-04/05/06 (calificador N); W20-07 (peso unitario) | `W20:7` |
| EDIFACT / EANCOM | MEA 6313 = AAA (peso neto unitario) | `MEA+PD+AAA:3.2`, `MEA+PD+AAA:3.1` |
| GS1 XML | netWeight |  |

> A common mistake is to map AAA (net) and AAB (gross) to the same field.

### `pack_length_m` · Length

Length (depth) of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: m

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = LN | `MEA+PD+LN:3.2` |
| GS1 XML | depth |  |

### `pack_width_m` · Width

Width of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: m

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = WD | `MEA+PD+WD:3.2` |
| GS1 XML | width |  |

### `pack_height_m` · Height

Height of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: m

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (MEA en 888) |  |
| EDIFACT / EANCOM | MEA 6313 = HT | `MEA+PD+HT:3.2` |
| GS1 XML | height |  |

### `pack_volume_m3` · Volume of level

Volume of one unit of this level.

Type: `measure` · Level: `master` · Canonical unit: m³

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W20-08/09 | `W20:8` |
| EDIFACT / EANCOM | MEA 6313 = AAW (bruto) o ABJ |  |
| GS1 XML | — |  |

### `pack_pallet_type` · Pallet type

Pallet type and size (EUR 800×1200, ISO 1000×1200…).

Type: `code` · Level: `master` · Code list: [`w2w_pallet_type`](codelists.md#w2w-pallet-type)

Messages: Item master, Packaging & logistic units master, Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (PAL / acordado) |  |
| EDIFACT / EANCOM | PAC 7065 (Rec 21 o acordado) |  |
| GS1 XML | platformTypeCode |  |

### `pack_pallet_height_m` · Full pallet height

Total height of the loaded pallet, including the base.

Type: `measure` · Level: `master` · Canonical unit: m

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | MEA HT a nivel palé |  |
| GS1 XML | height (nivel PALLET) |  |

### `item_shelf_life_total_s` · Total shelf life

Shelf life from production.

Type: `duration` · Level: `master` · Canonical unit: s

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+363 (periodo de vida útil total) | `DTM+363:1.2` |
| GS1 XML | minimumTradeItemLifespanFromTimeOfProduction (días) |  |

> If it arrives in days, multiply by 86,400.

### `item_min_shelf_life_despatch_s` · Min. shelf life at despatch

Minimum remaining shelf life the goods must have when leaving the warehouse.

Type: `duration` · Level: `master` · Canonical unit: s

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+364 | `DTM+364:1.2` |
| GS1 XML | — |  |

### `item_min_shelf_life_receipt_s` · Min. shelf life at receipt

Minimum remaining shelf life the goods must have when arriving at destination.

Type: `duration` · Level: `master` · Canonical unit: s

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+418 | `DTM+418:1.2` |
| GS1 XML | minimumTradeItemLifespanFromTimeOfArrival (días) |  |

### `item_lot_controlled` · Batch controlled

The item is managed by batch.

Type: `boolean` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | indicador de lote (GDSN) |  |

### `item_expiry_controlled` · Date controlled

The item requires an expiry or best-before date.

Type: `boolean` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `item_serial_controlled` · Serial controlled

The item is managed by serial number.

Type: `boolean` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `item_variable_weight` · Variable weight

The item is sold or invoiced by actual weight.

Type: `boolean` · Level: `master`

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | isTradeItemAVariableUnit |  |

### `item_storage_temp_min_c` · Min. storage temperature

Minimum storage temperature of the item.

Type: `measure` · Level: `master` · Canonical unit: °C

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — (PRICAT acordado) |  |
| GS1 XML | tradeItemTemperatureInformation (mínima) |  |

### `item_storage_temp_max_c` · Max. storage temperature

Maximum storage temperature of the item.

Type: `measure` · Level: `master` · Canonical unit: °C

Messages: Item master, Packaging & logistic units master

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — (PRICAT acordado) |  |
| GS1 XML | tradeItemTemperatureInformation (máxima) |  |

## Line

### `line_number` · Line number

Line number in this document.

Type: `integer` · Level: `line`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | LX-01 | `LX:1` |
| EDIFACT / EANCOM | LIN 1082 | `LIN:1.1` |
| GS1 XML | lineItemNumber |  |

### `line_ref_original` · Original line reference

Line number of the order or notice this line responds to.

Type: `integer` · Level: `line`

Messages: Outbound confirmation, Inbound confirmation, Order status

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*LI | `N9*LI:2` |
| EDIFACT / EANCOM | RFF+LI; o número de línea en RFF C506 1156 | `RFF+LI:1.2`, `RFF+ON:1.3` |
| GS1 XML | parentLineItemNumber |  |

### `line_status` · Line status

Outcome of the line: complete, partial with or without backorder, cancelled, substituted, out of stock.

Type: `code` · Level: `line` · Code list: [`w2w_line_status`](codelists.md#w2w-line-status)

Messages: Outbound confirmation, Order status

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W12-01 (368) | `W12:1` |
| EDIFACT / EANCOM | OSTRPT STS; en DESADV se deduce de QTY+12 frente a la orden |  |
| GS1 XML | — |  |

### `line_change_reason` · Line change reason

Why the line is not shipped or received as ordered or notified.

Type: `code` · Level: `line` · Code list: [`w2w_line_change_reason`](codelists.md#w2w-line-change-reason)

Messages: Outbound confirmation, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W12-19 (892) | `W12:19` |
| EDIFACT / EANCOM | QVR (4221 tipo de discrepancia, 4295 motivo) |  |
| GS1 XML | — |  |

### `line_requested_stock_status` · Requested stock status

Stock status to ship from (available, second quality, damaged…).

Type: `code` · Level: `line` · Code list: [`w2w_stock_status`](codelists.md#w2w-stock-status)

Messages: Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-14 (286) | `W01:14` |
| EDIFACT / EANCOM | INV 7491 (acordado) |  |
| GS1 XML | — |  |

### `line_requested_lot` · Requested batch

Specific batch requested to be shipped.

Type: `text` · Level: `line`

Messages: Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-13 o N9*LT | `W01:13` |
| EDIFACT / EANCOM | GIN+BX en la línea |  |
| GS1 XML | batchNumber |  |

### `line_min_shelf_life_s` · Line min. shelf life

Minimum remaining shelf life the consignee requires for this specific line.

Type: `duration` · Level: `line` · Canonical unit: s

Messages: Outbound order

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+364 en la línea |  |
| GS1 XML | — |  |

> Overrides the master value for this line only.

## Quantities

### `qty_uom` · Quantity unit

Unit of the quantity it accompanies. Never stands alone: it always belongs to a specific quantity.

Type: `code` · Level: `line` · Canonical unit: UN/ECE Rec 20

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W01-02, W04-02, W07-02, W12-05, W19-03, W13-02, QTY-03 (355) | `W01:2`, `W04:2`, `W07:2`, `W12:5`, `W19:3`, `W13:2` |
| EDIFACT / EANCOM | QTY C186 6411 | `QTY+{any}:1.3` |
| GS1 XML | measurementUnitCode |  |

> X12 uses its list 355 (EA, CA, PL, KG…): w2w converts it to Rec 20.

### `qty_instructed` · Instructed quantity

Quantity the depositor instructs the warehouse to ship.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Outbound order, Order change or cancellation, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 940 W01-01; 945 W12-02 (eco de la orden) | `W01:1`, `W12:2` |
| EDIFACT / EANCOM | INSDES QTY+113 (o QTY+21 por acuerdo); QTY+1 en la orden | `QTY+113:1.2`, `QTY+1:1.2` |
| GS1 XML | requestedQuantity / plannedDespatchQuantity |  |

### `qty_ordered_buyer` · Buyer ordered quantity

Quantity of the end customer's original order; may differ from the one instructed to the warehouse.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+21 | `QTY+21:1.2` |
| GS1 XML | requestedQuantity (pedido) |  |

### `qty_announced` · Announced quantity

Quantity the inbound notice says will arrive.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 943 W04-01; 944 W14-02 (total enviado) | `W04:1`, `W14:2` |
| EDIFACT / EANCOM | DESADV QTY+12 cuando el DESADV es aviso de entrada | `QTY+12:1.2`, `QTY+1:1.2` |
| GS1 XML | despatchedQuantity (instrucción de entrada) |  |

### `qty_received` · Received quantity

Physical quantity received, before splitting accepted and not accepted.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W07-01; W14-01 (total) | `W07:1` |
| EDIFACT / EANCOM | QTY+48 | `QTY+48:1.2`, `QTY+1:1.2` |
| GS1 XML | receivedQuantity |  |

### `qty_received_accepted` · Received and accepted

Received quantity that enters accepted stock.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (W07-01 menos las excepciones W13 01/08/09) |  |
| EDIFACT / EANCOM | QTY+194 | `QTY+194:1.2` |
| GS1 XML | acceptedQuantity |  |

### `qty_received_rejected` · Received and rejected

Received quantity not accepted (to be returned or destroyed).

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 08 |  |
| EDIFACT / EANCOM | QTY+195 (a devolver); QTY+196 (a destruir) | `QTY+195:1.2`, `QTY+196:1.2` |
| GS1 XML | rejectedQuantity |  |

### `qty_received_damaged` · Received damaged

Quantity received in poor condition.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 01; W14-03 (total dañado o retenido) | `W14:3` |
| EDIFACT / EANCOM | QTY+124 | `QTY+124:1.2` |
| GS1 XML | — |  |

### `qty_received_on_hold` · Received on hold

Received quantity held pending a decision.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W13-01 con W13-03 = 09 |  |
| EDIFACT / EANCOM | QTY+253 (en cuarentena) | `QTY+253:1.2` |
| GS1 XML | — |  |

### `qty_shipped` · Shipped quantity

Quantity that actually left the warehouse.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Outbound confirmation, Order status

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 945 W12-03; W03-01 (total) | `W12:3` |
| EDIFACT / EANCOM | DESADV QTY+12 cuando es confirmación de salida; OSTRPT QTY | `QTY+12:1.2`, `QTY+1:1.2` |
| GS1 XML | despatchedQuantity (notificación de salida) |  |

### `qty_not_shipped` · Not shipped quantity

Difference between instructed and shipped.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Outbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W12-04 (diferencia) | `W12:4` |
| EDIFACT / EANCOM | QTY+119 (servida de menos) | `QTY+119:1.2` |
| GS1 XML | — |  |

### `qty_backordered` · Backordered quantity

Part not shipped that will ship later.

Type: `quantity` · Level: `line` · Canonical unit: Rec 20

Messages: Outbound confirmation, Order status

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W12-04 con W12-01 = BP o BO |  |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

### `qty_on_hand` · On hand

Total physical stock in the warehouse, in any status.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 QTY*17 | `QTY*17:2` |
| EDIFACT / EANCOM | INVRPT QTY+145 (stock real) | `QTY+145:1.2`, `QTY+1:1.2` |
| GS1 XML | inventory quantity (on hand) |  |

### `qty_available` · Available

Quantity free to ship.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 QTY*33 | `QTY*33:2` |
| EDIFACT / EANCOM | QTY+145 con INV 7491 = 1 (producto aceptado) |  |
| GS1 XML | sellable_accessible (disposición CBV) |  |

### `qty_reserved` · Reserved

Quantity committed to orders.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 QTY*27 (comprometida) | `QTY*27:2` |
| EDIFACT / EANCOM | QTY+248 | `QTY+248:1.2` |
| GS1 XML | — |  |

### `qty_quarantine` · Quarantine

Quantity held pending quality.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (947 con 05/08 como movimiento) |  |
| EDIFACT / EANCOM | QTY+253 | `QTY+253:1.2` |
| GS1 XML | non_sellable_quarantined (disposición CBV) |  |

### `qty_blocked_owner` · Withheld by owner

Quantity blocked by the depositor's decision.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+254 | `QTY+254:1.2` |
| GS1 XML | — |  |

### `qty_damaged_stock` · Damaged stock

Stock quantity in poor condition.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846 QTY*74 | `QTY*74:2` |
| EDIFACT / EANCOM | QTY+124 con INV 7491 = 2 | `QTY+124:1.2` |
| GS1 XML | non_sellable_damaged (disposición CBV) |  |

### `qty_in_transit` · In transit

Quantity on its way between warehouses or to the warehouse.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | QTY+198 | `QTY+198:1.2` |
| GS1 XML | in_transit (disposición CBV) |  |

### `qty_counted` · Counted quantity

Result of a physical count.

Type: `quantity` · Level: `stock` · Canonical unit: Rec 20

Messages: Inventory adjustment, Stock snapshot

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W19-02 con W19-01 = AA |  |
| EDIFACT / EANCOM | QTY+257 (en inventario físico) | `QTY+257:1.2` |
| GS1 XML | — |  |

### `qty_adjustment` · Signed adjustment

Change in total stock: positive comes in, negative goes out.

Type: `quantity` · Level: `movement` · Canonical unit: Rec 20, con signo

Messages: Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W19-02 (sin signo: lo da W19-01, 0x resta y 5x suma) | `W19:2` |
| EDIFACT / EANCOM | QTY+156 + INV 4501 (1 salida, 2 entrada) | `QTY+156:1.2`, `INV+{any}:1.1` |
| GS1 XML | inventory event quantity |  |

> w2w always stores the sign; it does not depend on the reader knowing the reason list.

### `qty_status_changed` · Status change quantity

Quantity that moves from one status to another without changing the total.

Type: `quantity` · Level: `movement` · Canonical unit: Rec 20

Messages: Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W19-02 con W19-01 = 05/55/08/88 |  |
| EDIFACT / EANCOM | INVRPT (pareja de grupos INV) o HANMOV QTY |  |
| GS1 XML | Operations Instruction quantity |  |

### `qty_lu_count` · Logistic unit count

Number of logistic units (pallets) in the shipment.

Type: `integer` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W03-06/07 o W14-04/05 con unidad PL | `W03:6`, `W14:4` |
| EDIFACT / EANCOM | PAC 7224 con tipo palé | `PAC:1.1` |
| GS1 XML | — |  |

### `qty_package_count` · Package count

Number of packages (cases) in the shipment.

Type: `integer` · Level: `transport`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W03-06/07 con unidad CT/CA |  |
| EDIFACT / EANCOM | PAC 7224 con tipo caja; CNT |  |
| GS1 XML | — |  |

## Batch, serials & product dates

### `lot_number` · Batch / lot

Batch or lot assigned by the manufacturer (GS1 AI 10).

Type: `text` · Level: `batch_detail` · Canonical unit: hasta 20 caracteres

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*LT; los elementos «Warehouse Lot Number» (451) solo si el acuerdo los usa para el lote del fabricante | `N9*LT:2`, `REF*LT:2` |
| EDIFACT / EANCOM | GIN+BX | `GIN+BX:2.1` |
| GS1 XML | batchNumber (GS1 AI 10) |  |

> X12 element 451 allows at most 12 characters and is assigned by the warehouse: risk of truncating a 20-character GS1 batch.

### `lot_warehouse` · Warehouse lot

Lot assigned by the warehouse at receipt.

Type: `text` · Level: `batch_detail`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W07-08, W12-09, W19-09, W13-04, W01-13 (451) | `W07:8`, `W12:9`, `W19:9`, `W13:4` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | — |  |

> A common mistake is to read the lot from W07-07, which is a product code; the lot is W07-08.

### `serial_number` · Serial number

Serial number of the unit (GS1 AI 21).

Type: `text` · Level: `batch_detail`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N9*SE; bucle LX de números de serie |  |
| EDIFACT / EANCOM | GIN+BN | `GIN+BN:2.1` |
| GS1 XML | serialNumber (GS1 AI 21) |  |

### `date_expiry` · Expiry date

Use-by date for safety (GS1 AI 17). After it, the product cannot be sold.

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*36; DTM*036 | `G62*36:2`, `DTM*036:2` |
| EDIFACT / EANCOM | DTM+36 | `DTM+36:1.2` |
| GS1 XML | itemExpirationDate (GS1 AI 17) |  |

> Use-by and best-before are legally different (EU Regulation 1169/2011): they must not share a field.

### `date_best_before` · Best before date

Best-before date (GS1 AI 15).

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (sin calificador propio; acordar G62*36, BJ o FD) |  |
| EDIFACT / EANCOM | DTM+361 | `DTM+361:1.2` |
| GS1 XML | bestBeforeDate (GS1 AI 15) |  |

### `date_sell_by` · Sell-by date

Sell-by date (GS1 AI 16).

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | DTM+360 | `DTM+360:1.2` |
| GS1 XML | sellByDate (GS1 AI 16) |  |

### `date_production` · Production date

Production date (GS1 AI 11).

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*BL | `G62*BL:2` |
| EDIFACT / EANCOM | DTM+94 | `DTM+94:1.2` |
| GS1 XML | productionDate (GS1 AI 11) |  |

### `date_packaging` · Packaging date

Packaging date (GS1 AI 13).

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | G62*BF | `G62*BF:2` |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | packagingDate (GS1 AI 13) |  |

### `date_first_freeze` · First freeze date

Date of (first) freezing (GS1 AI 7006). Mandatory on the label for frozen meat, meat preparations and unprocessed fishery products.

Type: `date` · Level: `batch_detail` · Canonical unit: ISO 8601

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (acordado) |  |
| EDIFACT / EANCOM | — (acordado) |  |
| GS1 XML | GS1 AI 7006 |  |

### `net_weight_actual_kg` · Actual net weight

Actual net weight of the line or unit (variable-weight items).

Type: `measure` · Level: `line` · Canonical unit: kg

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W12-10/11/12 (peso, calificador, unidad); W19-10 | `W12:10`, `W19:10` |
| EDIFACT / EANCOM | MEA 6313 = N (peso neto real) |  |
| GS1 XML | netWeight (GS1 AI 310n) |  |

## Logistic unit (pallet / parcel)

### `lu_sscc` · SSCC

Logistic unit code (the pallet's licence plate, GS1 AI 00).

Type: `identifier` · Level: `logistic_unit` · Canonical unit: 18 dígitos

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | MAN*GM; MAN*AA | `MAN*GM:2`, `MAN*AA:2` |
| EDIFACT / EANCOM | GIN+BJ (grupo PCI-GIN) | `GIN+BJ:2.1` |
| GS1 XML | sscc (GS1 AI 00) |  |

### `lu_parent_sscc` · Parent SSCC

SSCC of the unit that contains this one (pallet containing the case).

Type: `identifier` · Level: `logistic_unit` · Canonical unit: 18 dígitos

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 856 HL-02 (jerarquía) |  |
| EDIFACT / EANCOM | CPS 7166 (secuencia padre) |  |
| GS1 XML | parentLogisticUnit |  |

### `lu_type` · Logistic unit type

Pallet (and its type), case, roll container…

Type: `code` · Level: `logistic_unit` · Canonical unit: Rec 21 + w2w_pallet_type · Code list: [`w2w_pallet_type`](codelists.md#w2w-pallet-type)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (unidad PL en W03/W14; PAL) |  |
| EDIFACT / EANCOM | PAC 7065 | `PAC:3.1` |
| GS1 XML | packageTypeCode |  |

### `lu_gross_weight_kg` · LU gross weight

Gross weight of the pallet or package.

Type: `measure` · Level: `logistic_unit` · Canonical unit: kg

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | MEA en el bucle de bultos del 945 |  |
| EDIFACT / EANCOM | MEA 6313 = AAB o G en el grupo del bulto |  |
| GS1 XML | grossWeight |  |

### `lu_height_m` · LU height

Height of the pallet or package.

Type: `measure` · Level: `logistic_unit` · Canonical unit: m

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | MEA |  |
| EDIFACT / EANCOM | MEA 6313 = HT en el grupo del bulto |  |
| GS1 XML | height |  |

## Stock & movements

### `stock_status` · Stock status

Status of the reported quantity: available, quarantine, on hold, damaged…

Type: `code` · Level: `stock` · Code list: [`w2w_stock_status`](codelists.md#w2w-stock-status)

Messages: Stock snapshot, Inventory adjustment, Outbound confirmation, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 846: calificador de QTY; 947: W19-16 (529) | `W19:16` |
| EDIFACT / EANCOM | INV 7491; calificadores QTY (253, 254…); STS | `INV+{any}:2.1`, `STS+{any}:2.1` |
| GS1 XML | disposición CBV (sellable_accessible, non_sellable_quarantined…) |  |

### `stock_status_from` · Status from

Status the quantity leaves in a status change.

Type: `code` · Level: `movement` · Code list: [`w2w_stock_status`](codelists.md#w2w-stock-status)

Messages: Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W19-01 (05/55 retención, 08/88 inspección) |  |
| EDIFACT / EANCOM | INVRPT: grupo INV de salida |  |
| GS1 XML | Operations Instruction (estado actual) |  |

### `stock_status_to` · Status to

Status the quantity moves to in a status change.

Type: `code` · Level: `movement` · Code list: [`w2w_stock_status`](codelists.md#w2w-stock-status)

Messages: Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 947 W19-01 |  |
| EDIFACT / EANCOM | INVRPT: grupo INV de entrada |  |
| GS1 XML | Operations Instruction (estado nuevo) |  |

### `stock_location` · Storage location

Location or zone inside the warehouse.

Type: `text` · Level: `stock`

Messages: Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — (N9 acordado) |  |
| EDIFACT / EANCOM | LOC+14 (ubicación de la mercancía) en el grupo INV | `LOC+14:2.1` |
| GS1 XML | — |  |

### `warehouse_site_id` · Warehouse site

Specific facility of the operator (not the company).

Type: `identifier` · Level: `document` · Code list: [`w2w_id_scheme`](codelists.md#w2w-id-scheme)

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | N1*WH (N1-04) | `N1*WH:4` |
| EDIFACT / EANCOM | LOC+18 (almacén) | `LOC+18:2.1` |
| GS1 XML | inventoryLocation (GLN) |  |

> Standards are per warehouse: this field decides which profile applies.

### `mov_type` · Movement type

Receipt, shipment, adjustment, status change, transfer, change of owner…

Type: `code` · Level: `movement` · Code list: [`w2w_movement_type`](codelists.md#w2w-movement-type)

Messages: Inventory adjustment, Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W19-16 (529); W15-05 (640); 514 (A, B, O, S) | `W15:5` |
| EDIFACT / EANCOM | INV 4499 (1 recepción, 2 entrega, 5 traspaso de propiedad…) |  |
| GS1 XML | bizStep (CBV: receiving, shipping, holding…) |  |

### `mov_reason` · Movement reason

Why stock changes: count, breakage, expiry, found goods, error…

Type: `code` · Level: `movement` · Code list: [`w2w_adjustment_reason`](codelists.md#w2w-adjustment-reason)

Messages: Inventory adjustment, Stock status change

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W19-01 (181) | `W19:1` |
| EDIFACT / EANCOM | INV 4499 (motivo) | `INV+{any}:3.1` |
| GS1 XML | — |  |

> A common mistake is to read the reason from INV-01, which is the direction of the movement (4501).

### `receipt_condition` · Receipt condition

How the goods arrived: good, damaged, short, over, rejected, on hold…

Type: `code` · Level: `line` · Code list: [`w2w_receipt_condition`](codelists.md#w2w-receipt-condition)

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W13-03 (412) | `W13:3` |
| EDIFACT / EANCOM | QVR 4221 / STS (acordado) |  |
| GS1 XML | — |  |

### `damage_reason` · Damage reason

Cause of the damage detected at receipt.

Type: `code` · Level: `line` · Code list: [`w2w_damage_reason`](codelists.md#w2w-damage-reason)

Messages: Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W13-05 (853) | `W13:5` |
| EDIFACT / EANCOM | QVR 4295 (acordado) |  |
| GS1 XML | — |  |

## Control totals

### `total_line_count` · Line count

Total number of lines in the document (control).

Type: `integer` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | CTT-01 | `CTT:1` |
| EDIFACT / EANCOM | CNT+2 | `CNT+2:1.2` |
| GS1 XML | — |  |

### `total_quantity` · Total quantity

Sum of quantities in the document (control).

Type: `decimal` · Level: `document`

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation, Stock snapshot, Stock status change, Inventory adjustment

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W76-01 (940); W03-01 (943/945); W14-01 (944) | `W76:1`, `W03:1`, `W14:1` |
| EDIFACT / EANCOM | CNT+1 | `CNT+1:1.2` |
| GS1 XML | — |  |

### `total_gross_weight_kg` · Total gross weight

Total gross weight of the shipment.

Type: `measure` · Level: `transport` · Canonical unit: kg

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W03-02/03; W76 | `W03:2`, `W03:3` |
| EDIFACT / EANCOM | MEA 6313 = AAD (peso bruto total) |  |
| GS1 XML | totalGrossWeight |  |

### `total_volume_m3` · Total volume

Total volume of the shipment.

Type: `measure` · Level: `transport` · Canonical unit: m³

Messages: Outbound order, Order change or cancellation, Shipment (load & transport), Order status, Outbound confirmation, Inbound advance notice, Inbound confirmation

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | W03-04/05 | `W03:4`, `W03:5` |
| EDIFACT / EANCOM | MEA 6313 = AAW |  |
| GS1 XML | totalVolume |  |

## Technical

### `tech_record_type` · Record type

Identifier of the record type in flat files (header, line…).

Type: `text` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> Not business data.

### `tech_control_count` · Control count

Number of segments, messages or groups declared by the closing segment of each envelope. w2w uses it to check the message arrived complete; it is not business data.

Type: `integer` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | SE-01 (segmentos), GE-01 (transacciones), IEA-01 (grupos) | `SE:1`, `GE:1`, `IEA:1` |
| EDIFACT / EANCOM | UNT 0074 (segmentos), UNZ 0036 (mensajes) | `UNT:1.1`, `UNZ:1.1` |
| GS1 XML | — |  |

> The closing reference (SE-02, UNT 0062…) does not go here: it repeats msg_id.

### `tech_filler` · Filler

Space or zero padding in fixed-width formats.

Type: `text` · Level: `message`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

### `tech_ack_status` · Acknowledgement status

Accepted, accepted with errors or rejected.

Type: `code` · Level: `message`

Messages: Technical acknowledgement

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 997 AK5 / AK9; 999 IK5 | `AK9:1`, `AK5:1` |
| EDIFACT / EANCOM | CONTRL UCI 0083; APERAK |  |
| GS1 XML | — |  |

### `tech_error_text` · Acknowledgement error

Code and text of the reported error.

Type: `text` · Level: `message`

Messages: Technical acknowledgement

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | 997 AK3/AK4; 824 TED |  |
| EDIFACT / EANCOM | APERAK ERC + FTX |  |
| GS1 XML | — |  |

### `x_extension` · Sender extension

A sender's field with no equivalent in the standard. It is kept and carried with the name x_<sender>_<field>.

Type: `text` · Level: `any`

Messages: all 17 messages

| Standard | Mapping | Keys |
|---|---|---|
| ANSI X12 | — |  |
| EDIFACT / EANCOM | — |  |
| GS1 XML | — |  |

> If two senders use it, it becomes a standard field in the next version.
