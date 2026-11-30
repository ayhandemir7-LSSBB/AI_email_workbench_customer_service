# Spreekorb How-to Guide: Customer Service

Version 1.0 · Valid from 1 Dec 2026 · Owner: Customer Service Operations
*Invented for an Ironhack case study. Spreekorb is not a real company. Not legal advice.*

## How to use this guide
Each procedure tells you what to do in our tools after you have read the customer email and the AI draft. Follow the steps in order and click the link at each step. The AI draft is the reply to the customer; this guide is for you only. Never paste these internal links into a customer reply. If a case does not fit any procedure, ask your team lead before you reply.

## Tools you will use
- **OrderDesk**, find an order and its status: https://ops.spreekorb.example/orders/search
- **OrderDesk**, cancel an order: https://ops.spreekorb.example/orders/cancel
- **OrderDesk**, change a delivery address: https://ops.spreekorb.example/orders/address
- **ParcelTrack**, see the DHL tracking history: https://ops.spreekorb.example/parcels/track
- **ParcelTrack**, open a DHL investigation: https://ops.spreekorb.example/parcels/investigation
- **AccountAdmin**, find a customer account: https://ops.spreekorb.example/accounts/search
- **AccountAdmin**, send a password reset link: https://ops.spreekorb.example/accounts/reset-link
- **CaseBoard**, hand a case to the team lead: https://ops.spreekorb.example/cases/new/team-lead
- **CaseBoard**, hand a case to the Data Protection Officer: https://ops.spreekorb.example/cases/new/dpo
- **CaseBoard**, hand a case to the Legal team: https://ops.spreekorb.example/cases/new/legal
- **CaseBoard**, hand a case to the Communications team: https://ops.spreekorb.example/cases/new/comms
- **FeedbackLog**, record praise or a service complaint: https://ops.spreekorb.example/feedback/new

## CS-01 Order status question
**Use when:** the customer asks where the order is or when it arrives, and the parcel is not overdue.
**Keywords (EN/DE):** order status, where is my order, Bestellstatus, wo ist meine Bestellung, Lieferzeit
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Look up the order number in OrderDesk: https://ops.spreekorb.example/orders/search
2. Check the status: not yet dispatched, dispatched, or delivered.
3. If dispatched, open the tracking history in ParcelTrack: https://ops.spreekorb.example/parcels/track
4. If the last tracking update is 5 or more working days old, switch to CS-02.
5. Add the current status and the expected delivery window (Germany 1 to 3 working days after dispatch, Austria and the Netherlands 3 to 5) to the reply.

**Check the draft:** it has an [order number] or [date] placeholder where you must fill in the real fact. Replace it before you approve.
**Escalate when:** the order is not found under the number or email address. Hand it to the team lead in CaseBoard: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 2, Policy 8

## CS-02 Late delivery or no tracking update
**Use when:** the parcel is overdue or the tracking has not changed for 5 or more working days.
**Keywords (EN/DE):** late delivery, no tracking update, parcel missing, Lieferung verspätet, Sendungsverfolgung, kein Update, Paket nicht angekommen
**Priority and time target:** medium, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Open the order in OrderDesk: https://ops.spreekorb.example/orders/search
2. Check the tracking history in ParcelTrack: https://ops.spreekorb.example/parcels/track
3. If there is no update for 5 or more working days, open a DHL investigation: https://ops.spreekorb.example/parcels/investigation
4. Copy the investigation number into the case note.
5. Set a follow-up reminder for 3 working days in the investigation form, so you update the customer on time.

**Check the draft:** it says we will update the customer within 3 working days. It must not promise a delivery date or a replacement.
**Escalate when:** DHL confirms the parcel is lost. Hand it to the team lead for a replacement or refund decision: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 2, Policy 8

## CS-03 Cancellation before dispatch
**Use when:** the customer wants to cancel an order.
**Keywords (EN/DE):** cancel order, cancellation, Bestellung stornieren, Stornierung, widerrufen vor Versand
**Priority and time target:** medium, first reply within 24 hours. Act fast: same-day dispatch starts for orders placed before 14:00.
**Steps** to follow:
1. Open the order in OrderDesk and check the status: https://ops.spreekorb.example/orders/search
2. If it is not dispatched, cancel it in OrderDesk: https://ops.spreekorb.example/orders/cancel
3. Check that the status changed to "Cancelled". The refund then goes to the original payment method by itself.
4. If it is already dispatched, do not cancel. The customer can refuse the parcel or return it (see the Returns and Exchanges guide, RE-01).

**Check the draft:** it does not confirm the cancellation before you have checked the status. Edit the draft once you know the result.
**Escalate when:** the cancel button is blocked or the order is split into several parcels. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 3, Policy 4, Policy 5

