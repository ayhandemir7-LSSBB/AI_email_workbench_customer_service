# Spreekorb How-to Guide: Returns and Exchanges

Version 1.0 · Valid from 1 Dec 2026 · Owner: Customer Service Operations
*Invented for an Ironhack case study. Spreekorb is not a real company. Not legal advice.*

## How to use this guide
Each procedure tells you what to do in our tools after you have read the customer email and the AI draft. Follow the steps in order and click the link at each step. The AI draft is the reply to the customer; this guide is for you only. Never paste these internal links into a customer reply. If a case does not fit any procedure, ask your team lead before you reply.

## Tools you will use
- **OrderDesk**, find an order, its delivery date and items: https://ops.spreekorb.example/orders/search
- **ReturnHub**, create a prepaid return label: https://ops.spreekorb.example/returns/label
- **ReturnHub**, see the return status and warehouse check: https://ops.spreekorb.example/returns/status
- **ReturnHub**, report a wrong item delivered: https://ops.spreekorb.example/returns/wrong-item
- **ReturnHub**, ask the team lead for a goodwill exception: https://ops.spreekorb.example/returns/exception
- **StockCheck**, see stock and restock dates: https://ops.spreekorb.example/stock/search
- **CaseBoard**, hand a case to the team lead: https://ops.spreekorb.example/cases/new/team-lead

The customer creates a return label in their account: Mein Spreekorb > Bestellungen > Rücksendung. You may use this path in a customer reply. The internal links above are for you only.

## RE-01 Start a return
**Use when:** the customer wants to send an item back and asks how it works.
**Keywords (EN/DE):** return, send back, return form, Rücksendung, zurückschicken, Retoure, Rücksendeformular
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Find the order and the delivery date in OrderDesk: https://ops.spreekorb.example/orders/search
2. Check the window: up to 14 days from delivery (statutory withdrawal) or up to 30 days for unused items in original packaging (goodwill).
3. Check the item is not excluded: opened hygiene products, personalised items and gift cards cannot be returned.
4. If the customer cannot create the label in their account, create it for them in ReturnHub: https://ops.spreekorb.example/returns/label
5. Note in the case that the refund follows after the warehouse check.

**Check the draft:** it explains the steps (Mein Spreekorb > Bestellungen > Rücksendung, drop off at DHL) and that the refund goes to the original payment method after the check. No refund amount.
**Escalate when:** the item is outside the window or excluded. Switch to RE-05.
**Policy:** Policy 4, Policy 5

## RE-02 Exchange for a different size or colour
**Use when:** the customer wants a different size or colour of the same item.
**Keywords (EN/DE):** exchange, wrong size, different colour, Umtausch, falsche Größe, andere Farbe, umtauschen
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Spreekorb has no direct exchange. The customer returns the item (RE-01) and orders the new size or colour.
2. Check in StockCheck whether the wanted size or colour is available: https://ops.spreekorb.example/stock/search
3. If it is out of stock, note the restock date, if StockCheck shows one.
4. Check the return window and exclusions as in RE-01.
5. If the customer cannot create the label, create it in ReturnHub: https://ops.spreekorb.example/returns/label

**Check the draft:** it explains return plus new order and does not promise a reserved item or a restock date you have not checked.
**Escalate when:** the customer asks to keep the item until the new one arrives, or asks for a price match. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 4, Policy 5

## RE-03 Wrong item received
**Use when:** the customer received a different item from the one they ordered.
**Keywords (EN/DE):** wrong item, wrong product, not what I ordered, falscher Artikel, falsches Produkt, nicht bestellt
**Priority and time target:** medium, first reply within 24 hours (Policy 8). Returns and exchanges are never below medium.
**Steps** to follow:
1. Compare the ordered item with the customer's description in OrderDesk: https://ops.spreekorb.example/orders/search
2. Report the wrong item in ReturnHub. This sends a free return label to the customer: https://ops.spreekorb.example/returns/wrong-item
3. Check in StockCheck whether the correct item is in stock: https://ops.spreekorb.example/stock/search
4. If it is in stock, ReturnHub ships it with the next dispatch. If not, note the restock date.
5. Ask the customer for a photo of the item only if the description is unclear.

**Check the draft:** it says a free return label is on its way and the correct item ships once it is in stock. No delivery date you have not checked.
**Escalate when:** the correct item is discontinued. Hand it to the team lead for a refund decision: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 6, Policy 8

## RE-04 Return status
**Use when:** the customer sent an item back and asks whether it arrived or when the refund comes.
**Keywords (EN/DE):** return status, did you receive my return, Rücksendung angekommen, Status Retoure, wann kommt mein Geld
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Open the return in ReturnHub: https://ops.spreekorb.example/returns/status
2. Check the step: in transit, arrived at the warehouse, checked, or refund released.
3. If the refund is released, the typical timing is PayPal 1 to 2 working days and card 3 to 5 working days.
4. If the refund is released but the money has not arrived after that timing, or more than 14 days have passed since the withdrawal, hand over to Billing and Payments (BP-02).

**Check the draft:** it does not confirm a refund amount and does not say the item was checked unless ReturnHub shows it.
**Escalate when:** the return parcel is lost in transit. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 4, Policy 5

## RE-05 Return outside the window or excluded item
**Use when:** the 30-day window has passed, the item is used, or the item is excluded (opened hygiene product, personalised item, gift card).
**Keywords (EN/DE):** return after 30 days, used item, opened, personalised, Rückgabe nach Frist, benutzt, geöffnet, personalisiert, Gutschein
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Confirm the delivery date and the item type in OrderDesk: https://ops.spreekorb.example/orders/search
2. Do not promise a return. Request a goodwill exception from the team lead in ReturnHub: https://ops.spreekorb.example/returns/exception
3. If the item is faulty, it is not a return but a warranty case (2 years). Switch to the Product Support guide, PS-02.

**Check the draft:** it does not say a plain "no" without an alternative (Reply Guardrails, banned phrases) and does not promise an exception.
**Escalate when:** always ask the team lead before any exception.
**Policy:** Policy 4, Policy 6, Reply Guardrails 4

## RE-06 Return label problem
**Use when:** the label does not work, the customer cannot print it, or the label was lost.
**Keywords (EN/DE):** return label not working, cannot print, lost label, Rücksendeetikett, kann nicht drucken, Label verloren
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Check the order and window in OrderDesk: https://ops.spreekorb.example/orders/search
2. Create a new label in ReturnHub and choose "QR code" if the customer has no printer: https://ops.spreekorb.example/returns/label
3. The DHL drop-off point can print the label from the QR code.

**Check the draft:** it says a new label is on its way. It does not repeat the customer's address.
**Escalate when:** the label fails twice. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 4
