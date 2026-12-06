# -*- coding: utf-8 -*-
"""Batch 1: rewritten Research Notes #1-#5."""

BATCH1 = {}

BATCH1["verify-research-peptide-supplier"] = {
    "slug": "verify-research-peptide-supplier",
    "kicker": "Supplier qualification",
    "title": "How to Verify a Research Peptide Supplier: A 12-Point Due-Diligence Checklist",
    "h1": "How to verify a research peptide supplier: a due-diligence checklist",
    "description": "A buyer-side due-diligence checklist for research peptide suppliers: legal entity, lot-specific COA, HPLC/MS, pack identity, traceability and red flags.",
    "summary": "A peptide supplier is only as reliable as the documents it can tie to a specific lot. This checklist turns supplier verification into twelve evidence-based checks that can be completed before the first purchase order.",
    "rich": True,
    "intro": [
        "Supplier verification is not a brand impression. It is the process of establishing whether a supplier can identify a product, control a batch and provide records that match the pack being sold.",
        "The twelve checks below are written for laboratory buyers, procurement teams and QA reviewers. They can be applied to a catalogue supplier, a trading company or a manufacturing partner.",
    ],
    "sections": [
        ("Start with the legal entity, not the catalogue", [
            "The first check is whether the seller is a identifiable legal entity. A website can display a brand, a product list and a certificate without making clear which company is contracting, issuing the invoice or releasing the batch. Ask for the registered legal name, the operating address, the registration or company number where available, and the name that will appear on the proforma invoice.",
            "The legal name should be consistent across the quotation, invoice, COA, SDS and shipping documents. If the website brand differs from the contracting entity, the relationship should be explained in writing. This is not a paperwork formality: it determines who is responsible for the specification, the claim and the batch record.",
        ], """<table class="data-table">
<thead><tr><th>Entity check</th><th>What to request</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Legal name</td><td>Registered company name and trading name</td><td>Identifies the contracting party</td></tr>
<tr><td>Address</td><td>Operating or registered address</td><td>Supports vendor onboarding and import documents</td></tr>
<tr><td>Registration</td><td>Company number or equivalent, if public</td><td>Helps resolve name ambiguity</td></tr>
<tr><td>Bank details</td><td>Account name matching the contracting entity</td><td>Reduces payment and fraud risk</td></tr>
</tbody></table>"""),
        ("The 12-point verification matrix", [
            "Use the matrix as a pass/fail record, not as a marketing score. A supplier can answer most questions verbally and still fail the check if the evidence cannot be produced for the exact product and pack.",
        ], """<table class="data-table">
<thead><tr><th>#</th><th>Check</th><th>Evidence to ask for</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>1</td><td>Legal entity</td><td>Registered name, address and invoice identity</td><td>Establishes who is accountable</td></tr>
<tr><td>2</td><td>Product identity</td><td>Name, CAS or sequence, formula, molecular weight</td><td>Prevents a name-only match</td></tr>
<tr><td>3</td><td>Specification</td><td>Written specification with test methods and limits</td><td>Defines what is being bought</td></tr>
<tr><td>4</td><td>Lot COA</td><td>Certificate tied to the quoted lot, not a generic example</td><td>Connects the document to the material</td></tr>
<tr><td>5</td><td>HPLC record</td><td>Chromatogram, method, wavelength and integration</td><td>Supports the purity result</td></tr>
<tr><td>6</td><td>MS identity</td><td>Spectrum and expected molecular mass</td><td>Supports identity, not purity alone</td></tr>
<tr><td>7</td><td>Pack identity</td><td>SKU, fill weight, vial count and label</td><td>Prevents kit-versus-bulk confusion</td></tr>
<tr><td>8</td><td>Storage</td><td>Storage and shipping statement for the exact format</td><td>Protects the material after release</td></tr>
<tr><td>9</td><td>SDS</td><td>Current safety data sheet for the product</td><td>Supports laboratory handling review</td></tr>
<tr><td>10</td><td>Traceability</td><td>Lot number, batch record or release reference</td><td>Enables complaint and recall investigation</td></tr>
<tr><td>11</td><td>Commercial scope</td><td>MOQ, lead time, Incoterm, currency and validity</td><td>Makes the quote executable</td></tr>
<tr><td>12</td><td>Use boundary</td><td>Research-use statement on page, label and terms</td><td>Keeps the purchase within scope</td></tr>
</tbody></table>"""),
        ("Documents that must match the SKU", [
            "A common verification failure is a COA that is technically valid but belongs to a different product, pack or lot. Before accepting the document, compare the product name, CAS or sequence, fill weight, vial count, lot number and release date with the quotation and the label. If any identifier differs, quarantine the material until the discrepancy is resolved.",
            "For a blend, ask for component-level identity and the blend ratio. For a bulk powder, ask for the net weight and packaging specification. For a product with more than one format, such as a lyophilized powder and a liquid configuration, make sure the COA and the storage statement refer to the format being purchased.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Must match</th><th>Common mismatch</th></tr></thead>
<tbody>
<tr><td>Quotation</td><td>Product, SKU, pack size, quantity, Incoterm</td><td>Price per kit versus price per vial</td></tr>
<tr><td>COA</td><td>Lot, product identity, specification, result</td><td>Generic certificate with no lot</td></tr>
<tr><td>HPLC</td><td>Method, wavelength, integration, sample</td><td>Chromatogram from another method</td></tr>
<tr><td>SDS</td><td>Product name and form</td><td>Outdated or unrelated SDS</td></tr>
<tr><td>Label</td><td>Product, fill, lot, storage, RUO statement</td><td>Missing lot or research-use wording</td></tr>
</tbody></table>"""),
        ("What a first-order verification should look like", [
            "A practical sequence is: request the specification and current lot documents; compare them with the product page; ask one technical question that requires the supplier to interpret its own record; then place a small order and inspect the label and packing against the documents.",
            "The technical question matters. A supplier that can explain why an HPLC method was chosen, what the MS charge states imply or why a water-content result affects net mass is demonstrating control of the specification. A supplier that can only forward a certificate is not.",
        ], """<table class="data-table">
<thead><tr><th>Stage</th><th>Action</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>Desktop review</td><td>Check entity, product identity and specification</td><td>Documents agree with the product page</td></tr>
<tr><td>Technical review</td><td>Ask about method, lot and pack</td><td>Answers are specific and consistent</td></tr>
<tr><td>Sample or small order</td><td>Compare label, COA and packing</td><td>Every identifier matches</td></tr>
<tr><td>Incoming inspection</td><td>Record lot, condition and documents</td><td>No unresolved discrepancy</td></tr>
</tbody></table>"""),
        ("Red flags and how to respond", [
            "Treat a missing lot number, an unstated method, an inconsistent unit or a COA that cannot be tied to the pack as a documentation finding. Ask for the missing record once, in writing. If the supplier cannot explain the gap, the issue is not cosmetic; it is a limit on the supplier's ability to support a technical purchase.",
            "Price is not a substitute for evidence. A low quote can be entirely legitimate, but it should still survive the same twelve checks. The correct response to a red flag is to pause the order, not to negotiate around the missing record.",
        ], """<table class="data-table">
<thead><tr><th>Red flag</th><th>What it may indicate</th><th>Buyer response</th></tr></thead>
<tbody>
<tr><td>No unique lot number</td><td>Document is not batch-specific</td><td>Request the lot record before payment</td></tr>
<tr><td>No method or unit</td><td>Result cannot be interpreted or compared</td><td>Ask for method and unit in writing</td></tr>
<tr><td>COA differs from label</td><td>Pack or document mix-up</td><td>Quarantine and resolve before use</td></tr>
<tr><td>Every product has the same COA</td><td>Generic document</td><td>Request product-specific records</td></tr>
<tr><td>No research-use statement</td><td>Claim or label inconsistency</td><td>Do not rely on the product for RUO work</td></tr>
</tbody></table>"""),
        ("How to document the verification", [
            "Write the result as a short supplier-qualification note: the entity checked, the product and pack reviewed, the documents received, the questions asked and the open findings. This note is more useful than a folder of PDFs because it records what was actually verified.",
            "Attach the lot COA, a sample chromatogram and the label photo. If a document was not available, state that explicitly instead of leaving the field blank. A documented gap is easier to manage than an implied approval.",
            "The note should be short enough that a colleague can review it in a few minutes. A one-page summary with links to the underlying documents is more useful than a long narrative that repeats the certificate.",
        ], """<table class="data-table">
<thead><tr><th>Record</th><th>What to capture</th><th>Owner</th></tr></thead>
<tbody>
<tr><td>Entity check</td><td>Legal name, address and invoice identity</td><td>Procurement</td></tr>
<tr><td>Technical check</td><td>Specification, COA, HPLC/MS and SDS</td><td>QA or technical reviewer</td></tr>
<tr><td>Pack check</td><td>SKU, fill, vial count and label</td><td>Receiving</td></tr>
<tr><td>Open findings</td><td>Missing records and agreed actions</td><td>Buyer</td></tr>
</tbody></table>"""),
        ("Re-verification on repeat orders", [
            "A supplier that passed once is not automatically verified for the next lot. Re-check the lot number, the COA revision, the label and any change in pack or specification. The depth of the re-check can be lower, but the lot link cannot be skipped.",
            "If the supplier changes the synthesis site, fill site, analytical method or specification, treat the change as a new review trigger. Ask for the change notice and the supporting data before the next order is released.",
            "A practical example is a supplier that changes the vial or closure without changing the product code. The molecule may be identical, but the fill, the label and the storage statement can change. Re-verification should catch that before the material is used.",
        ]),
        ("A decision rule for a first order", [
            "A supplier passes the first-order review when the legal entity, product identity, specification, lot COA and pack identity are consistent and the supplier can answer one method-level question. A supplier fails when the records cannot be tied to the quoted pack, even if the catalogue looks complete.",
            "Use the same rule for a second order. The fact that a supplier passed once does not prove that the next lot will be documented to the same standard. Re-check the lot, the label and the COA on receipt.",
            "A pass is not a permanent status. It is a decision for a defined product, pack and lot, and it should be reviewed when any of those change. Record the review date so the next buyer knows when the evidence was last checked.",
        ]),
    ],
    "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
    "faqs": [
        ("What is the minimum documentation for a first peptide order?", "At minimum, a lot-specific COA and an identity record. For technical work, request the HPLC chromatogram, MS spectrum and SDS for the exact SKU and lot."),
        ("Should I trust a catalogue purity figure?", "No. The catalogue figure is a specification target. The lot COA is the measured result for the batch, and it should identify the method and the unit."),
        ("How do I verify a supplier's legal entity?", "Ask for the registered legal name, operating address and the name that will appear on the proforma invoice. Check that the same name appears on the COA, SDS and shipping documents."),
        ("What if the supplier cannot provide a lot number?", "Ask for the missing record once in writing. If it cannot be provided, treat the documentation as incomplete and do not accept the material for a technical program."),
        ("Is a generic COA acceptable?", "A generic certificate is not a lot-specific release record. Ask for the COA for the exact product, lot and pack being quoted."),
        ("How do I check a blend supplier?", "Request component-level identity records, the component ratio, the fill weight and the blend release record. A single total-milligram figure is not enough."),
        ("Can I verify a supplier without ordering?", "Yes. A desktop review of the entity, specification, COA, HPLC/MS records and SDS can be completed before a first order."),
        ("What is the most important red flag?", "A document that cannot be tied to the quoted lot and pack. Without that link, the other claims are difficult to rely on."),
    ],
    "related": ["peptide-supplier-audit-checklist", "peptide-coa-red-flags", "compare-peptide-quotes"],
}

BATCH1["peptide-rfq-template"] = {
    "slug": "peptide-rfq-template",
    "kicker": "Procurement template",
    "title": "Peptide RFQ Template: 14 Fields That Make Quotes Comparable",
    "h1": "Peptide RFQ template: 14 fields that make quotes comparable",
    "description": "A B2B peptide RFQ template with 14 fields covering identity, pack, quantity, documentation, destination, Incoterm and technical acceptance criteria.",
    "summary": "A peptide RFQ is a specification document, not a request for a price. The fourteen fields below make replies comparable and reduce the risk of quoting a different pack, document set or delivery scope.",
    "rich": True,
    "intro": [
        "Most weak peptide quotes are weak because the request was incomplete. The supplier cannot know whether the buyer needs a catalogue kit, a bulk pack, a custom fill or a specific document set.",
        "This template is written for a first inquiry and for repeat purchases. It can be copied into an email or used as the structure of an internal purchase request.",
    ],
    "sections": [
        ("An RFQ is a specification, not a price request", [
            "The purpose of an RFQ is to define the product and the commercial scope precisely enough that two suppliers are quoting the same thing. A one-line request for a peptide name invites a one-line price, which is rarely useful.",
            "A good RFQ does not need to be long. It needs to be complete on the variables that change the price or the technical fit: identity, pack, quantity, documentation, destination and acceptance criteria.",
        ], """<table class="data-table">
<thead><tr><th>RFQ element</th><th>Weak request</th><th>Complete request</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>BPC-157</td><td><a href="/products/bpc-157">BPC-157</a>, CAS 137525-51-0, lyophilized powder, 2 mg vial</td></tr>
<tr><td>Pack</td><td>10 vials</td><td>10-vial kit, 2 mg per vial, SKU confirmation required</td></tr>
<tr><td>Documentation</td><td>COA</td><td>Lot COA plus HPLC chromatogram, MS identity and SDS</td></tr>
<tr><td>Delivery</td><td>Ship to Germany</td><td>DAP Berlin, Germany; include freight and import documents</td></tr>
</tbody></table>"""),
        ("The 14 fields to include", [
            "The fields are ordered from technical identity to commercial delivery. A supplier can answer the technical fields before quoting the commercial ones, which makes the reply easier to review.",
        ], """<table class="data-table">
<thead><tr><th>#</th><th>Field</th><th>What to state</th></tr></thead>
<tbody>
<tr><td>1</td><td>Legal buyer</td><td>Company or institution, billing country and contact</td></tr>
<tr><td>2</td><td>Product name</td><td>Common name and full name or synonym</td></tr>
<tr><td>3</td><td>Identity</td><td>CAS, sequence or formula if known</td></tr>
<tr><td>4</td><td>Form</td><td>Lyophilized powder, liquid, crystalline or bulk powder</td></tr>
<tr><td>5</td><td>Pack</td><td>Vial fill, number of vials, kit or bulk pack</td></tr>
<tr><td>6</td><td>Quantity</td><td>Number of kits, packs or grams</td></tr>
<tr><td>7</td><td>Specification</td><td>Purity, assay, water, counter-ion or other limits</td></tr>
<tr><td>8</td><td>Documentation</td><td>COA, HPLC, MS, SDS, third-party report</td></tr>
<tr><td>9</td><td>Destination</td><td>Country, postcode and delivery site</td></tr>
<tr><td>10</td><td>Incoterm</td><td>EXW, FOB, CIF, DAP or another agreed term</td></tr>
<tr><td>11</td><td>Lead time</td><td>Required delivery window and acceptable split shipment</td></tr>
<tr><td>12</td><td>Testing</td><td>Any additional method, limit or third-party requirement</td></tr>
<tr><td>13</td><td>Labelling</td><td>Standard label or customer-specific artwork</td></tr>
<tr><td>14</td><td>Evaluation</td><td>Price validity, payment terms and quote currency</td></tr>
</tbody></table>"""),
        ("Pack and quantity fields need examples", [
            "Pack ambiguity is one of the most common reasons two peptide quotes cannot be compared. State the vial fill, the number of vials and whether the price is per vial, per kit or per gram. For a blend, state the total fill and the component ratio. For a bulk powder, state the net weight per container.",
            "If the product is available in more than one format, name the format. A 5 mg lyophilized powder and a 5 mL liquid configuration are not interchangeable, even when the product name is the same.",
        ], """<table class="data-table">
<thead><tr><th>Request</th><th>Better wording</th></tr></thead>
<tbody>
<tr><td>“10 BPC-157”</td><td>10-vial kit, 2 mg per vial, lyophilized powder</td></tr>
<tr><td>“100 mg GHK-Cu”</td><td>Two 50 mg kits, or one 100 mg kit; state the required configuration for <a href="/products/ghk-cu">GHK-Cu</a></td></tr>
<tr><td>“1 kg NMN”</td><td>One 1 kg pack of <a href="/products/nmn">NMN</a>, net weight confirmed, desiccant and label included</td></tr>
<tr><td>“GLOW blend”</td><td>70 mg total fill in <a href="/products/glow">GLOW</a>: GHK-Cu 50 mg, BPC-157 10 mg, TB-500 10 mg</td></tr>
</tbody></table>"""),
        ("Documentation and destination", [
            "Separate the standard release package from additional requirements. A standard package may include a lot COA, HPLC chromatogram, MS identity record and SDS. Additional requirements could include a specific assay, water content, third-party testing or a customer-specific specification.",
            "Destination and Incoterm belong in the first email, not after the price is agreed. They determine freight, insurance, customs documents and whether the quoted price is actually deliverable.",
        ], """<table class="data-table">
<thead><tr><th>Scope</th><th>Ask for</th><th>Why it changes the quote</th></tr></thead>
<tbody>
<tr><td>Standard release</td><td>Lot COA, HPLC, MS and SDS</td><td>Defines the baseline document pack</td></tr>
<tr><td>Additional testing</td><td>Method, limit, laboratory and sample size</td><td>May require a separate lot or test run</td></tr>
<tr><td>Destination</td><td>Country, postcode and delivery site</td><td>Changes freight, tax and documents</td></tr>
<tr><td>Incoterm</td><td>EXW, FOB, CIF or DAP</td><td>Changes who pays and who bears risk</td></tr>
</tbody></table>"""),
        ("A copyable RFQ structure", [
            "Subject line: RFQ — product — pack — quantity — destination. First paragraph: legal buyer and delivery country. Second paragraph: product identity and required form. Third paragraph: pack, quantity and documentation. Fourth paragraph: delivery date, Incoterm and evaluation criteria.",
            "Close with one question: “Please confirm the SKU, fill weight, documentation included and price validity in your reply.” That sentence makes the quotation easier to compare and gives the supplier a clear instruction.",
            "A simple scoring sheet can make the review faster: identity (pass/fail), pack (pass/fail), documentation (pass/conditional), delivery (pass/conditional), price (normalised). The score is not a substitute for judgment, but it prevents a strong price from hiding a failed specification.",
        ]),
        ("RFQ for repeat and custom orders", [
            "A repeat RFQ should reference the previous order or SKU, then state what has changed: quantity, destination, required lot, documentation or delivery date. Do not resend the original request unchanged, because the supplier may quote the old pack or assume the old specification.",
            "A custom RFQ should add the fill weight, container, closure, label, artwork approval step and target batch size. If the custom pack affects the release testing, ask for the additional tests and the approval timeline in the same reply.",
        ], """<table class="data-table">
<thead><tr><th>RFQ type</th><th>Add to the standard fields</th><th>Decision point</th></tr></thead>
<tbody>
<tr><td>Repeat order</td><td>Previous SKU, lot preference and changed destination</td><td>Confirm the lot and pack</td></tr>
<tr><td>Scale-up</td><td>Target quantity, split shipment and lead time</td><td>Confirm capacity and price break</td></tr>
<tr><td>Custom fill</td><td>Fill, container, closure, label and artwork</td><td>Approve the specification</td></tr>
<tr><td>Custom test</td><td>Method, limit, sample size and laboratory</td><td>Confirm feasibility and cost</td></tr>
</tbody></table>"""),
        ("What to do with an incomplete reply", [
            "If the reply omits the pack, documentation or delivery term, do not fill the gap with an assumption. Send a short clarification that repeats the missing field and asks for a revised quotation. A supplier that cannot answer a structured clarification is giving useful information about its sales process.",
            "Keep the clarification with the quotation. If the buyer later needs to justify the choice, the record should show which scope was requested and which was confirmed.",
            "A supplier may reply quickly and still miss the point. Read the answer against the original field list, not against the supplier's own summary. If a field is still missing, ask again with the exact wording and a requested response date.",
            "If the reply remains incomplete after one clarification, treat it as a process signal. A supplier that cannot produce a structured quote may also struggle to provide a structured batch record, so the issue belongs in the supplier evaluation rather than only in the purchasing inbox. A complete RFQ response should identify the SKU, the fill, the documents, the delivery term and the validity date; anything less is a draft, not a quotation.",
            "The clarification should be written as a short list, not a long complaint. Quote the missing field, state why it matters and ask for a revised line. This keeps the exchange professional and gives the supplier a clear opportunity to correct the response.",
        ]),
        ("Common RFQ failure modes", [
            "The most common failure is a request that mixes product identity with a commercial assumption. A buyer asks for “one kit” without stating the fill, or asks for a price per gram while the supplier sells a 10-vial kit. The supplier answers the question it received, and the buyer later discovers that the reply cannot be compared.",
            "The second failure is a request that omits the destination and the documentation scope. Those two fields can change the freight, the packing and the release work. A quote that looks complete but excludes them is not complete for procurement approval.",
        ], """<table class="data-table">
<thead><tr><th>Failure</th><th>What it looks like</th><th>Correction</th></tr></thead>
<tbody>
<tr><td>Ambiguous pack</td><td>“One kit” with no fill or vial count</td><td>State fill, vial count and SKU</td></tr>
<tr><td>Mixed units</td><td>Price per gram requested for a kit product</td><td>Ask for the actual pack unit</td></tr>
<tr><td>Missing destination</td><td>No country, postcode or Incoterm</td><td>Add delivery and freight terms</td></tr>
<tr><td>Undefined documents</td><td>“COA included” with no scope</td><td>List COA, HPLC, MS and SDS</td></tr>
<tr><td>No decision date</td><td>Quote has no validity period</td><td>Ask for validity and lead time</td></tr>
</tbody></table>"""),
        ("How to review the replies", [
            "Read the technical reply before the price. If the supplier has substituted a different pack, omitted the lot documents or quoted a different Incoterm, the price is not comparable. Ask for a revised quotation rather than adjusting the numbers yourself.",
        ], """<table class="data-table">
<thead><tr><th>Reply check</th><th>Pass</th><th>Fail</th></tr></thead>
<tbody>
<tr><td>Product identity</td><td>Matches the requested name, CAS or sequence</td><td>Substituted a similar product</td></tr>
<tr><td>Pack</td><td>SKU, fill and vial count stated</td><td>Only a total quantity stated</td></tr>
<tr><td>Documents</td><td>Exact list included in the quote</td><td>“COA available” with no scope</td></tr>
<tr><td>Delivery</td><td>Incoterm and destination stated</td><td>Freight excluded without notice</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "tb-500", "glow", "nmn"],
    "faqs": [
        ("What is the most important field in a peptide RFQ?", "Product identity and pack configuration. If those are ambiguous, the price cannot be compared."),
        ("Should I ask for a specific CAS number?", "Yes, if one is publicly assigned and known. The CAS should be consistent with the sequence, molecular weight and COA."),
        ("How do I request a bulk quote?", "State the net weight per pack, the number of packs, the required documentation and the destination. Do not compare a bulk price with a kit price without normalising the unit."),
        ("Can I request a custom fill in the first RFQ?", "Yes. State the target fill, container, label and quantity. The supplier can then confirm feasibility and minimums."),
        ("Should freight be included?", "Ask for the Incoterm explicitly. A delivered price is easier to compare, but it must state what is included."),
        ("What should I do if the supplier substitutes a product?", "Ask for a revised quote against the requested identity. A similar name is not a specification match."),
        ("How long should a quote be valid?", "Ask the supplier to state the validity period. A quote without a validity date is difficult to use for approval."),
        ("Can I use the same RFQ for a repeat order?", "Yes, but update the lot, quantity, destination and any specification changes. A repeat order should still identify the exact SKU and lot."),
    ],
    "related": ["compare-peptide-quotes", "verify-research-peptide-supplier", "peptide-supplier-audit-checklist"],
}

BATCH1["compare-peptide-quotes"] = {
    "slug": "compare-peptide-quotes",
    "kicker": "Procurement analysis",
    "title": "How to Compare Peptide Quotes: Unit, Scope and Hidden Cost",
    "h1": "How to compare peptide quotes: unit, scope and hidden cost",
    "description": "A B2B method for comparing peptide quotes: normalise pack units, documentation, freight, duties, lead time and risk before choosing a supplier.",
    "summary": "Two peptide quotes are comparable only when the product, pack basis, documentation and delivery terms match. A lower unit price can hide a smaller fill, missing testing or excluded freight.",
    "rich": True,
    "intro": [
        "Quotation comparison is a specification exercise. The first question is not which number is lower; it is whether both numbers describe the same product and the same delivery scope.",
        "This note provides a repeatable method for normalising peptide quotes before a purchase decision.",
    ],
    "sections": [
        ("Normalise before you compare", [
            "A peptide quote can be expressed per vial, per kit, per gram or per pack. Those units are not interchangeable. The first step is to convert every quote to a common basis, such as price per gram of peptide or price per vial, and to state the fill weight used in the calculation.",
            "Do not compare a 10-vial kit with a single vial, or a 10 g bulk pack with a 100 mg kit, without converting both to the same unit.",
        ], """<table class="data-table">
<thead><tr><th>Quote basis</th><th>Normalise to</th><th>Information required</th></tr></thead>
<tbody>
<tr><td>Per kit</td><td>Price per vial and price per mg</td><td>Vial count and fill per vial</td></tr>
<tr><td>Per vial</td><td>Price per mg</td><td>Fill weight and product identity</td></tr>
<tr><td>Per gram</td><td>Price per gram and per pack</td><td>Net weight and container count</td></tr>
<tr><td>Per pack</td><td>Price per gram</td><td>Net weight and pack configuration</td></tr>
</tbody></table>"""),
        ("Compare the same pack scope", [
            "A quotation that lists only a total quantity can hide a different pack configuration. Confirm the fill weight, the number of containers and whether the price includes the kit, the vial or the label. For a custom fill, confirm the fill tolerance and the container specification.",
            "If one supplier quotes a 10-vial kit and another quotes ten individual vials, the product may be the same but the packing, documentation and handling are not. Normalise before drawing a conclusion.",
        ], """<table class="data-table">
<thead><tr><th>Hidden variable</th><th>Question to ask</th><th>Effect on comparison</th></tr></thead>
<tbody>
<tr><td>Fill weight</td><td>mg or g per vial or pack?</td><td>Changes price per mg</td></tr>
<tr><td>Vial count</td><td>Is the price per vial or per kit?</td><td>Changes total pack cost</td></tr>
<tr><td>Container</td><td>Standard vial or custom container?</td><td>Changes packing and fill cost</td></tr>
<tr><td>Label</td><td>Standard or customer artwork?</td><td>May add setup and approval time</td></tr>
</tbody></table>"""),
        ("Compare documentation and testing", [
            "A quote that includes a lot COA, HPLC chromatogram, MS identity record and SDS is not the same as a quote that includes a COA only. If the buyer needs a specific assay, water content, endotoxin test or third-party report, that requirement should be priced explicitly.",
            "Ask whether the documents are included for the quoted lot or only for a representative batch. A generic document set is cheaper to provide, but it does not support a lot-specific release review.",
        ], """<table class="data-table">
<thead><tr><th>Scope item</th><th>Included?</th><th>Cost / lead-time effect</th></tr></thead>
<tbody>
<tr><td>Lot-specific COA</td><td>Standard or optional</td><td>May require lot allocation</td></tr>
<tr><td>HPLC and MS records</td><td>Standard or optional</td><td>May require additional release work</td></tr>
<tr><td>SDS</td><td>Standard</td><td>Usually no product cost, but affects documents</td></tr>
<tr><td>Third-party testing</td><td>Optional</td><td>Adds sample, test and waiting time</td></tr>
<tr><td>Custom method</td><td>Project-specific</td><td>May require method development</td></tr>
</tbody></table>"""),
        ("Add freight, duties and risk", [
            "Convert every quote to a delivered basis, or state the Incoterm clearly. Freight, insurance, duties, taxes and customs brokerage can change the ranking, especially for cold-chain or bulk shipments.",
            "Risk belongs in the comparison too. A supplier that cannot provide the lot record or a coherent shipping plan may be cheaper on paper but more expensive in rework, delays or a failed incoming inspection.",
        ], """<table class="data-table">
<thead><tr><th>Cost or risk</th><th>Include in comparison</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Freight</td><td>Yes, to the destination</td><td>Can reverse the price ranking</td></tr>
<tr><td>Insurance</td><td>Yes, if shipment value is material</td><td>Protects against transit loss</td></tr>
<tr><td>Duties and taxes</td><td>Yes, if known</td><td>Changes landed cost</td></tr>
<tr><td>Documentation gap</td><td>Yes, as rework risk</td><td>May require a replacement or retest</td></tr>
<tr><td>Lead time</td><td>Yes, as a program cost</td><td>Delays can be more expensive than the price difference</td></tr>
</tbody></table>"""),
        ("A six-step comparison method", [
            "1) Confirm the product identity, form and pack. 2) Normalise to a common unit. 3) List the documentation included. 4) Convert to a delivered basis. 5) Record the lead time and validity. 6) Mark any unresolved technical or documentation risk.",
            "The result should be a short table with one row per supplier and a clear note on what is not comparable. That note is often more valuable than the price column.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Output</th><th>Decision use</th></tr></thead>
<tbody>
<tr><td>1. Identity</td><td>Same molecule and form</td><td>Eliminate substitutions</td></tr>
<tr><td>2. Unit</td><td>Price per mg or g</td><td>Make the numbers comparable</td></tr>
<tr><td>3. Documents</td><td>Included or excluded</td><td>Compare like-for-like scope</td></tr>
<tr><td>4. Delivery</td><td>Landed cost</td><td>Compare the real cost</td></tr>
<tr><td>5. Time</td><td>Lead time and validity</td><td>Check the program fit</td></tr>
<tr><td>6. Risk</td><td>Open issues</td><td>Decide what needs clarification</td></tr>
</tbody></table>"""),
        ("Risk-adjusted comparison", [
            "Price is only one column. A supplier with a weaker document set, an unclear lead time or a pack that does not match the program creates a risk that may cost more than the price difference. Add a simple risk rating to the comparison so the cheapest quote does not automatically win.",
            "The rating should be based on evidence: lot COA availability, method detail, traceability, packaging and delivery terms. A quote with an open documentation question should be marked “conditional”, not ranked as if the question did not exist.",
            "A risk rating does not need a complex formula. Three levels are enough: acceptable, conditional and unacceptable. The important discipline is to write the reason next to the rating so a reviewer can see why the quote moved.",
        ], """<table class="data-table">
<thead><tr><th>Risk dimension</th><th>Low risk</th><th>High risk</th></tr></thead>
<tbody>
<tr><td>Lot documentation</td><td>Lot COA and analytical records available</td><td>Generic COA only</td></tr>
<tr><td>Pack identity</td><td>SKU, fill and vial count stated</td><td>Ambiguous unit or fill</td></tr>
<tr><td>Delivery</td><td>Incoterm, lead time and validity stated</td><td>Freight and timing unclear</td></tr>
<tr><td>Change control</td><td>Notification process described</td><td>No change process explained</td></tr>
</tbody></table>"""),
        ("Documenting the decision", [
            "Record the normalised price, the scope, the open risks and the reason for the selection. A short decision note prevents a later reviewer from comparing the original headline numbers and reaching a different conclusion.",
            "If the lowest-price quote is not selected, state why in commercial terms: documentation, delivery, pack fit or risk. That record is valuable when the purchase is audited or when the supplier asks for feedback.",
            "If the selected quote is not the cheapest, keep the comparison table with the decision note. It shows that price was considered, not ignored, and that the choice was based on a specification the buyer could accept.",
            "A good decision note answers three questions: what was compared, what was excluded and why the selected quote is acceptable. If the note cannot answer those questions, the comparison is not finished, even if the spreadsheet looks complete. A colleague should be able to read the note six months later and understand the commercial and technical basis for the order without reopening every quotation.",
            "If the decision is challenged, the note should point to the specific document that supports it: the COA revision, the quote line, the Incoterm or the technical clarification. A conclusion without a reference is harder to defend than a conclusion with a traceable source. Store the note with the quotation so the evidence remains together, and add the date of the decision, the approver and the next review date. Keep the version that was used for the order.",
        ]),
        ("A worked comparison", [
            "Imagine two replies for the same molecule. Quote A is priced per 10-vial kit and includes a lot COA, HPLC and MS, but excludes freight. Quote B is priced per vial, includes a COA only and quotes delivered. The headline numbers cannot be ranked until the vial count, fill, document scope and delivered cost are aligned.",
            "The comparison should produce a decision, not just a table. If Quote A is cheaper per milligram after freight and has the stronger document set, it may be the better value even if its headline price is higher. If Quote B cannot provide a lot-specific record, it should be marked non-compliant rather than “cheapest”.",
        ], """<table class="data-table">
<thead><tr><th>Comparison line</th><th>Quote A</th><th>Quote B</th><th>Normalised question</th></tr></thead>
<tbody>
<tr><td>Pack</td><td>10-vial kit</td><td>Per vial</td><td>What is the vial count and fill?</td></tr>
<tr><td>Documents</td><td>COA, HPLC, MS</td><td>COA only</td><td>Is the record lot-specific?</td></tr>
<tr><td>Delivery</td><td>Freight excluded</td><td>Delivered</td><td>What is the landed cost?</td></tr>
<tr><td>Decision</td><td>Compare per mg</td><td>Check compliance</td><td>Do not rank until aligned</td></tr>
</tbody></table>"""),
        ("When the cheapest quote is the wrong quote", [
            "The cheapest quote is not automatically the best value. If it excludes the lot documents, uses a smaller fill, quotes a different pack or leaves freight out, the apparent saving may disappear at the next step.",
            "Record what the quote excludes as carefully as what it includes. An excluded lot COA, an excluded test or an unstated freight term is a scope gap, and a scope gap should be resolved before the price is treated as a decision input.",
            "The right comparison is the delivered cost of a specification that the buyer can actually accept. If a supplier cannot meet the specification, the quote should be marked as non-compliant rather than ranked on price.",
        ]),
    ],
    "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
    "faqs": [
        ("Why are peptide prices quoted per kit?", "Many catalogue peptides are supplied as a 10-vial kit. The kit basis reflects the standard pack configuration, not a single vial."),
        ("Should freight be included in the comparison?", "Yes. Compare delivered cost or state the Incoterm consistently; otherwise the comparison is incomplete."),
        ("Is third-party testing included?", "Ask explicitly. It may be optional and quoted separately from the standard release package."),
        ("How do I compare a kit with a bulk pack?", "Convert both to price per mg or per gram, then add the documentation and delivery scope. Do not compare the headline price of different units."),
        ("What if one supplier cannot provide a lot COA?", "Mark the quote as documentation-incomplete. A lower price does not compensate for a missing release record."),
        ("Should I compare lead times?", "Yes. Lead time is a program cost, especially when a batch or study is waiting for material."),
        ("How do I handle exchange rates?", "Ask for the quote currency and the validity period, then convert at a stated rate. Record the rate used."),
        ("What is the best way to present the comparison?", "Use one row per supplier with identity, unit price, documentation, delivered cost, lead time and open risks."),
    ],
    "related": ["peptide-rfq-template", "verify-research-peptide-supplier", "peptide-third-party-testing"],
}

BATCH1["peptide-supplier-audit-checklist"] = {
    "slug": "peptide-supplier-audit-checklist",
    "kicker": "Supplier audit",
    "title": "Peptide Supplier Audit Checklist: Batch Records, CAPA and Change Control",
    "h1": "Peptide supplier audit checklist: batch records, CAPA and change control",
    "description": "A supplier-audit checklist for research peptide procurement: batch records, analytical methods, traceability, deviations, CAPA and change control.",
    "summary": "A peptide supplier audit tests whether the supplier can reproduce a specification and trace a lot through its records. The audit is a document and process review, not a product-efficacy review.",
    "rich": True,
    "intro": [
        "A desktop audit can be performed before a first order; a site audit is a larger project. Both should answer the same question: can the supplier demonstrate control of identity, purity and batch traceability?",
        "This checklist is a starting structure for a procurement or QA team. It does not replace a formal supplier-quality standard or a site-specific audit plan.",
    ],
    "sections": [
        ("An audit is a traceability test", [
            "The core of a peptide supplier audit is not the certificate on the website. It is the ability to retrieve a lot, show the batch record, explain the release decision and connect the result to the COA that the buyer received.",
            "Start with one representative lot and follow it through the records. A supplier that can trace one lot cleanly is more convincing than a supplier that can only describe a general process.",
        ], """<table class="data-table">
<thead><tr><th>Audit focus</th><th>Evidence</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>Lot identity</td><td>Batch record and label</td><td>Unique lot with a release date</td></tr>
<tr><td>Specification</td><td>Controlled specification</td><td>Tests and limits are defined</td></tr>
<tr><td>Analytical record</td><td>HPLC, MS and other methods</td><td>Results are traceable to the lot</td></tr>
<tr><td>Release decision</td><td>Signed release record</td><td>Named function approved the lot</td></tr>
<tr><td>COA</td><td>Customer-facing certificate</td><td>Matches the batch record</td></tr>
</tbody></table>"""),
        ("The evidence map", [
            "Ask for a redacted batch-record summary, the specification revision, the analytical records and the release record. The redactions should remove commercial or personal information, not the traceability fields.",
            "If the supplier cannot share a batch record, ask for a documented release procedure and a sample COA-to-batch mapping. A refusal to explain the process is different from a legitimate confidentiality control.",
        ], """<table class="data-table">
<thead><tr><th>Record</th><th>What to verify</th><th>Common gap</th></tr></thead>
<tbody>
<tr><td>Batch record</td><td>Lot, date, quantities, steps and sign-offs</td><td>No link to the analytical results</td></tr>
<tr><td>Specification</td><td>Version, tests, limits and methods</td><td>Undated or uncontrolled document</td></tr>
<tr><td>HPLC record</td><td>Method, column, wavelength, integration</td><td>Only a purity number provided</td></tr>
<tr><td>MS record</td><td>Spectrum, expected mass and interpretation</td><td>No expected mass stated</td></tr>
<tr><td>Release record</td><td>Reviewer, date and disposition</td><td>No named release function</td></tr>
</tbody></table>"""),
        ("Batch record and release review", [
            "Check whether the batch record includes the material identity, the lot number, the manufacturing or fill date, the analytical results and the release decision. The release function should be identifiable, even if the individual names are redacted.",
            "For a blend, the batch record should show the component identities and the ratio. For a custom fill, it should show the fill weight, container and label reconciliation. For a bulk pack, it should show the net weight and packaging specification.",
        ], """<table class="data-table">
<thead><tr><th>Product type</th><th>Additional record to request</th></tr></thead>
<tbody>
<tr><td>Single peptide kit</td><td>Fill record and vial count</td></tr>
<tr><td>Blend kit</td><td>Component identity, ratio and blend record</td></tr>
<tr><td>Custom fill</td><td>Fill weight, container and label reconciliation</td></tr>
<tr><td>Bulk powder</td><td>Net weight, container and desiccant specification</td></tr>
</tbody></table>"""),
        ("CAPA, deviations and change control", [
            "Ask how a deviation is opened, investigated and closed. A supplier that cannot describe a CAPA process is unlikely to handle a customer complaint in a traceable way.",
            "Change control matters for repeat orders. If the synthesis route, fill site, container, analytical method or specification changes, the buyer should know before the next lot ships. Ask what triggers a customer notification.",
        ], """<table class="data-table">
<thead><tr><th>Process</th><th>Question</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Deviation</td><td>How is an out-of-spec result handled?</td><td>Deviation log and investigation record</td></tr>
<tr><td>CAPA</td><td>How is a root cause corrected?</td><td>CAPA record and effectiveness check</td></tr>
<tr><td>Change control</td><td>What changes trigger notification?</td><td>Change procedure and customer notice</td></tr>
<tr><td>Complaint</td><td>How is a customer complaint traced?</td><td>Complaint log linked to lot</td></tr>
</tbody></table>"""),
        ("Remote or onsite", [
            "A remote audit can review documents, conduct a video walkthrough and test traceability. A site audit adds direct observation of storage, dispensing, packaging and record practices. The choice should follow the criticality of the material, not the convenience of the supplier.",
            "For a first order, a desktop review plus a sample batch record may be enough. For a critical or repeat program, an onsite or video audit with a defined scope is more defensible.",
            "Whichever format is used, test the supplier's ability to retrieve a record during the audit rather than only sending a prepared document pack. A live retrieval request shows whether the record system works when the supplier is not rehearsing a presentation. If a live retrieval is not possible, record the audit as a document review rather than a traceability verification.",
        ]),
        ("Define the audit scope", [
            "Write the scope before requesting records: product families, sites, processes, sample lots and the decision the audit must support. A broad “quality system audit” is harder to close than a focused review of traceability, release and change control for a defined material.",
            "If the supplier uses subcontractors, include the interface in the scope. The audit should show how the supplier controls the subcontracted step, even when the buyer does not visit the subcontractor directly.",
            "A scope can be limited to a single product family and still be meaningful. The goal is not to inspect every process; it is to gather enough evidence to make a defensible approval decision for the material being purchased.",
        ], """<table class="data-table">
<thead><tr><th>Scope element</th><th>Include</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Product family</td><td>Specific molecule or blend</td><td>Specification and batch record</td></tr>
<tr><td>Site</td><td>Release site and subcontractor interface</td><td>Site list and responsibilities</td></tr>
<tr><td>Process</td><td>Release, packaging and change control</td><td>Procedures and records</td></tr>
<tr><td>Sample lot</td><td>One or more representative lots</td><td>COA and analytical data</td></tr>
</tbody></table>"""),
        ("Follow-up and closure", [
            "Send the findings to the supplier with a response date. Ask for evidence of correction, not only a statement that the issue has been fixed. A revised procedure, a training record or a corrected COA is stronger than an email assurance.",
            "Close the audit only when the agreed actions are verified. If a critical finding remains open, keep the supplier in a conditional or blocked status and record the reason.",
            "A closure letter should list each finding, the evidence accepted and the residual risk. That letter becomes the audit record for the next review and prevents the same issue from being reopened without context.",
            "If the supplier misses the agreed response date, do not close the finding by default. Escalate within the buyer's procurement process and record the delay. An open critical finding should remain visible until the evidence is accepted. A simple status table with owner, due date and evidence reference keeps the follow-up from becoming an informal email thread that no one can reconstruct later.",
            "The buyer should also define what counts as acceptable evidence for each finding. A revised procedure, a training record, a corrected certificate or a new batch record is evidence; a general assurance that the issue has been addressed is not sufficient for closure. The acceptance criteria should be agreed before the supplier responds, and the closure evidence should be filed with the audit report. The file should show who accepted the evidence and when, and it should be available to the next auditor. The audit is not closed until that record is complete.",
        ]),
        ("Preparing for the audit", [
            "Preparation improves the quality of the evidence. Send the supplier a short document request before the audit: current specification, one redacted batch record, a sample COA, the analytical method list, the deviation/CAPA procedure and the change-control procedure.",
            "Agree the scope and the people who will attend. A remote audit needs a stable video link, a document camera or screen sharing, and a named person who can retrieve records during the session. An onsite audit needs access to the storage and packing areas, not only a meeting room.",
        ], """<table class="data-table">
<thead><tr><th>Pre-audit request</th><th>Purpose</th><th>Timing</th></tr></thead>
<tbody>
<tr><td>Specification and revision</td><td>Confirm the controlled requirement</td><td>Before the audit</td></tr>
<tr><td>Redacted batch record</td><td>Test traceability in advance</td><td>Before the audit</td></tr>
<tr><td>Sample COA and HPLC/MS</td><td>Prepare technical questions</td><td>Before the audit</td></tr>
<tr><td>Deviation/CAPA procedure</td><td>Review the response process</td><td>Before or during</td></tr>
<tr><td>Change-control procedure</td><td>Check notification triggers</td><td>Before or during</td></tr>
</tbody></table>"""),
        ("The audit report and decision", [
            "Record findings as observations, not impressions. Each finding should reference the record reviewed, the requirement and the supplier's response. Classify findings by impact: critical, major or minor.",
            "The report should distinguish an observation from a conclusion. “The batch record does not show the fill weight” is an observation; “the supplier cannot control fill weight” is a conclusion that needs more evidence. Keep the two separate so the supplier can respond to the actual finding.",
            "A supplier with a critical finding should not be approved until the issue is closed and verified. A major finding may allow a conditional approval with a defined action plan. A minor finding can be tracked without blocking the order. The report should state which decision applies and who approved it.",
        ], """<table class="data-table">
<thead><tr><th>Finding</th><th>Example</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>Critical</td><td>Lot cannot be traced to a release record</td><td>Do not approve until corrected</td></tr>
<tr><td>Major</td><td>Change control lacks customer notification</td><td>Conditional approval with action plan</td></tr>
<tr><td>Minor</td><td>Document formatting or signature gap</td><td>Track and verify next lot</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "ghk-cu", "glow", "nad-plus"],
    "faqs": [
        ("What is a desktop supplier audit?", "A document-based review of the quality system, COA, analytical methods and traceability records, performed before a site visit."),
        ("Do I need a site audit for a first order?", "Not always. Start with a desktop review and a sample batch record; escalate to a site audit if the material is critical or the program requires it."),
        ("What is the most important audit record?", "The link between the lot, the batch record and the COA. If that link is weak, the other documents are harder to rely on."),
        ("Should the supplier redact batch records?", "Redactions for commercial or personal information are reasonable. The lot, dates, analytical results and release decision should remain visible or be explained."),
        ("How do I audit a blend?", "Ask for component identity, the ratio, the blend record, fill weight and component-level analytical records."),
        ("What is a critical finding?", "A finding that prevents the buyer from confirming identity, traceability or release. It should block approval until closed."),
        ("Can a supplier be approved conditionally?", "Yes, for a major finding with a defined corrective action and a verification date. Critical findings should not be waived."),
        ("How often should a supplier be re-audited?", "Base the interval on material criticality, complaint history and changes. A repeat order should at least verify the new lot and any change notification."),
    ],
    "related": ["verify-research-peptide-supplier", "peptide-batch-traceability", "peptide-oem-odm-qualification"],
}

BATCH1["research-use-only-compliance"] = {
    "slug": "research-use-only-compliance",
    "kicker": "Compliance reference",
    "title": "Research-Use-Only Compliance: Label, Claims and Buyer Responsibility",
    "h1": "Research-use-only compliance: label, claims and buyer responsibility",
    "description": "A practical reference on research-use-only labeling, claims, buyer responsibilities and document consistency for research peptides.",
    "summary": "Research-use-only is a use restriction, not a marketing phrase. It should appear on the label, the product page, the quotation and the terms, and it should be reflected in the claims a supplier makes.",
    "rich": True,
    "intro": [
        "Peptide products are often supplied for laboratory research and formulation evaluation only. The supplier's language, labels and claims should be consistent with that restriction.",
        "This note explains what a buyer can reasonably expect and what remains the buyer's responsibility.",
    ],
    "sections": [
        ("RUO is a use restriction, not a regulatory exemption", [
            "Research-use-only describes the intended use of a material. It does not mean that the material is unregulated, that import rules do not apply, or that the buyer can ignore local licensing requirements. The label and the supplier's terms should make that boundary visible.",
            "A supplier should not use the RUO statement to imply that no other rule matters. The buyer remains responsible for the legality of the purchase, import and use in its jurisdiction.",
        ], """<table class="data-table">
<thead><tr><th>Statement</th><th>What it means</th><th>What it does not mean</th></tr></thead>
<tbody>
<tr><td>For laboratory research only</td><td>Intended for laboratory work</td><td>Automatic import approval</td></tr>
<tr><td>Not for human or veterinary use</td><td>Not a medicine or veterinary product</td><td>No local restrictions</td></tr>
<tr><td>Formulation evaluation only</td><td>Can be evaluated in a formulation</td><td>A finished cosmetic or drug approval</td></tr>
<tr><td>Research-use-only</td><td>A use restriction</td><td>A quality grade or certification</td></tr>
</tbody></table>"""),
        ("Where the statement must appear", [
            "The statement should be visible on the product page, the label, the quotation or order confirmation, and the terms. If one of those documents omits it while another includes it, the buyer has to ask which statement governs.",
            "Consistency matters more than the exact wording. A page that says research-only while a label says nothing is weaker than a page and label that both state the same restriction.",
        ], """<table class="data-table">
<thead><tr><th>Location</th><th>Expected</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Product page</td><td>Visible research-use statement</td><td>Not buried only in the footer</td></tr>
<tr><td>Label</td><td>Product, lot, fill and RUO statement</td><td>Legible and consistent</td></tr>
<tr><td>Quotation</td><td>Reference to research-use terms</td><td>Included before payment</td></tr>
<tr><td>Terms</td><td>Buyer responsibility and prohibited uses</td><td>Accessible from the site</td></tr>
<tr><td>SDS</td><td>Hazard and handling information</td><td>Does not replace the RUO statement</td></tr>
</tbody></table>"""),
        ("Run a claims audit", [
            "Read the product page as a compliance reviewer. A page can use scientific language and still make an implied medical claim. Look for statements about treating a condition, dosing, injection, weight loss, anti-aging outcomes or replacing a medicine.",
            "The supplier should describe identity, form, specification and documentation. It should not provide dosing guidance or suggest that a research material is a finished therapeutic or consumer product.",
        ], """<table class="data-table">
<thead><tr><th>Claim type</th><th>Acceptable framing</th><th>Problem framing</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>CAS, sequence, molecular weight and form</td><td>“Proven to heal”</td></tr>
<tr><td>Quality</td><td>Specification and lot-specific result</td><td>“Pharmaceutical grade” without evidence</td></tr>
<tr><td>Use</td><td>Laboratory research and formulation evaluation</td><td>Dosing or injection guidance</td></tr>
<tr><td>Benefit</td><td>Research context only</td><td>Treatment, weight loss or anti-aging outcome</td></tr>
</tbody></table>"""),
        ("Buyer responsibility", [
            "The buyer should confirm that the intended use is laboratory research or formulation evaluation, that the necessary institutional approvals are in place, and that import or licensing requirements are understood. If the intended use is outside the research boundary, the catalogue product is not the right supply route.",
            "Keep the batch documents with the material so the research record can be reconstructed. The label, COA and internal receipt record should all point to the same lot.",
        ], """<table class="data-table">
<thead><tr><th>Buyer check</th><th>Question</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Intended use</td><td>Is it laboratory research or formulation evaluation?</td><td>Internal research protocol</td></tr>
<tr><td>Institutional approval</td><td>Is the required approval in place?</td><td>Approval reference</td></tr>
<tr><td>Import</td><td>Does the destination require a permit?</td><td>Broker or authority confirmation</td></tr>
<tr><td>Receipt</td><td>Does the label match the COA?</td><td>Incoming inspection record</td></tr>
</tbody></table>"""),
        ("Label and document consistency", [
            "A label that omits the research-use statement, or a page that makes a medical claim while the terms say research-only, is an inconsistency. Buyers should treat that as a supplier-quality signal.",
            "If the label is damaged or the statement is unreadable, photograph the container and ask the supplier for a replacement label or a written confirmation tied to the lot. Do not rely on memory.",
        ]),
        ("Marketing and label review", [
            "The review should include the marketing page, the technical page and the label, not only the terms. A medical or outcome claim on a product page can undermine the RUO position even when the legal terms are correct.",
            "Look for claims that imply a human or veterinary benefit, a dosing regimen or a finished-product status. If the page needs a correction, ask the supplier to update it and keep a dated copy of the page you reviewed.",
            "Save the page as a PDF or a dated screenshot rather than relying on a live URL. Web pages change, and the buyer may need to show what the supplier said at the time of the order.",
        ], """<table class="data-table">
<thead><tr><th>Surface</th><th>Check</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Product page</td><td>RUO statement visible; no medical claim</td><td>Dated page copy</td></tr>
<tr><td>Label</td><td>Product, lot, fill and RUO statement</td><td>Label photo</td></tr>
<tr><td>Quotation</td><td>Research-use terms referenced</td><td>Signed quote or order</td></tr>
<tr><td>Social or advertising</td><td>No dosing or treatment claim</td><td>Saved post or advertisement</td></tr>
</tbody></table>"""),
        ("Internal RUO policy", [
            "The buyer should have a short internal policy that defines who may order research materials, what approvals are required, how the label is checked and what to do if the intended use changes. The policy does not need to be long; it needs to be usable.",
            "Review the policy when the supplier, product or jurisdiction changes. A policy that was adequate for one catalogue may not cover a new format or a new destination.",
            "A one-page policy is usually enough: permitted use, approval route, receiving check, storage rule and escalation contact. The value is in applying it consistently, not in the length of the document.",
            "The policy should also say what happens when a label or claim is inconsistent. A clear instruction to hold the material and contact the supplier is more useful than a general statement that compliance is everyone's responsibility. Assign a named owner for the review and a backup, so the check does not depend on one person being available when a shipment arrives.",
            "The owner should have the authority to stop the material from being released to the bench. A policy without a stop-work step is only a preference; a policy with a named owner and a hold instruction is an operational control. Review the hold decision at a defined interval so the material is not forgotten, and record the release decision when the issue is closed. The record should name the reviewer and the date.",
        ]),
        ("Documentation, training and escalation", [
            "A compliant label is not enough if the people who receive the material do not know what to do with it. The buyer should brief the receiving team on the research-use boundary, the storage condition and the documents that must stay with the lot. A short receipt checklist is more useful than a general policy email.",
            "Escalation should be defined before an issue occurs. If a label is missing the RUO statement, a COA does not match the pack or a claim on the page changes, the buyer needs a named contact and a documented response route. The supplier should be able to explain who reviews the issue and how the correction is recorded.",
            "The internal record should also show that the buyer reviewed the supplier's statement, not only that the material arrived. A dated review note with the page URL, the label photo and the lot number creates a defensible trail if the use restriction is questioned later. Keep that note with the purchase record so a later audit can see the basis for acceptance.",
        ], """<table class="data-table">
<thead><tr><th>Area</th><th>Practical control</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Receiving</td><td>Check label, lot, fill and RUO statement</td><td>Incoming inspection form</td></tr>
<tr><td>Training</td><td>Brief users on research-use boundaries</td><td>Training acknowledgement</td></tr>
<tr><td>Storage</td><td>Follow the exact product storage condition</td><td>Storage log</td></tr>
<tr><td>Escalation</td><td>Route label or claim issues to a named contact</td><td>Complaint record</td></tr>
</tbody></table>"""),
        ("A practical RUO review", [
            "Use a three-column review: what the supplier says, where it says it, and whether the statement is consistent across the page, label, quotation and terms. A single inconsistency should be resolved before the material is used in a regulated or audited environment.",
            "A final check is to read the physical label as if you were the receiving technician. Can the product name, lot, fill and research-use statement be read without a magnifier? Is the label attached to the correct container? A label that is technically compliant but impractical at the bench is still a failure in the receiving process. If the label fails this check, document the issue and request a correction before use.",
        ], """<table class="data-table">
<thead><tr><th>Review</th><th>Pass</th><th>Action if fail</th></tr></thead>
<tbody>
<tr><td>Page statement</td><td>Visible and specific</td><td>Ask for the governing term</td></tr>
<tr><td>Label statement</td><td>Present and legible</td><td>Request a corrected label</td></tr>
<tr><td>Claims</td><td>No dosing or medical claim</td><td>Escalate to compliance review</td></tr>
<tr><td>Documents</td><td>Consistent lot and use statement</td><td>Hold the material</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "ghk-cu", "nad-plus", "cbd"],
    "faqs": [
        ("Does research-use-only mean the material is unregulated?", "No. It describes the intended use; local import, licensing and institutional requirements still apply."),
        ("Can a supplier provide dosing guidance?", "A research-material supplier should not provide dosing or medical guidance. The catalogue is for laboratory research and formulation evaluation."),
        ("Why does the label matter?", "The label is part of the use restriction and the traceability record. It should match the product page and the terms."),
        ("What if the website says research-only but the label does not?", "Ask the supplier for a written clarification and a corrected label tied to the lot. Do not assume the website statement covers the physical unit."),
        ("Is RUO the same as a quality grade?", "No. RUO is a use restriction. Purity and identity are separate analytical questions."),
        ("Can a buyer use a research peptide in a cosmetic prototype?", "Formulation evaluation is a research use, but the buyer remains responsible for the regulatory status of the prototype and the claims made about it."),
        ("What should I keep with the batch record?", "The label, lot number, COA, SDS and incoming inspection record. These documents should all refer to the same product and lot."),
        ("Does an RUO statement guarantee import clearance?", "No. Import clearance depends on the destination and the product. The buyer and its broker remain responsible for local requirements."),
    ],
    "related": ["verify-research-peptide-supplier", "import-documentation-research-peptides", "peptide-coa-red-flags"],
}