## CS-04 Delivery address change
**Use when:** the customer wants to change the delivery address of an open order.
**Keywords (EN/DE):** change address, wrong address, Adresse ändern, Lieferadresse falsch
**Priority and time target:** medium, first reply within 24 hours.
**Steps** to follow:
1. Open the order in OrderDesk: https://ops.spreekorb.example/orders/search
2. If it is not dispatched, change the address in OrderDesk: https://ops.spreekorb.example/orders/address
3. If it is dispatched, check in ParcelTrack whether DHL still allows a redirect: https://ops.spreekorb.example/parcels/track
4. Do not repeat the full address in the reply. Confirm only that the change was made.

**Check the draft:** it does not repeat the customer's address, phone number or other personal data (Reply Guardrails, data protection).
**Escalate when:** the change is not possible and the customer refuses the parcel. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 2, Policy 3

## CS-05 Account access or login problem
**Use when:** the customer cannot log in, forgot the password or did not receive the reset email.
**Keywords (EN/DE):** cannot log in, password reset, account locked, Login geht nicht, Passwort vergessen, Konto gesperrt
**Priority and time target:** high if the customer cannot use an open order now, otherwise medium (Policy 8).
**Steps** to follow:
1. Find the account by the email address the customer wrote from: https://ops.spreekorb.example/accounts/search
2. Send a password reset link from AccountAdmin: https://ops.spreekorb.example/accounts/reset-link
3. Never ask for or send a password, PIN or ID document number.
4. If the email address does not match any account, ask the customer for the order number instead.

**Check the draft:** it does not ask for a password or other secret data.
**Escalate when:** you suspect someone else is using the account. Hand it to the team lead at once: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 8, Reply Guardrails 1

## CS-06 Data protection request (access, deletion or correction)
**Use when:** the customer asks for a copy of their data, asks us to delete their data or account, or asks for a correction under GDPR.
**Keywords (EN/DE):** delete my data, GDPR request, data access, Daten löschen, Auskunft, DSGVO, Konto löschen
**Priority and time target:** critical, first reply within 4 hours (Policy 8).
**Steps** to follow:
1. Do not answer the content of the request and do not delete anything yourself.
2. Open a case for the Data Protection Officer in CaseBoard: https://ops.spreekorb.example/cases/new/dpo
3. Attach the customer email to the case.
4. Forward the email to datenschutz@spreekorb.example.
5. Approve the short holding reply only.

**Check the draft:** the reason starts with "Escalate to" and the reply is a short holding reply. It must not confirm a deletion or list any data.
**Escalate when:** always. This case is never handled alone.
**Policy:** Policy 8, Policy 9, Reply Guardrails 1

## CS-07 Legal threat or lawyer letter
**Use when:** the customer threatens legal action, mentions a lawyer or sends a lawyer letter.
**Keywords (EN/DE):** lawyer, legal action, sue, Anwalt, rechtliche Schritte, Klage, Abmahnung
**Priority and time target:** critical, first reply within 4 hours (Policy 8).
**Steps** to follow:
1. Do not comment on fault, liability or the legal claim.
2. Open a case for the Legal team in CaseBoard: https://ops.spreekorb.example/cases/new/legal
3. Attach the customer email and the order number, if there is one.
4. If the email also asks about an order, note it in the case. Legal decides what we answer.
5. Approve the short holding reply only.

**Check the draft:** the reason starts with "Escalate to" and the reply says the right team will take over. No admission of fault, no legal advice.
**Escalate when:** always. This case is never handled alone.
**Policy:** Policy 8, Policy 9, Reply Guardrails 3

## CS-08 Thanks, feedback or service complaint
**Use when:** the customer says thank you, gives feedback, or complains about our service (not about a product).
**Keywords (EN/DE):** thank you, great service, feedback, complaint about service, Danke, Lob, Beschwerde, schlechter Service
**Priority and time target:** very low for thanks, medium for a complaint (Policy 8).
**Steps** to follow:
1. Record the feedback in FeedbackLog, so it reaches the team lead's weekly review: https://ops.spreekorb.example/feedback/new
2. Choose the type: praise or complaint. Do not record any agent name.
3. For a complaint, check whether an open order is behind it (CS-01 or CS-02) and solve that first.
4. If the customer threatens to post on social media or mentions the press, hand it to Communications: https://ops.spreekorb.example/cases/new/comms

**Check the draft:** for thanks, a short and warm reply is enough. For a complaint, one apology at most and a clear next step.
**Escalate when:** press or social media is mentioned, or the same complaint comes back a third time.
**Policy:** Policy 8, Policy 9
