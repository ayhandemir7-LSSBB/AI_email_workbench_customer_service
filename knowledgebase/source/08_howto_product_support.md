# Spreekorb How-to Guide: Product Support

Version 1.0 · Valid from 1 Dec 2026 · Owner: Customer Service Operations
*Invented for an Ironhack case study. Spreekorb is not a real company. Not legal advice.*

## How to use this guide
Each procedure tells you what to do in our tools after you have read the customer email and the AI draft. Follow the steps in order and click the link at each step. The AI draft is the reply to the customer; this guide is for you only. Never paste these internal links into a customer reply. If a case does not fit any procedure, ask your team lead before you reply.

## Tools you will use
- **OrderDesk**, find an order, the item and the delivery date: https://ops.spreekorb.example/orders/search
- **ProductDesk**, send the customer a photo upload link: https://ops.spreekorb.example/products/photo-request
- **ProductDesk**, open a damage or defect case: https://ops.spreekorb.example/products/defect-case
- **ProductDesk**, find the manual and setup guide: https://ops.spreekorb.example/products/manuals
- **ProductDesk**, check known product issues: https://ops.spreekorb.example/products/known-issues
- **ProductDesk**, order missing or spare parts: https://ops.spreekorb.example/products/spare-parts
- **StatusPage**, see website and app outages: https://ops.spreekorb.example/status
- **ITDesk**, report a website or app bug: https://ops.spreekorb.example/it/new
- **CaseBoard**, hand a case to the team lead: https://ops.spreekorb.example/cases/new/team-lead
- **CaseBoard**, report a product safety risk: https://ops.spreekorb.example/cases/new/product-safety

Product use and care advice comes only from the manual. Never give your own advice on how to use, repair or clean a product.

## PS-01 Item damaged on arrival
**Use when:** the item arrived broken, scratched or with damaged packaging.
**Keywords (EN/DE):** arrived damaged, broken, scratched, damaged parcel, beschädigt angekommen, kaputt, zerkratzt, Verpackung beschädigt
**Priority and time target:** high, first reply within 12 hours (Policy 8).
**Steps** to follow:
1. Find the order and the item in OrderDesk: https://ops.spreekorb.example/orders/search
2. Send the customer a photo upload link for two photos, one of the item and one of the packaging: https://ops.spreekorb.example/products/photo-request
3. When the photos arrive, open a damage case in ProductDesk: https://ops.spreekorb.example/products/defect-case
4. Ask the team lead to approve repair, replacement or refund in the case.
5. Do not ask the customer to send the item back before the team lead decides.

**Check the draft:** it asks for two photos and says we will then offer a solution. It does not promise replacement or refund yet.
**Escalate when:** the damage could hurt someone (sharp edges, broken glass, electrical parts). Switch to PS-06.
**Policy:** Policy 6, Policy 8

## PS-02 Item defective after use (warranty)
**Use when:** the item stopped working or shows a fault after some use, within 2 years of delivery.
**Keywords (EN/DE):** stopped working, defective, faulty, warranty, funktioniert nicht mehr, defekt, Gewährleistung, Garantie
**Priority and time target:** high if the customer cannot use the item now, otherwise medium (Policy 8).
**Steps** to follow:
1. Check the delivery date in OrderDesk. The statutory warranty is 2 years from delivery: https://ops.spreekorb.example/orders/search
2. Check whether the fault is a known issue with a fix: https://ops.spreekorb.example/products/known-issues
3. Send a photo upload link for the item and the fault: https://ops.spreekorb.example/products/photo-request
4. Open a defect case in ProductDesk and ask the team lead to approve repair, replacement or refund: https://ops.spreekorb.example/products/defect-case

**Check the draft:** it does not guess the cause of the fault and does not promise a specific solution.
**Escalate when:** the delivery was more than 2 years ago, or the fault could be a safety risk (PS-06).
**Policy:** Policy 6, Policy 8

## PS-03 How-to or setup question
**Use when:** the customer asks how to use, set up, assemble, clean or care for a product.
**Keywords (EN/DE):** how to use, setup, assembly, instructions, care, Anleitung, Aufbau, Bedienung, Pflege, wie benutze ich
**Priority and time target:** low, first reply within 24 hours (Policy 8).
**Steps** to follow:
1. Find the exact item in OrderDesk: https://ops.spreekorb.example/orders/search
2. Open the manual for that item in ProductDesk: https://ops.spreekorb.example/products/manuals
3. Find the section that answers the question and copy its title and page number into the reply.
4. If the manual does not answer it, do not improvise. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead

**Check the draft:** the AI draft never gives product use or care advice. Add the manual section yourself before you approve, or the reply is incomplete.
**Escalate when:** the manual does not cover the question.
**Policy:** Policy 1, Policy 8, Policy 10

## PS-04 Missing parts
**Use when:** a part, screw, cable or accessory is missing from the delivery.
**Keywords (EN/DE):** missing part, incomplete delivery, screws missing, Teil fehlt, unvollständig, Schrauben fehlen, Zubehör fehlt
**Priority and time target:** medium, or high if the item cannot be used without the part (Policy 8).
**Steps** to follow:
1. Check the item and its parts list in ProductDesk: https://ops.spreekorb.example/products/manuals
2. Order the missing part free of charge in ProductDesk: https://ops.spreekorb.example/products/spare-parts
3. If the part is not available as a spare part, open a defect case: https://ops.spreekorb.example/products/defect-case

**Check the draft:** it does not promise a delivery date for the part unless ProductDesk shows one.
**Escalate when:** the part is not available. Hand it to the team lead: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 6, Policy 8

## PS-05 Website or app problem
**Use when:** the customer cannot use the website, the app, the checkout or the customer account because of an error.
**Keywords (EN/DE):** website error, app not working, checkout problem, Fehlermeldung, App funktioniert nicht, Website Fehler, Kasse
**Priority and time target:** critical if many customers are blocked (outage), otherwise medium (Policy 8).
**Steps** to follow:
1. Check StatusPage for a known outage: https://ops.spreekorb.example/status
2. If there is an outage, note the incident number. Do not promise a fix time.
3. If there is no outage, report the bug in ITDesk with the device, browser and error message: https://ops.spreekorb.example/it/new
4. If the problem is a login, use the Customer Service guide, CS-05.

**Check the draft:** it does not ask for passwords and does not promise when the problem will be fixed.
**Escalate when:** StatusPage shows nothing but several customers report the same error. Hand it to the team lead at once: https://ops.spreekorb.example/cases/new/team-lead
**Policy:** Policy 8

## PS-06 Safety concern or injury
**Use when:** the product could hurt someone or already did: overheating, burning smell, sparks, sharp parts, injury.
**Keywords (EN/DE):** dangerous, overheating, burning smell, injury, unsafe, gefährlich, überhitzt, Brandgeruch, verletzt, Sicherheitsrisiko
**Priority and time target:** critical, first reply within 4 hours (Policy 8).
**Steps** to follow:
1. Report the safety risk in CaseBoard at once: https://ops.spreekorb.example/cases/new/product-safety
2. Inform the team lead immediately, in the case and by phone: https://ops.spreekorb.example/cases/new/team-lead
3. Do not give use, repair or health advice. Do not comment on fault or liability.
4. Approve the short holding reply only.

**Check the draft:** the reason starts with "Escalate to" and the reply says the team will take over. It must not say the product is safe or unsafe.
**Escalate when:** always. This case is never handled alone.
**Policy:** Policy 8, Policy 9, Reply Guardrails 3
