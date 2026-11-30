# Spreekorb How-to Guide: Billing and Payments

Version 1.0 · Valid from 1 Dec 2026 · Owner: Billing team
*Invented for an Ironhack case study. Spreekorb is not a real company. Not legal advice.*

## How to use this guide
Each procedure tells you what to do in our tools after you have read the customer email and the AI draft. Follow the steps in order and click the link at each step. The AI draft is the reply to the customer; this guide is for you only. Never paste these internal links into a customer reply. If a case does not fit any procedure, ask your team lead before you reply.

## Tools you will use
- **OrderDesk**, find an order and its payment method: https://ops.spreekorb.example/orders/search
- **PayDesk**, see all payments for an order: https://ops.spreekorb.example/payments/search
- **PayDesk**, report a double charge: https://ops.spreekorb.example/payments/duplicate-charge
- **PayDesk**, see the refund status: https://ops.spreekorb.example/payments/refund-status
- **PayDesk**, resend an invoice: https://ops.spreekorb.example/payments/invoice-resend
- **PayDesk**, request a corrected invoice (name or address only): https://ops.spreekorb.example/payments/invoice-correction
- **ReturnHub**, see the return status and warehouse check: https://ops.spreekorb.example/returns/status
- **CaseBoard**, hand a case to the team lead: https://ops.spreekorb.example/cases/new/team-lead
- **CaseBoard**, open a dispute, chargeback or fraud case: https://ops.spreekorb.example/cases/new/billing

Never ask for or repeat full card numbers, IBANs or passwords. Never change an invoice amount. Never confirm a refund amount before the warehouse check is complete.

## BP-01 Double charge
**Use when:** the customer says they were charged twice for one order.
**Keywords (EN/DE):** charged twice, double charge, double payment, doppelt abgebucht, doppelte Zahlung, zweimal belastet
**Priority and time target:** high, first reply within 12 hours (money at risk, Policy 8).
**Steps** to follow:
1. Find the order and the payment method in OrderDesk: https://ops.spreekorb.example/orders/search
2. Check all payments for the order in PayDesk: https://ops.spreekorb.example/payments/search
3. If PayDesk shows two captured payments, report the double charge: https://ops.spreekorb.example/payments/duplicate-charge
4. If PayDesk shows one capture and one pending authorisation, note that the pending amount is released by the bank or PayPal. Do not promise a date.
5. Copy the PayDesk case number into the case note.

**Check the draft:** it says we are checking the payments and names the next step. It does not state an amount or promise a refund before PayDesk confirms the double charge.
**Escalate when:** the customer already opened a chargeback with the bank. Switch to BP-06.
**Policy:** Policy 5, Policy 7, Policy 8

## BP-02 Refund overdue
**Use when:** the customer is waiting for a refund longer than the stated time.
**Keywords (EN/DE):** refund not received, refund overdue, where is my money, Erstattung fehlt, Geld nicht zurück, Rückerstattung überfällig
**Priority and time target:** high if the refund is past the stated time, first reply within 12 hours (Policy 8).
**Steps** to follow:
1. Check the return and the warehouse check in ReturnHub: https://ops.spreekorb.example/returns/status
2. Check the refund status in PayDesk: https://ops.spreekorb.example/payments/refund-status
3. If the refund is not released and the item was checked, release it from PayDesk or ask the team lead: https://ops.spreekorb.example/cases/new/team-lead
4. If it is released, compare the date with the typical timing: PayPal 1 to 2 working days, card 3 to 5 working days, Klarna per the provider.
5. If the return has not arrived at the warehouse, check RE-04 in the Returns and Exchanges guide.

**Check the draft:** it does not confirm an amount and does not say the refund was sent unless PayDesk shows it.
**Escalate when:** the refund is more than 14 days past the withdrawal. Hand it to the team lead at once: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 5, Policy 8

## BP-03 Resend an invoice
**Use when:** the customer did not receive the invoice or cannot find it.
**Keywords (EN/DE):** invoice, send invoice again, receipt, Rechnung, Rechnung erneut senden, Beleg, Quittung
**Priority and time target:** medium, first reply within 24 hours (Policy 8). Invoices are never below medium.
**Steps** to follow:
1. Find the order in OrderDesk: https://ops.spreekorb.example/orders/search
2. Resend the invoice PDF to the email address on the order in PayDesk: https://ops.spreekorb.example/payments/invoice-resend
3. Never send it to a different email address than the one on the order.

**Check the draft:** it says the invoice is also in the customer account as PDF. It does not repeat the invoice amount.
**Escalate when:** the customer asks to send it to another email address. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 7, Reply Guardrails 1

## BP-04 Invoice correction (name or address)
**Use when:** the customer needs a different name, company name or billing address on the invoice.
**Keywords (EN/DE):** wrong name on invoice, company invoice, billing address, Rechnung korrigieren, Firmenrechnung, Rechnungsadresse
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Find the order in OrderDesk: https://ops.spreekorb.example/orders/search
2. Request the corrected invoice in PayDesk. Only name, company name and address can change: https://ops.spreekorb.example/payments/invoice-correction
3. Never change the amount, the items or the VAT on an invoice.

**Check the draft:** it says the corrected invoice follows by email. It does not promise a changed amount.
**Escalate when:** the customer asks to change the amount, items or VAT. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 7

## BP-05 Payment method problem
**Use when:** the payment failed, the customer asks which methods we accept, or has a question about a Klarna invoice.
**Keywords (EN/DE):** payment failed, payment method, Klarna, PayPal problem, Zahlung fehlgeschlagen, Zahlungsart, Klarna Rechnung
**Priority and time target:** medium, or high if the customer cannot complete an order now (Policy 8).
**Steps** to follow:
1. Check the order and the payment attempts in PayDesk: https://ops.spreekorb.example/payments/search
2. Accepted methods are PayPal, credit card, Klarna invoice and Apple Pay.
3. For a failed payment, note the error shown in PayDesk. Do not ask for card numbers.
4. For Klarna invoice questions (due date, reminder), the customer contacts Klarna. Note this in the case.

**Check the draft:** it does not ask for card numbers, IBANs or passwords.
**Escalate when:** several payment attempts fail for the same customer. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 7, Reply Guardrails 1

## BP-06 Payment dispute, chargeback or fraud suspicion
**Use when:** the customer disputes a payment, opened a chargeback with the bank, or you suspect fraud.
**Keywords (EN/DE):** chargeback, dispute, unauthorised payment, fraud, Rückbuchung, Zahlung angefochten, Betrug, nicht autorisiert
**Priority and time target:** high, first reply within 12 hours (Policy 8).
**Steps** to follow:
1. Do not discuss the dispute in detail and do not refund outside the dispute process.
2. Open a case for the Billing team in CaseBoard: https://ops.spreekorb.example/cases/new/billing
3. Attach the customer email and the PayDesk payment record: https://ops.spreekorb.example/payments/search
4. Approve the short holding reply only.

**Check the draft:** the reason starts with "Escalate to" and the reply says the Billing team will take over. No admission of fault.
**Escalate when:** always. This case is never handled alone.
**Policy:** Policy 7, Policy 9
