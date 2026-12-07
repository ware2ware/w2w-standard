# Common pitfalls when mapping warehouse messages

_Generated from `w2w-standard.json`. Do not edit by hand._ [Back to the README](../../README.md)

## EDIFACT does not tell the relationship apart

_Message_

DESADV, RECADV and INSDES have the same structure between buyer and seller as between manufacturer and 3PL. The w2w message is decided by direction and by the NAD segments (DE, GO, WH versus BY, SU).

## NAD+BY used as the depositor

_Parties_

Many 3PLs receive the depositor as NAD+BY or OB. It clashes with the buyer of the goods; the contract fixes which role it is.

## X12 “Warehouse Lot Number”

_Batch_

Element 451 is assigned by the warehouse and allows 12 characters, but it is often used for the manufacturer's batch (which allows 20 in GS1).

## A document date that is not one

_Dates_

X12 W06-03 is the actual despatch date and W17-02 the receipt date; UNB S004 is the interchange date.

## 12-digit case UPC

_Item_

W01-03, W12-06, W07-03 only accept a 12-digit UPC; an EAN-13 or GTIN-14 goes in the qualifier/ID pair (EN, UK).

## One element, two fields

_Packaging_

X12 W01-12 “Pallet Block and Tiers”: 3 digits of cases per layer + 3 of layers per pallet.

## X12 element 514 mixes two things

_Document_

F/X/N is scope; C/P/B/O/S is transaction type.

## Implicit sign in the 947

_Movements_

W19-02 has no sign: the reason gives it (06 subtracts, 56 adds; 05 holds, 55 releases).

## Stock and movements in the same INVRPT

_Movements_

QTY+145 is stock on hand; QTY+156 is a movement with INV 4501 (direction). In w2w they are two messages.

## Use-by versus best-before

_Product dates_

DTM+36 / AI 17 versus DTM+361 / AI 15. X12 has no qualifier of its own for best-before.

## Arrival versus receipt

_Dates_

DTM+178 actual arrival, DTM+50 booked receipt, G62*19 end of unloading, DTM+132 estimated arrival.

## Ordered versus instructed

_Quantities_

QTY+21 is the buyer's order quantity; QTY+113 is the quantity instructed to ship.

## X12 units versus Rec 20

_Units_

X12 EA/CA/PL/KG/LB (355) versus Rec 20 C62/H87, XCS, XPX, KGM, LBR. Temperature FA/CE.

## Item code without an owner

_Item_

The same item has a depositor, a warehouse and a buyer code. Without the scheme they cannot be matched.

## No time zone

_Dates_

X12 G62 and EDIFACT DTM (formats 102/203) carry no zone: the warehouse zone is applied.

## Duplicated delivery point

_Parties_

EANCOM prefers NAD+DP; others send NAD+ST or LOC+7. All three are ship_to.
