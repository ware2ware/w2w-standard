# w2w — an open standard for warehouse messages

**[Leer en castellano](LEEME.md)**

w2w is an open data dictionary for the messages exchanged between a goods owner (the *depositor*) and its warehouse or 3PL: orders, receipts, confirmations, stock snapshots, adjustments and masters.

Each field has **one meaning**, a type, a level and a canonical unit, and is mapped to **ANSI X12**, **UN/EDIFACT–EANCOM** and **GS1 XML**. The goal is simple: when two companies connect their systems, they should be able to see, field by field, what each side means and where they differ.

- **17 messages** · **178 fields** in 16 groups · **19 code lists** · 16 common pitfalls
- Version **0.1.0** (draft) · Licence **[CC BY 4.0](LICENSE)**
- Maintained by [ware2ware](https://ware2ware.app), a free platform to connect a company with its warehouse

## What is in this repository

| Path | What it is |
|---|---|
| [`w2w-standard.json`](w2w-standard.json) | The whole standard in one machine-readable file (English and Spanish) |
| [`schema/`](schema/w2w-standard.schema.json) | JSON Schema of that file |
| [`docs/en/messages.md`](docs/en/messages.md) | The 17 messages, who sends them and their X12 / EDIFACT / GS1 / TRADACOMS / Odette / VDA equivalents |
| [`docs/en/fields.md`](docs/en/fields.md) | The 178 fields with definitions and mappings |
| [`docs/en/codelists.md`](docs/en/codelists.md) | Code lists (stock status, adjustment reasons, line status…) with their X12 and EDIFACT codes |
| [`docs/en/pitfalls.md`](docs/en/pitfalls.md) | Common mistakes when mapping warehouse messages |
| [`examples/`](examples/) | Invented X12 and EDIFACT files and the same content in w2w |

## The messages

| w2w message | Sent by | X12 | EDIFACT / EANCOM | GS1 XML |
|---|---|---|---|---|
| `item_master` | Depositor | 888; 832 | PRICAT; PRODAT | Item Data Notification |
| `packaging_master` | Depositor | 888 / 832 | PRICAT | GDSN |
| `customer_master` | Depositor | 816 | PARTIN | — |
| `supplier_master` | Depositor | 816 | PARTIN | — |
| `other_master` | Depositor | — | — | — |
| `outbound_order` | Depositor | 940 | INSDES; ORDERS; HANMOV | Warehousing Outbound Instruction |
| `order_change` | Depositor | 940 (W05-01 = R/F/D) | INSDES / ORDERS; ORDCHG | Outbound Instruction (CHANGE_BY_REFRESH / DELETE) |
| `shipment` | Depositor | 204; 753/754 | IFTMIN; IFCSUM | Transport Instruction |
| `order_status` | Warehouse | 870 | OSTRPT; IFTSTA | — |
| `outbound_confirmation` | Warehouse | 945; 856 | DESADV; OSTRPT | Warehousing Outbound Notification |
| `inbound_notice` | Depositor | 943; 856 | DESADV | Warehousing Inbound Instruction |
| `inbound_confirmation` | Warehouse | 944; 861 | RECADV | Warehousing Inbound Notification |
| `stock_request` | Depositor | 846 (inquiry) | — | Logistics Inventory Report Request |
| `stock_snapshot` | Warehouse | 846 | INVRPT | Logistics Inventory Report |
| `status_change` | Both | 947 (W19-01 = 05/55, 08/88) | INVRPT; HANMOV | Warehousing Operations Instruction & Notification |
| `inventory_adjustment` | Warehouse | 947 | INVRPT | Logistics Inventory Report |
| `ack` | Both | 997 / 999; 824 | CONTRL; APERAK | Application Receipt Acknowledgement |

Full detail, including SAP EWM, Oracle WMS Cloud and Dynamics 365 equivalents, in [`docs/en/messages.md`](docs/en/messages.md).

## Principles

1. **One field, one meaning.** No generic “date” or “quantity”: there is the expiry date, the received-and-accepted quantity, the depositor's order number.
2. **Meaning comes from the event and the roles, not the syntax.** The same DESADV can be an outbound confirmation or an inbound notice, depending on who sends it to whom.
3. **Canonical value with an explicit unit.** kg, m, m³, °C, seconds, ISO 8601, keeping the original value.
4. **Every quantity carries its unit** (UN/ECE Rec 20).
5. **Every code carries its scheme.** GTIN, GLN, depositor code, warehouse code, buyer code…
6. **Separate levels.** Message → document → parties → transport → logistic unit → line → batch detail.
7. **Dates with a time zone.**
8. **One-to-many and many-to-one, made explicit.**
9. **Grow without breaking.** Fields are only added; unknown fields travel as `x_<sender>_<name>` extensions.

The full text is in [`w2w-standard.json`](w2w-standard.json) (`principles`).

## Using the JSON

```js
const std = await (await fetch('https://raw.githubusercontent.com/ware2ware/w2w-standard/main/w2w-standard.json')).json();
const field = std.fields.find((f) => f.id === 'date_expiry');
```

or simply download the file. Each field looks like this:

```json
{
  "id": "date_expiry",
  "group": "lot",
  "name": {
    "en": "Expiry date",
    "es": "Fecha de caducidad"
  },
  "definition": {
    "en": "Use-by date for safety (GS1 AI 17). After it, the product cannot be sold.",
    "es": "Fecha límite de consumo por seguridad (GS1 AI 17). Pasada, el producto no se puede vender."
  },
  "type": "date",
  "level": "batch_detail",
  "mappings": {
    "x12": {
      "text": "G62*36; DTM*036",
      "keys": [
        {
          "key": "G62*36:2"
        },
        {
          "key": "DTM*036:2"
        }
      ]
    },
    "edifact": {
      "text": "DTM+36",
      "keys": [
        {
          "key": "DTM+36:1.2"
        }
      ]
    }
  }
}
```

Mapping keys follow a simple format: `SEG:n` or `SEG*QUAL:n` for X12 and `TAG:e.c` or `TAG+QUAL:e.c` for EDIFACT (see `key_format`). In this version the free-text comments of the mappings are in Spanish; names, definitions, notes and code lists are in English and Spanish.

## Examples

All data in [`examples/`](examples/) is **invented**. GLNs and GTINs use the GS1 example company prefix 0614141. You can open the `.edi` files in the free [ware2ware EDI viewer](https://ware2ware.app/edi-viewer/), which checks envelopes, control counts and check digits and explains each segment.

## Status and versioning

w2w 0.1.0 is a **draft**. It follows semantic versioning: fields are added, never redefined. Suggestions, corrections and new mappings are welcome as [issues](https://github.com/ware2ware/w2w-standard/issues) or at contact@ware2ware.app.

## Licence and disclaimer

The w2w standard is published under the [Creative Commons Attribution 4.0 International](LICENSE) licence. You may use, adapt and redistribute it, including commercially, as long as you credit it, for example: *“Based on the w2w standard by ware2ware (CC BY 4.0)”*.

It is provided **as is**, without warranties of any kind. Mappings to other standards are an interpretation for guidance; check them against the official specifications and against what your trading partners actually send before using them in production.

ANSI X12 is a standard of the Accredited Standards Committee X12; UN/EDIFACT of UNECE; EANCOM, GS1 XML, GTIN, GLN and SSCC of GS1; TRADACOMS, Odette and VDA of their respective owners. This repository only references segment and element identifiers and does not reproduce those specifications.
