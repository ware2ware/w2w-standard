# Examples / Ejemplos

All data here is invented. GLNs and GTINs use the GS1 example company prefix 0614141 and have valid check digits. / Todos los datos son inventados. Los GLN y GTIN usan el prefijo de ejemplo de GS1 0614141 y tienen dígitos de control válidos.

| Folder | Source file | w2w message |
|---|---|---|
| [`outbound-order/`](outbound-order/) | X12 940 | `outbound_order` |
| [`outbound-confirmation/`](outbound-confirmation/) | X12 945 | `outbound_confirmation` |
| [`inbound-confirmation/`](inbound-confirmation/) | EANCOM RECADV | `inbound_confirmation` |

Each `w2w.json` shows the same content as the source file in w2w fields: a `header`, the `parties`, the `lines`, and the `conversions` applied (units, dates, roles). This layout is **illustrative**: version 0.1 defines the fields, not a mandatory file format.

Cada `w2w.json` muestra el mismo contenido que el fichero de origen en campos w2w: cabecera (`header`), interlocutores (`parties`), líneas (`lines`) y las conversiones aplicadas (`conversions`: unidades, fechas, roles). La forma del fichero es **orientativa**: la versión 0.1 define los campos, no un formato de fichero obligatorio.

Open the `.edi` files in the free EDI viewer: <https://ware2ware.app/edi-viewer/> · Ábrelos en el visor EDI gratuito: <https://ware2ware.app/visor-edi/>
