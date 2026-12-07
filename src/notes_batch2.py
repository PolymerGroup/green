# -*- coding: utf-8 -*-
"""Batch 2: Research Notes #6-#10."""

BATCH2 = {}

BATCH2["custom-peptide-fill-finish"] = {
    "slug": "custom-peptide-fill-finish",
    "kicker": "Custom supply",
    "title": "Custom Peptide Fill/Finish: Vial, Label and Kit Specification Checklist",
    "h1": "Custom peptide fill/finish: vial, label and kit specification checklist",
    "description": "A buyer checklist for custom peptide fill/finish: fill weight, container, closure, label, release testing and change control.",
    "summary": "Custom fill/finish changes the pack, not the molecule. The buyer should fix the fill weight, container, closure, label and release scope before the quotation is finalised.",
    "rich": True,
    "intro": [
        "Custom fill/finish is useful when a catalogue kit does not match the target fill, container or label. It also adds variables that must be controlled in the specification.",
        "This checklist covers the decisions that should be fixed before a custom quotation is issued.",
    ],
    "sections": [
        ("Custom fill starts with the container", [
            "A fill/finish project is a packaging project as much as a peptide project. The same lyophilized powder can behave differently in a 2 mL vial, a 10 mL vial or a low-binding container. The buyer should state the container, closure, fill weight and headspace before asking for a price.",
            "The supplier should confirm that the container and closure are compatible with the material and the intended handling. If the container is customer-supplied, cleaning, sterility and dimensional checks need to be agreed before production.",
        ], """<table class="data-table">
<thead><tr><th>Variable</th><th>Buyer decision</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Container</td><td>Type, size and material</td><td>Affects fill, recovery and compatibility</td></tr>
<tr><td>Closure</td><td>Stopper, seal and crimp</td><td>Affects moisture and integrity</td></tr>
<tr><td>Fill weight</td><td>mg or mL per unit</td><td>Defines the SKU and label</td></tr>
<tr><td>Headspace</td><td>Normal or reduced</td><td>Affects moisture and handling</td></tr>
<tr><td>Desiccant</td><td>Required or not</td><td>Protects hygroscopic powder</td></tr>
</tbody></table>"""),
        ("The fill/finish specification", [
            "The specification should be written as a controlled document, not as a conversation. It should identify the product, the lot, the fill, the container, the closure, the label and the release tests. A quotation that only states a total quantity is not a fill/finish specification.",
            "For a kit, the number of vials, the per-vial fill and the kit configuration should be stated separately. For a bulk pack, the net weight and container count should be stated.",
        ], """<table class="data-table">
<thead><tr><th>Specification field</th><th>Example format</th><th>Release record</th></tr></thead>
<tbody>
<tr><td>Product</td><td>Name, CAS/sequence and form</td><td>COA and label</td></tr>
<tr><td>Fill</td><td>2 mg per vial; 10 vials per kit</td><td>Fill record</td></tr>
<tr><td>Container</td><td>2 mL clear glass vial</td><td>Container specification</td></tr>
<tr><td>Closure</td><td>Blue stopper and aluminium seal</td><td>Closure record</td></tr>
<tr><td>Label</td><td>Product, fill, lot, storage, RUO</td><td>Label reconciliation</td></tr>
<tr><td>Release</td><td>Appearance, identity, purity, fill</td><td>COA and batch record</td></tr>
</tbody></table>"""),
        ("Container, closure and label compatibility", [
            "The label is part of the pack, not a decorative add-on. It should carry the product identity, the fill, the lot, the storage condition and the research-use statement. If the label is customer-supplied, the artwork and text should be approved before production.",
            "For a product with more than one format, the label must match the format. A liquid configuration should not carry an mg/vial label, and a powder vial should not carry a mL label. The same rule applies to the product image used in the catalogue.",
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>Question</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Container compatibility</td><td>Is the material compatible with the glass and closure?</td><td>Compatibility statement</td></tr>
<tr><td>Fill accuracy</td><td>What is the fill tolerance?</td><td>Fill verification record</td></tr>
<tr><td>Label text</td><td>Does it match the product and format?</td><td>Approved artwork</td></tr>
<tr><td>Label placement</td><td>Can the lot and fill be read?</td><td>Label photo</td></tr>
<tr><td>Research-use statement</td><td>Is it visible on the unit?</td><td>Label proof</td></tr>
</tbody></table>"""),
        ("Release testing and documentation", [
            "The release scope should say whether the COA covers the bulk material, the filled unit or both. A fill/finish project may need additional checks such as fill weight, container integrity, label reconciliation and appearance of the filled unit.",
            "The buyer should request the batch record for the fill step, not only the bulk COA. The record should show the lot, the fill, the container, the label and the release decision.",
        ], """<table class="data-table">
<thead><tr><th>Release item</th><th>Bulk COA</th><th>Filled-unit record</th></tr></thead>
<tbody>
<tr><td>Identity and purity</td><td>Usually</td><td>May reference the bulk lot</td></tr>
<tr><td>Fill weight</td><td>No</td><td>Required</td></tr>
<tr><td>Container integrity</td><td>No</td><td>Required</td></tr>
<tr><td>Label reconciliation</td><td>No</td><td>Required</td></tr>
<tr><td>Final release</td><td>Bulk release</td><td>Filled-unit release</td></tr>
</tbody></table>"""),
        ("Change control and label reconciliation", [
            "A custom pack should have a change-control route. If the container, closure, label, fill or release test changes after approval, the buyer should know before the next batch is produced.",
            "Label reconciliation is a simple but important control: the number of labels issued, used, damaged and destroyed should match the number of units. Without it, a label mix-up is difficult to detect after dispatch.",
        ], """<table class="data-table">
<thead><tr><th>Change</th><th>Notification</th><th>Buyer action</th></tr></thead>
<tbody>
<tr><td>Container or closure</td><td>Before production</td><td>Re-approve compatibility</td></tr>
<tr><td>Fill or kit count</td><td>Before production</td><td>Update SKU and label</td></tr>
<tr><td>Label artwork</td><td>Before print</td><td>Approve proof</td></tr>
<tr><td>Release test</td><td>Before release</td><td>Confirm acceptance criteria</td></tr>
</tbody></table>"""),
        ("A buyer acceptance checklist", [
            "Use the checklist below for the quotation, the approval and the incoming inspection. Each line should have an owner and a record.",
        ], """<table class="data-table">
<thead><tr><th>#</th><th>Acceptance check</th><th>Record</th></tr></thead>
<tbody>
<tr><td>1</td><td>Product, form and lot identified</td><td>Specification and COA</td></tr>
<tr><td>2</td><td>Container and closure specified</td><td>Pack specification</td></tr>
<tr><td>3</td><td>Fill and tolerance specified</td><td>Fill record</td></tr>
<tr><td>4</td><td>Label approved</td><td>Artwork proof</td></tr>
<tr><td>5</td><td>Release scope agreed</td><td>Quotation and COA</td></tr>
<tr><td>6</td><td>Change control agreed</td><td>Quality agreement</td></tr>
<tr><td>7</td><td>Incoming inspection completed</td><td>Receiving record</td></tr>
</tbody></table>"""),
        ("Project timeline and dependencies", [
            "A custom fill project has several dependencies that run in parallel: container and closure availability, label artwork approval, fill-line scheduling and release testing. If the container is on a long lead time, the project can be delayed even when the peptide is ready.",
            "The buyer should ask for a project timeline with named stages: specification freeze, container/closure confirmation, artwork approval, first-article production, buyer approval, release and dispatch. Each stage should have an owner and an acceptance criterion.",
            "Build a buffer for artwork and first-article review. A label correction after printing is cheaper than a relabel after filling, and a first-article review before the full run is cheaper than rejecting a completed batch.",
        ], """<table class="data-table">
<thead><tr><th>Stage</th><th>Dependency</th><th>Buyer decision</th></tr></thead>
<tbody>
<tr><td>Specification freeze</td><td>Product, fill, container and label</td><td>Approve the written specification</td></tr>
<tr><td>Container/closure</td><td>Availability and compatibility</td><td>Confirm or supply</td></tr>
<tr><td>Artwork</td><td>Text, layout and regulatory wording</td><td>Approve the proof</td></tr>
<tr><td>First article</td><td>Filled unit and label</td><td>Approve before full run</td></tr>
<tr><td>Release</td><td>Tests and batch record</td><td>Accept the COA</td></tr>
</tbody></table>"""),
        ("Buyer and filler responsibilities", [
            "The buyer owns the specification, the artwork, the acceptance criteria and the decision to release the material for the intended research use. The filler owns the fill process, the batch record, the label reconciliation and the release testing within the agreed scope.",
            "A clear responsibility matrix prevents the most common dispute: the buyer assumes the filler checked the label, while the filler assumes the buyer approved the artwork. Both should have a signed approval record.",
            "If the filler is a subcontractor, the contracting supplier remains responsible for the buyer-facing specification and documents unless the agreement says otherwise. The buyer should know who is answering for the batch.",
        ], """<table class="data-table">
<thead><tr><th>Activity</th><th>Buyer</th><th>Filler / supplier</th></tr></thead>
<tbody>
<tr><td>Product specification</td><td>Defines requirement</td><td>Confirms feasibility</td></tr>
<tr><td>Artwork and label text</td><td>Approves</td><td>Prints and reconciles</td></tr>
<tr><td>Fill and container</td><td>Specifies</td><td>Executes and records</td></tr>
<tr><td>Release testing</td><td>Sets acceptance criteria</td><td>Tests and reports</td></tr>
<tr><td>Batch release</td><td>Accepts the lot</td><td>Releases within scope</td></tr>
</tbody></table>"""),
        ("A short specification review", [
            "Before approving a custom fill, read the specification as if you were the operator who has to execute it. Can the fill be measured? Is the container identified? Is the label unambiguous? If the answer depends on a conversation, the specification is not finished.",
            "Check the catalogue SKU against the custom request. A custom project should not silently change the product identity, the salt form or the release test. If it does, the change should be visible and approved.",
            "Finally, confirm who signs the approval and what record is kept. A specification that is approved only by email is harder to retrieve than a controlled document with a revision number.",
        ]),
        ("Documentation handover", [
            "At the end of a custom fill project, the buyer should receive a document package that can stand alone: the approved specification, the batch record summary, the COA, the label proof and the reconciliation record. If the package depends on a chat thread, it is not a handover.",
            "Check that the lot number on the label, the COA and the invoice is the same. A mismatch at this stage is much easier to resolve than after the material has been distributed to a laboratory.",
        ]),
        ("A note on release scope", [
            "The release scope is the sentence that prevents confusion later. It should say whether the COA covers the bulk material, the filled unit or both, and which tests were performed on which stage. If the sentence is missing from the quotation, ask for it before the project starts, not after the first batch is packed.",
        ]),
        ("When custom fill is not the right route", [
            "Custom fill is not automatically better than a catalogue kit. If the standard kit already fits the research workflow, a custom pack adds cost, lead time and approval work without adding scientific value.",
            "Use custom fill when the fill, container, label or kit configuration is a real requirement. Use a catalogue SKU when the requirement is already met; it is easier to compare, reorder and document.",
            "The best custom project is the one with the fewest variables that are not necessary. Every added variable needs a specification, an approval and a record. If the buyer cannot say why a variable is required, it should probably be removed.",
        ]),
    ],
    "products": ["bpc-157", "ghk-cu", "glow", "klow"],
    "faqs": [
        ("What is the minimum for a custom fill?", "Minimums depend on the product, container and quantity. Request a quotation with the target fill and quantity."),
        ("Can I supply my own vials?", "Customer-supplied containers can be evaluated, but compatibility, cleaning and sterility requirements must be agreed before production."),
        ("Is the COA issued for the filled vial?", "Confirm the release scope in the quotation. It may cover the bulk material, the filled unit or both."),
        ("Can the label carry our brand?", "Customer-specific labels can be quoted after artwork and text approval. The label must still carry the product, lot, fill, storage and research-use statement."),
        ("How is fill weight verified?", "Ask for the fill verification method and tolerance. The batch record should show the result for the filled units."),
        ("Can I change the fill after approval?", "A fill change is a specification change. It should go through change control and may require a new label and release plan."),
        ("Do you fill liquids and powders?", "The current catalogue includes lyophilized powders and selected liquid configurations. Confirm the exact product and format before requesting a custom fill."),
        ("What should I inspect on receipt?", "Product, lot, fill, container, closure, label, research-use statement and the COA-to-label match."),
    ],
    "related": ["peptide-oem-odm-qualification", "bulk-powder-packaging", "peptide-batch-traceability"],
}

BATCH2["peptide-oem-odm-qualification"] = {
    "slug": "peptide-oem-odm-qualification",
    "kicker": "OEM/ODM qualification",
    "title": "How to Qualify a Peptide OEM/ODM Partner: Capability, IP and Change Control",
    "h1": "How to qualify a peptide OEM/ODM partner: capability, IP and change control",
    "description": "A qualification guide for peptide OEM/ODM projects: capability boundary, quality system, IP, minimums, project control and change notification.",
    "summary": "An OEM/ODM qualification should establish what the partner controls, what it sources, and how it documents a custom project. Capability claims should be matched to evidence.",
    "rich": True,
    "intro": [
        "A peptide OEM/ODM project can involve formulation, fill/finish, labelling and documentation. The qualification process should separate the partner's own capabilities from the capabilities of its production network.",
        "This note is a buyer-side framework, not a claim about any specific supplier.",
    ],
    "sections": [
        ("What OEM/ODM means in a peptide project", [
            "OEM usually means the buyer defines the product and the partner makes or packs it to that specification. ODM can include formulation or design work by the partner. The two models create different questions about ownership, change control and technical responsibility.",
            "The first qualification question is therefore not “can you make it?” but “which steps do you control, and which steps are subcontracted?” A clear boundary is more useful than a broad full-service claim.",
        ], """<table class="data-table">
<thead><tr><th>Model</th><th>Buyer provides</th><th>Partner provides</th></tr></thead>
<tbody>
<tr><td>OEM</td><td>Specification, artwork and acceptance criteria</td><td>Manufacture, fill, pack and release to spec</td></tr>
<tr><td>ODM</td><td>Target application and constraints</td><td>Formulation or design input plus production</td></tr>
<tr><td>Hybrid</td><td>Defined specification plus joint development</td><td>Selected development and production steps</td></tr>
</tbody></table>"""),
        ("Capability boundary", [
            "Ask for a step-by-step map: synthesis, purification, lyophilization, fill, labelling, testing and release. For each step, ask whether it is in-house, subcontracted or not offered. The answers should be consistent with the quality records.",
            "If a step is subcontracted, ask how the partner controls it: supplier approval, incoming checks, batch records, change notification and release responsibility. The buyer should not have to discover the subcontractor after the first batch.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Question</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Synthesis</td><td>In-house or subcontracted?</td><td>Site list and batch record</td></tr>
<tr><td>Purification</td><td>Which method and who releases it?</td><td>Method and COA</td></tr>
<tr><td>Lyophilization</td><td>Cycle and equipment controlled?</td><td>Batch record</td></tr>
<tr><td>Fill/finish</td><td>Container, fill and label control?</td><td>Fill record</td></tr>
<tr><td>Testing</td><td>In-house or external laboratory?</td><td>Method and report</td></tr>
</tbody></table>"""),
        ("Quality system and IP", [
            "Review the quality system, change control, deviation/CAPA and batch-release process. For a custom formulation, agree the ownership of the formulation, the artwork and the analytical data in writing.",
            "Ask how confidential information is handled and who can access the project records. A partner that cannot explain its IP boundary is difficult to integrate into a long-term program.",
        ], """<table class="data-table">
<thead><tr><th>Area</th><th>Document to request</th><th>Buyer decision</th></tr></thead>
<tbody>
<tr><td>Quality system</td><td>Quality manual or equivalent</td><td>Is the scope relevant?</td></tr>
<tr><td>Change control</td><td>Procedure and notification triggers</td><td>Will the buyer be told?</td></tr>
<tr><td>Deviation/CAPA</td><td>Procedure and example record</td><td>Is the process closed-loop?</td></tr>
<tr><td>IP ownership</td><td>Formulation, artwork and data terms</td><td>Who owns what?</td></tr>
<tr><td>Confidentiality</td><td>NDA and access control</td><td>Who can see the project?</td></tr>
</tbody></table>"""),
        ("Project control", [
            "Define the specification, acceptance criteria, sample approval step and change-control route before production. A project without a written specification is difficult to audit later.",
            "Set a cadence for project reviews: specification freeze, sample approval, first-article review, release and post-release follow-up. Each stage should have a named owner on both sides.",
        ], """<table class="data-table">
<thead><tr><th>Stage</th><th>Output</th><th>Approval</th></tr></thead>
<tbody>
<tr><td>Specification</td><td>Product, pack, tests and limits</td><td>Buyer technical and QA</td></tr>
<tr><td>Sample</td><td>Material and documents</td><td>Buyer evaluation</td></tr>
<tr><td>First article</td><td>Filled unit and label</td><td>Buyer approval</td></tr>
<tr><td>Release</td><td>COA and batch record</td><td>Partner release function</td></tr>
<tr><td>Change</td><td>Change notice</td><td>Buyer re-approval</td></tr>
</tbody></table>"""),
        ("Qualification decision", [
            "A partner can be approved for one scope and not another. For example, a partner may be qualified for standard fill/finish but not for a custom formulation or a new container. Record the approved scope explicitly.",
            "Use a decision table with evidence, open actions and a review date. The goal is not a permanent pass; it is a documented approval for a defined project.",
        ], """<table class="data-table">
<thead><tr><th>Decision</th><th>Meaning</th><th>Next step</th></tr></thead>
<tbody>
<tr><td>Approved</td><td>Scope and evidence meet the requirement</td><td>Proceed to project</td></tr>
<tr><td>Conditional</td><td>Limited gap with an action plan</td><td>Proceed with controls</td></tr>
<tr><td>Not approved</td><td>Critical gap or unclear capability</td><td>Do not start</td></tr>
</tbody></table>"""),
        ("Capacity, minimums and commercial terms", [
            "A custom peptide project has a minimum batch size because setup, cleaning, fill and release work do not scale down indefinitely. The buyer should ask what drives the minimum: the synthesis batch, the fill run, the container order or the analytical release.",
            "Capacity should be discussed as a range, not a single promise. Ask for the minimum, the typical batch, the maximum per run and the lead time for each. A supplier that can make a small batch may not be able to repeat it at the same price.",
            "Commercial terms should state the price basis, the currency, the validity, the payment schedule and what happens if the buyer changes the specification after the deposit. A custom project is not a catalogue order with a different label.",
        ], """<table class="data-table">
<thead><tr><th>Commercial item</th><th>Question</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Minimum batch</td><td>What drives the minimum?</td><td>Quotation</td></tr>
<tr><td>Price basis</td><td>Per batch, per vial or per gram?</td><td>Quotation line</td></tr>
<tr><td>Setup cost</td><td>Is it one-time or per run?</td><td>Quotation</td></tr>
<tr><td>Lead time</td><td>From deposit or from artwork approval?</td><td>Project timeline</td></tr>
<tr><td>Change cost</td><td>What if the spec changes?</td><td>Change-control clause</td></tr>
</tbody></table>"""),
        ("Technology transfer", [
            "Technology transfer is the handover of the product and process knowledge needed to make the batch consistently. It can include the specification, analytical methods, container/closure details, fill parameters, label artwork and acceptance criteria.",
            "A transfer should include a sample or reference material where appropriate, a documented question-and-answer step and a first-article review. The buyer should not assume that a catalogue page is a transfer package.",
            "If the partner already makes a similar product, the transfer may be shorter. It is still a transfer: the buyer's specification, not the partner's standard product, is the requirement.",
        ], """<table class="data-table">
<thead><tr><th>Transfer item</th><th>Buyer provides</th><th>Partner confirms</th></tr></thead>
<tbody>
<tr><td>Specification</td><td>Product, tests and limits</td><td>Feasibility</td></tr>
<tr><td>Analytical methods</td><td>Methods or acceptance criteria</td><td>Capability</td></tr>
<tr><td>Container/closure</td><td>Dimensions and material</td><td>Compatibility</td></tr>
<tr><td>Fill parameters</td><td>Fill and tolerance</td><td>Line capability</td></tr>
<tr><td>Label</td><td>Artwork and text</td><td>Print and reconciliation</td></tr>
</tbody></table>"""),
        ("Red flags", [
            "Be cautious when every step is described as in-house but the site list is vague, when the partner cannot name the release function, or when change notification is treated as optional. Those are project-control problems.",
            "A partner does not need to do everything. It needs to be clear about what it does, who controls the subcontracted step and how the buyer will be notified when something changes.",
        ]),
        ("What a good first article looks like", [
            "A first article is not just a sample of the product. It is a sample of the finished pack: the correct container, closure, fill, label, lot and release documents. The buyer should approve the article against the specification, not against a verbal description.",
            "If the first article is acceptable, record the approval and use it as the reference for the full run. If it is not, correct the specification or the process before scaling. A full run is not the place to discover a label error.",
        ]),
        ("A final qualification question", [
            "The final question is not whether the partner has a quality system, but whether the partner can show that the system controlled this project. Ask for the records that will exist after the batch: the approved specification, the batch record, the release decision and the change history.",
            "If the answer is a process description without records, the qualification is incomplete. A quality system is demonstrated by records, not by a certificate on the wall.",
        ], """<table class="data-table">
<thead><tr><th>Final question</th><th>Evidence</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>Can the batch be traced?</td><td>Lot, batch record and COA</td><td>Required</td></tr>
<tr><td>Is the change controlled?</td><td>Approved change notice</td><td>Required</td></tr>
<tr><td>Is the release named?</td><td>Release record</td><td>Required</td></tr>
<tr><td>Is the scope clear?</td><td>Project specification</td><td>Required</td></tr>
</tbody></table>"""),
        ("A practical approval memo", [
            "A one-page approval memo is often more useful than a long scorecard. It should state the scope, the evidence reviewed, the open actions, the approved use and the re-review trigger.",
            "For example, the memo might approve a partner for a defined fill/finish scope but exclude a new container until compatibility data are provided. That is a clearer decision than a general “approved” status.",
            "The memo should be dated and owned. When the project changes, the owner can reopen the decision rather than relying on memory.",
        ]),
        ("What to put in the agreement", [
            "The agreement should cover the specification, acceptance criteria, fill/pack details, release tests, change-control route, IP ownership, confidentiality and the records the buyer will receive.",
            "It should also state what happens if a batch fails, who pays for the investigation and how a replacement or credit is handled. Those terms are easier to agree before the first batch than after a dispute.",
            "A clear agreement does not guarantee a good batch. It does make the responsibilities visible, so a problem can be investigated without arguing about who was supposed to check the label or release the lot.",
            "A qualification that ends with a shared understanding of the scope, the records and the change route is more useful than a long capability presentation. The buyer should be able to explain the partner's role to an auditor without referring to a sales deck. That is the practical test of a completed qualification, and it should be recorded before the first purchase order.",
        ]),
    ],
    "products": ["bpc-157", "ghk-cu", "glow", "klow"],
    "faqs": [
        ("What is the difference between OEM and ODM?", "OEM generally follows the buyer's specification; ODM may include formulation or design work by the supplier. Confirm the scope in the agreement."),
        ("Should the partner disclose subcontractors?", "Yes. The buyer should know which steps are subcontracted and how those steps are controlled."),
        ("What documents should be agreed before production?", "Specification, artwork, fill/finish details, release tests, change-control route and confidentiality terms."),
        ("How do I verify a partner's quality system?", "Request the quality manual or equivalent, a batch record summary, a COA and the change-control/CAPA procedures."),
        ("Can a partner be approved for only one product?", "Yes. Approval should be scoped to the product, pack and process reviewed, not to the whole company."),
        ("Who owns a custom formulation?", "That must be agreed in writing. Do not assume the buyer owns the formulation or the analytical data without a contract."),
        ("What is a critical qualification gap?", "A gap that prevents identity, traceability or release from being demonstrated. It should block approval until closed."),
        ("How often should the partner be re-qualified?", "When the product, site, process, container or quality system changes, or at a defined periodic interval."),
    ],
    "related": ["custom-peptide-fill-finish", "peptide-supplier-audit-checklist", "peptide-batch-traceability"],
}

BATCH2["import-documentation-research-peptides"] = {
    "slug": "import-documentation-research-peptides",
    "kicker": "Import reference",
    "title": "Import Documentation for Research Peptides: Invoice, COA, SDS and Broker Questions",
    "h1": "Import documentation for research peptides: invoice, COA, SDS and broker questions",
    "description": "A reference on commercial invoice, packing list, COA, SDS, Incoterm and customs broker questions for research peptide imports.",
    "summary": "Import clearance depends on the destination, the product and the buyer's registration status. The supplier can provide product documents, but the importer remains responsible for local requirements.",
    "rich": True,
    "intro": [
        "Research peptide imports usually involve a commercial invoice, packing list, COA, SDS and a customs broker. The exact requirements vary by country and by product.",
        "This note describes the documents a buyer can request and the questions to route to a qualified customs broker.",
    ],
    "sections": [
        ("Import documents are a chain", [
            "A shipment is cleared on a set of documents that must agree with one another. The invoice, packing list, label, COA and SDS should identify the same product, quantity and form. One inconsistent description can create a delay even when the product itself is fine.",
            "The buyer should treat the document set as a chain: seller, buyer, product, value, quantity, origin, destination, Incoterm and use. If one link is missing, the broker has to stop and ask.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Main purpose</th><th>Consistency check</th></tr></thead>
<tbody>
<tr><td>Commercial invoice</td><td>Seller, buyer, value and terms</td><td>Matches order and packing list</td></tr>
<tr><td>Packing list</td><td>Packages, contents and weight</td><td>Matches invoice and labels</td></tr>
<tr><td>COA</td><td>Product identity and lot result</td><td>Matches product, lot and pack</td></tr>
<tr><td>SDS</td><td>Handling and hazard information</td><td>Matches product and form</td></tr>
<tr><td>Import permit</td><td>Destination-specific authorisation</td><td>Matches importer and product</td></tr>
</tbody></table>"""),
        ("Invoice, packing list and Incoterm", [
            "The commercial invoice should identify the seller, the buyer, the product, the quantity, the unit value, the currency and the Incoterm. The packing list should show the number of packages and their contents. The two should not describe different quantities.",
            "The Incoterm decides who arranges freight, insurance and import clearance. It should be stated in the quotation and repeated on the invoice. A delivered price without a named term is not a complete commercial term.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Invoice</th><th>Packing list</th></tr></thead>
<tbody>
<tr><td>Seller / buyer</td><td>Legal names and addresses</td><td>Consignee</td></tr>
<tr><td>Product</td><td>Name and description</td><td>Contents per package</td></tr>
<tr><td>Quantity</td><td>Units and value</td><td>Pack count and net weight</td></tr>
<tr><td>Incoterm</td><td>Named place and term</td><td>Matches shipment</td></tr>
</tbody></table>"""),
        ("COA, SDS and broker questions", [
            "The COA supports the product identity and lot result. The SDS supports handling and hazard communication. Neither replaces an import permit or a customs classification.",
            "A broker may ask for the product name, CAS, intended use, composition, country of origin, value and the applicable tariff code. The supplier can provide product facts; the importer and broker should confirm the classification for the destination.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Who answers</th><th>Document</th></tr></thead>
<tbody>
<tr><td>What is the product?</td><td>Supplier</td><td>COA / specification</td></tr>
<tr><td>What is the intended use?</td><td>Buyer</td><td>Research-use statement</td></tr>
<tr><td>What is the tariff code?</td><td>Broker / authority</td><td>Classification advice</td></tr>
<tr><td>Is a permit required?</td><td>Buyer / authority</td><td>Import permit</td></tr>
<tr><td>Who clears customs?</td><td>Buyer / broker</td><td>Incoterm and broker mandate</td></tr>
</tbody></table>"""),
        ("Destination-specific checks", [
            "The same product can require different documents in different countries. Check the destination's import rules, licensing requirements and restricted-use list before the shipment is booked.",
            "Do not rely on a supplier's general statement that a product is “research use only” as proof of import eligibility. RUO describes the intended use; it is not a customs ruling.",
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>Question</th><th>Owner</th></tr></thead>
<tbody>
<tr><td>Import licence</td><td>Is a permit required for this product?</td><td>Buyer / broker</td></tr>
<tr><td>Restricted list</td><td>Is the product or quantity restricted?</td><td>Buyer / authority</td></tr>
<tr><td>Labelling</td><td>Does the destination require specific wording?</td><td>Buyer / broker</td></tr>
<tr><td>Tax and duty</td><td>What is the landed cost?</td><td>Broker</td></tr>
<tr><td>Carrier</td><td>Does the carrier accept the material?</td><td>Supplier / carrier</td></tr>
</tbody></table>"""),
        ("Missing or inconsistent documents", [
            "If a document is missing, ask for it before the shipment is booked. If a document is inconsistent, correct it at the source rather than asking the broker to work around it.",
            "A common example is a product described by a catalogue name on the invoice but by a different name on the COA. The broker may treat that as a different product. Use the same identity across the document set.",
        ], """<table class="data-table">
<thead><tr><th>Problem</th><th>Risk</th><th>Fix</th></tr></thead>
<tbody>
<tr><td>Missing COA</td><td>Product identity cannot be checked</td><td>Request the lot COA</td></tr>
<tr><td>Name mismatch</td><td>Classification or permit delay</td><td>Align invoice, label and COA</td></tr>
<tr><td>No Incoterm</td><td>Unclear who clears customs</td><td>State the term in writing</td></tr>
<tr><td>Value mismatch</td><td>Customs query</td><td>Correct the invoice</td></tr>
</tbody></table>"""),
        ("A pre-shipment checklist", [
            "Use one checklist for the supplier and one for the importer. The supplier confirms the product documents; the importer confirms the destination requirements. The shipment should not leave until both are complete.",
        ], """<table class="data-table">
<thead><tr><th>#</th><th>Pre-shipment check</th><th>Owner</th></tr></thead>
<tbody>
<tr><td>1</td><td>Invoice and packing list agree</td><td>Supplier</td></tr>
<tr><td>2</td><td>COA matches product and lot</td><td>Supplier</td></tr>
<tr><td>3</td><td>SDS matches product and form</td><td>Supplier</td></tr>
<tr><td>4</td><td>Incoterm stated</td><td>Both</td></tr>
<tr><td>5</td><td>Permit or licence confirmed</td><td>Buyer</td></tr>
<tr><td>6</td><td>Broker mandate confirmed</td><td>Buyer</td></tr>
</tbody></table>"""),
        ("Working with a customs broker", [
            "A customs broker is the buyer's agent for entry, not the supplier's agent. The broker needs the commercial invoice, packing list, product description, value, origin, destination and the importer's details. The supplier can provide product facts, but the broker acts for the importer.",
            "Ask the broker early whether the product needs a permit, a specific label or a particular classification. It is easier to change a document before the shipment than to resolve a hold after arrival.",
            "Do not ask the supplier to guess an HS code for the destination. A classification opinion from a broker or authority is more defensible than a supplier's general statement.",
        ], """<table class="data-table">
<thead><tr><th>Broker question</th><th>Who provides</th><th>Document</th></tr></thead>
<tbody>
<tr><td>What is the product?</td><td>Supplier</td><td>COA / specification</td></tr>
<tr><td>What is the value?</td><td>Supplier / buyer</td><td>Commercial invoice</td></tr>
<tr><td>What is the use?</td><td>Buyer</td><td>Research-use statement</td></tr>
<tr><td>What is the classification?</td><td>Broker / authority</td><td>Classification advice</td></tr>
<tr><td>Who is the importer?</td><td>Buyer</td><td>Importer record</td></tr>
</tbody></table>"""),
        ("Post-clearance records", [
            "Keep the entry documentation with the batch records. The file should show the invoice, packing list, COA, SDS, entry number and any permit used for the shipment.",
            "If a customs authority later asks about the product or the value, the buyer should be able to reconstruct the shipment from its own records, not only from the supplier's email.",
            "A post-clearance review can also reveal recurring document problems. If the same mismatch appears on every shipment, fix the template rather than correcting each invoice manually.",
        ], """<table class="data-table">
<thead><tr><th>Record</th><th>Why keep it</th><th>Owner</th></tr></thead>
<tbody>
<tr><td>Commercial invoice</td><td>Value and terms</td><td>Buyer / broker</td></tr>
<tr><td>Packing list</td><td>Contents and weights</td><td>Buyer / broker</td></tr>
<tr><td>Entry number</td><td>Proof of clearance</td><td>Broker</td></tr>
<tr><td>COA and SDS</td><td>Product identity and handling</td><td>Buyer</td></tr>
<tr><td>Permit</td><td>Destination compliance</td><td>Buyer</td></tr>
</tbody></table>"""),
        ("A final document check", [
            "The last check is not a new document; it is a consistency check. Read the invoice, packing list, COA and label together and confirm that the product, quantity, lot and form match. If one document uses a different name, fix it before booking.",
            "A clean file is easier for the broker, the carrier and the receiving laboratory. It is also easier to defend if the shipment is later reviewed.",
        ], """<table class="data-table">
<thead><tr><th>Final check</th><th>Match</th><th>Owner</th></tr></thead>
<tbody>
<tr><td>Product name</td><td>Invoice, COA, label</td><td>Supplier</td></tr>
<tr><td>Quantity</td><td>Invoice, packing list</td><td>Supplier</td></tr>
<tr><td>Lot</td><td>COA, label</td><td>Supplier</td></tr>
<tr><td>Incoterm</td><td>Quote, invoice</td><td>Buyer / supplier</td></tr>
</tbody></table>"""),
        ("A last look before booking", [
            "Before the shipment is booked, read the invoice, packing list and COA side by side. Check the product name, quantity, lot, destination and Incoterm. A two-minute review can prevent a two-week customs delay.",
            "If the buyer uses a forwarder, send the forwarder the same document set and ask for a written confirmation that the paperwork is complete for the destination. The forwarder sees the shipment from a different angle.",
        ]),
        ("A document set that survives review", [
            "A good import file tells a complete story without a follow-up email. The invoice and packing list agree, the COA matches the product and lot, the SDS matches the form, and the Incoterm explains who does what.",
            "Before the shipment leaves, ask a colleague who did not prepare the file to review it. A fresh reader will notice the mismatch that the preparer has learned to ignore.",
            "After clearance, file the entry documents with the batch record. The next shipment can reuse the template, but the product and lot details must be checked again.",
        ]),
        ("What the supplier cannot decide", [
            "A supplier cannot decide the importer's local compliance position, guarantee customs clearance or provide a legally binding tariff classification for every destination. Those questions belong to the importer and its broker.",
            "The supplier's role is to provide accurate product and commercial documents and to cooperate with the broker. The buyer's role is to confirm the import route before the order.",
            "A clean import file is not a guarantee of clearance, but it reduces the number of avoidable questions. The importer should keep the file complete enough to answer a query without asking the supplier to reconstruct the shipment later.",
            "The final test is whether a colleague can understand the shipment from the file alone. If the product, value, Incoterm and importer are not obvious, the file needs another pass before it is filed or reused. A complete file is also easier to hand to a broker when a shipment is delayed, and easier to defend in a post-clearance review. The file should be stored with the batch record, not only in an email inbox.",
        ]),
    ],
    "products": ["bpc-157", "nad-plus", "nmn", "cbd"],
    "faqs": [
        ("Which documents are usually requested?", "Commercial invoice, packing list, COA and SDS are common; additional certificates may be required by the destination."),
        ("Who is responsible for import clearance?", "The importer and its broker are responsible for local clearance and licensing. The supplier provides product documents and cooperates with the broker."),
        ("Can SR Biotek recommend an HS code?", "Classification should be confirmed with a qualified customs broker or local authority for the destination and product."),
        ("Does research-use-only mean no import permit?", "No. RUO describes the intended use; import and licensing requirements still apply."),
        ("What if the invoice and COA use different product names?", "Ask the supplier to align the identity across the documents before shipment. A mismatch can delay clearance."),
        ("Should freight be included on the invoice?", "State the Incoterm and what it covers. The invoice should match the commercial terms in the quotation."),
        ("Can I use my own broker?", "Yes. Provide the broker details and the desired Incoterm in the RFQ; the buyer remains responsible for clearance unless agreed otherwise."),
        ("What should I check on arrival?", "Package condition, label, lot, quantity, COA/SDS match and any customs release documentation."),
    ],
    "related": ["research-use-only-compliance", "compare-peptide-quotes", "verify-research-peptide-supplier"],
}

BATCH2["hplc-purity-vs-peptide-content"] = {
    "slug": "hplc-purity-vs-peptide-content",
    "kicker": "Analytical deep dive",
    "title": "HPLC Purity vs Peptide Content: Why the Two Numbers Do Not Agree",
    "h1": "HPLC purity vs peptide content: why the two numbers do not agree",
    "description": "A technical note explaining HPLC area purity, peptide content, assay and net-peptide basis, and how to compare them on a COA.",
    "summary": "HPLC purity and peptide content answer different questions. HPLC purity is a separation result; peptide content or assay is a quantitative measure of the peptide present.",
    "rich": True,
    "intro": [
        "A purity number is often treated as a single quality score. In practice, a chromatogram, an assay and a net-peptide calculation can produce different numbers for the same lot.",
        "This note explains the distinction and the questions a buyer can ask.",
    ],
    "sections": [
        ("Two numbers, two questions", [
            "HPLC purity asks how much of the detected chromatographic area belongs to the main peak. Peptide content asks how much peptide is present in the material. The first is a separation result; the second is a quantitative result.",
            "A lot can show a high main-peak area and still have a lower peptide content because the material contains water, counter-ions or other non-UV-visible components. Neither number is wrong; they answer different questions.",
        ], """<table class="data-table">
<thead><tr><th>Measurement</th><th>Question answered</th><th>Typical basis</th></tr></thead>
<tbody>
<tr><td>HPLC area purity</td><td>How much of the detected peak area is the main peak?</td><td>Area % at a defined wavelength</td></tr>
<tr><td>Peptide content</td><td>How much peptide is present by mass?</td><td>Assay or net-peptide calculation</td></tr>
<tr><td>Water content</td><td>How much residual moisture is present?</td><td>Karl Fischer or equivalent</td></tr>
<tr><td>Counter-ion</td><td>What salt form is present?</td><td>Ion chromatography or titration</td></tr>
</tbody></table>"""),
        ("Purity, content and net peptide", [
            "Purity is usually reported as a percentage of peak area at a specified wavelength. It depends on the method, gradient, wavelength, integration and sample preparation.",
            "Content or assay is a quantitative measurement, often reported as mg peptide per vial or percentage by mass. It may require a reference standard, a validated method and correction for water or counter-ion content.",
        ], """<table class="data-table">
<thead><tr><th>Term</th><th>What it means</th><th>What it does not mean</th></tr></thead>
<tbody>
<tr><td>Area purity</td><td>Main peak share of detected area</td><td>Mass of peptide per vial</td></tr>
<tr><td>Assay</td><td>Quantitative content by a defined method</td><td>Absence of impurities</td></tr>
<tr><td>Net peptide</td><td>Peptide mass after corrections</td><td>A generic catalogue value</td></tr>
<tr><td>Counter-ion</td><td>Salt form associated with the peptide</td><td>Purity grade by itself</td></tr>
</tbody></table>"""),
        ("Why the numbers diverge", [
            "Water, counter-ions and residual processing materials can add mass that is not the peptide. A sample that is 95% area pure may still contain a significant non-peptide mass fraction depending on the form and handling.",
            "The method also matters. A different wavelength, gradient or integration rule can change the area percentage. Comparing two purity numbers without the method is not a like-for-like comparison.",
        ], """<table class="data-table">
<thead><tr><th>Source of difference</th><th>Affects purity?</th><th>Affects content?</th></tr></thead>
<tbody>
<tr><td>Water</td><td>Usually not directly</td><td>Yes, by mass</td></tr>
<tr><td>Counter-ion</td><td>Usually not directly</td><td>Yes, by mass</td></tr>
<tr><td>Integration</td><td>Yes</td><td>Indirectly</td></tr>
<tr><td>Wavelength</td><td>Yes</td><td>Method-dependent</td></tr>
<tr><td>Reference standard</td><td>No</td><td>Yes, for assay</td></tr>
</tbody></table>"""),
        ("Reading a COA", [
            "A useful COA states the method, the unit and the basis. If it reports “purity 99%” without saying whether that is area percentage or content, the buyer cannot tell which question was answered.",
            "If the buyer needs a net-peptide basis, the COA should state the calculation and the correction factors. Do not infer net peptide from the HPLC area alone.",
        ], """<table class="data-table">
<thead><tr><th>COA field</th><th>Good practice</th><th>Question to ask</th></tr></thead>
<tbody>
<tr><td>Purity</td><td>State HPLC area % and method</td><td>Is the method stated?</td></tr>
<tr><td>Assay</td><td>State method and reference standard</td><td>Is it validated?</td></tr>
<tr><td>Water</td><td>State method and result</td><td>Is it included in net mass?</td></tr>
<tr><td>Counter-ion</td><td>State identity and result</td><td>Is it corrected for?</td></tr>
</tbody></table>"""),
        ("Calculating on a common basis", [
            "To compare two lots or two suppliers, convert the results to a common basis. If one reports area purity and the other reports content, do not treat the numbers as equivalent. Ask for the underlying method and the mass balance.",
            "For a research decision, the relevant question may be the amount of peptide available for the experiment, not the main-peak area alone. That requires a content or net-peptide basis.",
        ], """<table class="data-table">
<thead><tr><th>Comparison</th><th>Valid?</th><th>Reason</th></tr></thead>
<tbody>
<tr><td>Area % vs area %</td><td>Conditional</td><td>Methods must match</td></tr>
<tr><td>Area % vs content %</td><td>No</td><td>Different questions</td></tr>
<tr><td>Content vs content</td><td>Conditional</td><td>Methods and standards must match</td></tr>
<tr><td>Net peptide vs net peptide</td><td>Conditional</td><td>Corrections must be stated</td></tr>
</tbody></table>"""),
        ("Buyer decision matrix", [
            "Use the matrix to decide which number the program actually needs. A purity specification is useful for impurity control; a content specification is useful for dosing calculations in the laboratory; a net-peptide basis is useful when mass accuracy matters.",
        ], """<table class="data-table">
<thead><tr><th>Need</th><th>Ask for</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Impurity control</td><td>HPLC area purity and method</td><td>Shows the separation result</td></tr>
<tr><td>Mass per vial</td><td>Content or net peptide</td><td>Accounts for non-peptide mass</td></tr>
<tr><td>Salt-form comparison</td><td>Counter-ion result</td><td>Explains mass differences</td></tr>
<tr><td>Stability review</td><td>Water content and assay</td><td>Links moisture to content</td></tr>
</tbody></table>"""),
        ("Mass balance without invented numbers", [
            "A mass balance is an accounting exercise, not a second purity test. The total mass of the material includes the peptide, water, counter-ions and other non-peptide components. A content result should say which of those are included in the calculation.",
            "If a COA reports a content value without the water or counter-ion basis, do not compare it with a net-peptide value. Ask the supplier to state the calculation and the inputs. A numerical example without the underlying data would be misleading.",
            "For a laboratory decision, record the basis you used: area purity, content as received, or net peptide. Keep that basis with the calculation so another reviewer can reproduce it.",
        ], """<table class="data-table">
<thead><tr><th>Mass-balance item</th><th>Question</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Peptide</td><td>Is the peptide mass reported?</td><td>Assay or net-peptide result</td></tr>
<tr><td>Water</td><td>Is residual moisture included?</td><td>Karl Fischer result</td></tr>
<tr><td>Counter-ion</td><td>Is the salt form accounted for?</td><td>Counter-ion result</td></tr>
<tr><td>Other mass</td><td>Are excipients or residues present?</td><td>Formulation and specification</td></tr>
<tr><td>Basis</td><td>As received or net peptide?</td><td>COA calculation note</td></tr>
</tbody></table>"""),
        ("Reference standards and method validation", [
            "A quantitative assay is only as good as its reference standard and method. Ask whether a reference standard was used, how it was qualified and whether the method was validated for the product.",
            "A purity method can be suitable for separation without being validated for content. Those are different claims. A buyer should not treat a chromatogram as an assay unless the method and calculation support it.",
            "If a supplier cannot provide the validation package, the buyer can still use the result as a screening value, but should not treat it as a metrological reference.",
        ], """<table class="data-table">
<thead><tr><th>Method question</th><th>Why it matters</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Reference standard</td><td>Anchors the quantitative result</td><td>Standard certificate</td></tr>
<tr><td>Linearity and range</td><td>Supports the reported concentration</td><td>Validation summary</td></tr>
<tr><td>Accuracy and precision</td><td>Shows method performance</td><td>Validation report</td></tr>
<tr><td>Specificity</td><td>Separates the peptide from interferences</td><td>Chromatograms</td></tr>
<tr><td>Robustness</td><td>Shows tolerance to method variation</td><td>Method development data</td></tr>
</tbody></table>"""),
        ("A final comparison check", [
            "Before comparing two COAs, put the method, unit and basis next to each number. If one is area purity and the other is content, stop: the numbers are not a ranking. Ask for the missing basis first.",
            "A comparison table should show what was compared and what was not. That prevents a later reviewer from treating an approximate match as an exact result.",
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>Question</th><th>Action</th></tr></thead>
<tbody>
<tr><td>Method</td><td>Same method and wavelength?</td><td>If no, do not compare directly</td></tr>
<tr><td>Unit</td><td>Area %, content % or mg?</td><td>Convert only with a stated basis</td></tr>
<tr><td>Lot</td><td>Which lot does each result represent?</td><td>Keep the lot link</td></tr>
<tr><td>Correction</td><td>Water/counter-ion included?</td><td>Ask for the calculation</td></tr>
</tbody></table>"""),
        ("What to put in the review note", [
            "A review note should identify the COA revision, the lot, the method and the basis of the number. It should also say what was not reviewed, such as a missing validation package or an unavailable raw chromatogram.",
            "That negative information is useful. It prevents the next reviewer from assuming that a value was verified when it was only received. The note can be short, but it should be explicit.",
        ]),
        ("A reviewer's checklist", [
            "A reviewer should be able to answer four questions from the COA: what was measured, how it was measured, which lot it represents and whether the result is comparable to the previous lot.",
            "If the answer to any of those questions depends on a supplier conversation, write the answer down and attach it to the COA. The file should be readable without the person who requested it.",
            "Do not upgrade a screening result into a release result just because it looks favourable. The method and the basis define what the number can support.",
        ]),
        ("What to ask", [
            "Ask which value is reported, which method was used, whether a reference standard was used and whether water/counter-ion corrections are included. These questions make two COAs comparable.",
            "If the supplier cannot answer, do not assume the higher number is the better number. The correct response is to ask for the method and the basis.",
            "The review note should state which basis was used and which was not available. A short, honest note is more useful than a polished comparison that hides a method mismatch.",
            "A reviewer should record the method, the unit, the lot and the conclusion together. If the note cannot be understood without the original email, it is not complete enough to support a release or a repeat purchase. The note should also say what remains unverified, so the next reviewer does not over-read the result. A short basis statement and the COA revision are enough to make the note usable.",
        ]),
    ],
    "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
    "faqs": [
        ("Is HPLC purity the same as peptide content?", "No. HPLC purity is a separation result; peptide content or assay is a quantitative measure."),
        ("Why can two COAs show different purity for the same specification?", "Different methods, wavelengths, integration parameters, sample preparation and lot history can produce different results."),
        ("Should a COA state the method?", "Yes. A purity number without a method is difficult to interpret or compare."),
        ("What is net peptide?", "It is the peptide mass after applying the stated corrections, such as water or counter-ion content. The calculation and basis must be stated."),
        ("Can I compare area purity with assay?", "Not directly. They answer different questions and should not be treated as equivalent."),
        ("Does high purity mean high content?", "Not necessarily. Water and counter-ions can affect content even when the main peak is high."),
        ("What should I request for a mass-balance review?", "HPLC method and result, assay/content, water content and counter-ion data."),
        ("Which number should I use for a laboratory calculation?", "Use the content or net-peptide basis required by your method, and keep the COA with the calculation."),
    ],
    "related": ["read-peptide-hplc-chromatogram", "peptide-coa-red-flags", "peptide-water-content"],
}

BATCH2["read-peptide-hplc-chromatogram"] = {
    "slug": "read-peptide-hplc-chromatogram",
    "kicker": "Analytical deep dive",
    "title": "How to Read a Peptide HPLC Chromatogram: Retention, Integration and System Suitability",
    "h1": "How to read a peptide HPLC chromatogram: retention, integration and system suitability",
    "description": "A practical guide to peptide HPLC chromatograms: retention time, peak shape, integration, system suitability and lot-to-lot comparison.",
    "summary": "A chromatogram is a method record, not just a picture. The useful information is the method, the retention time, the peak shape, the integration and the system-suitability data.",
    "rich": True,
    "intro": [
        "A COA may include a chromatogram image, but the image alone is not enough to judge a method. The method parameters and the integration record are part of the evidence.",
        "This note explains the features a buyer can review without re-running the method.",
    ],
    "sections": [
        ("A chromatogram is a method record", [
            "The chromatogram is the output of a method applied to a sample. Without the column, mobile phase, gradient, wavelength and run time, the picture cannot be interpreted reliably.",
            "Start with the method, then look at the peak. A retention time without a method is not comparable to another laboratory's result.",
        ], """<table class="data-table">
<thead><tr><th>Method field</th><th>Why it matters</th><th>Buyer question</th></tr></thead>
<tbody>
<tr><td>Column</td><td>Selectivity and peak shape</td><td>Which column and dimensions?</td></tr>
<tr><td>Mobile phase</td><td>Retention and ionization</td><td>What buffers and pH?</td></tr>
<tr><td>Gradient</td><td>Resolution of impurities</td><td>What is the gradient program?</td></tr>
<tr><td>Wavelength</td><td>Detector response</td><td>214, 220 or another wavelength?</td></tr>
<tr><td>Run time</td><td>Late-eluting impurities</td><td>Is the run long enough?</td></tr>
</tbody></table>"""),
        ("Retention and peak shape", [
            "Retention time identifies when the main peak elutes under the method. It is not a universal constant. A shift can reflect a new column, a mobile-phase change or a sample effect.",
            "Peak shape matters too. Tailing, fronting or a shoulder can indicate a method issue, an impurity or a sample preparation problem. A high main-peak area with poor peak shape may not be comparable to a cleaner lot.",
        ], """<table class="data-table">
<thead><tr><th>Observation</th><th>Possible meaning</th><th>Buyer action</th></tr></thead>
<tbody>
<tr><td>Retention shift</td><td>Method or column change</td><td>Ask for method/column details</td></tr>
<tr><td>Tailing</td><td>Secondary interactions</td><td>Review peak suitability</td></tr>
<tr><td>Fronting</td><td>Overload or injection issue</td><td>Ask about sample load</td></tr>
<tr><td>Shoulder</td><td>Co-eluting impurity</td><td>Review integration and method</td></tr>
</tbody></table>"""),
        ("System suitability", [
            "System suitability is the evidence that the method was working on the day. It may include resolution, tailing factor, theoretical plates and repeatability. Without it, a peak area percentage is harder to interpret.",
            "Ask whether the suitability criteria were met and where they are recorded. A chromatogram without suitability data is a partial record.",
        ], """<table class="data-table">
<thead><tr><th>Suitability item</th><th>What it shows</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Resolution</td><td>Separation of the main peak from neighbours</td><td>Suitability table</td></tr>
<tr><td>Tailing factor</td><td>Peak symmetry</td><td>Suitability table</td></tr>
<tr><td>Theoretical plates</td><td>Column efficiency</td><td>Suitability table</td></tr>
<tr><td>Repeatability</td><td>Injection consistency</td><td>Replicate results</td></tr>
</tbody></table>"""),
        ("Integration and the baseline", [
            "Integration is a judgement recorded by the method. The start and end of the main peak, the baseline and the treatment of small peaks determine the reported area percentage.",
            "A buyer does not need to re-integrate every image, but the COA should state the integration method and whether small peaks below a threshold were excluded. A purity number without that context is difficult to compare.",
        ], """<table class="data-table">
<thead><tr><th>Integration question</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Where does the main peak start and end?</td><td>Changes the area denominator</td></tr>
<tr><td>How is the baseline drawn?</td><td>Affects small impurity peaks</td></tr>
<tr><td>Are peaks below a threshold ignored?</td><td>Changes reported purity</td></tr>
<tr><td>Is the integration method fixed?</td><td>Supports lot comparison</td></tr>
</tbody></table>"""),
        ("Comparing two lots", [
            "Two chromatograms can be compared only when the method, column, wavelength and integration are comparable. A visual comparison of peak heights is not a purity comparison.",
            "Ask for the method identifier and the suitability data with each lot. If the method changed, treat the result as a new baseline rather than a direct comparison.",
        ], """<table class="data-table">
<thead><tr><th>Comparison item</th><th>Comparable?</th><th>Question</th></tr></thead>
<tbody>
<tr><td>Same method and column</td><td>Usually</td><td>Same method ID?</td></tr>
<tr><td>Different wavelength</td><td>No</td><td>Which response was used?</td></tr>
<tr><td>Different integration</td><td>Conditional</td><td>Same integration rules?</td></tr>
<tr><td>Different sample prep</td><td>Conditional</td><td>Same concentration?</td></tr>
</tbody></table>"""),
        ("Common misreadings", [
            "A common mistake is to read the tallest peak as the highest purity. Peak height depends on concentration and detector response; the area percentage is the relevant value under the method.",
            "Another mistake is to compare a chromatogram from one product with another product. Different sequences, counter-ions and methods produce different retention behaviour. Compare like with like.",
        ], """<table class="data-table">
<thead><tr><th>Misreading</th><th>Correction</th></tr></thead>
<tbody>
<tr><td>Taller peak means higher purity</td><td>Use area % under a defined method</td></tr>
<tr><td>One image proves identity</td><td>Use the MS identity record as well</td></tr>
<tr><td>Any peak = impurity</td><td>Check blank, system and method peaks</td></tr>
<tr><td>Retention time is universal</td><td>It is method- and column-specific</td></tr>
</tbody></table>"""),
        ("Detector wavelength and peptide bonds", [
            "Peptide bonds absorb in the low-UV region, which is why many peptide HPLC methods use 214 or 220 nm. The exact wavelength is a method choice; it is not a universal purity standard.",
            "A wavelength that is appropriate for one peptide may be less appropriate for another, especially when the sequence contains aromatic residues or when the counter-ion absorbs. The method should state why the wavelength was chosen.",
            "Do not compare a 214 nm result with a 280 nm result as if they were the same measurement. The detector response and the impurity profile can differ.",
        ], """<table class="data-table">
<thead><tr><th>Wavelength</th><th>Typical use</th><th>Comparison note</th></tr></thead>
<tbody>
<tr><td>214 nm</td><td>Peptide-bond detection</td><td>Method-specific</td></tr>
<tr><td>220 nm</td><td>Common peptide method</td><td>Method-specific</td></tr>
<tr><td>280 nm</td><td>Aromatic residues</td><td>Different response</td></tr>
<tr><td>Other</td><td>Method development</td><td>Do not assume equivalence</td></tr>
</tbody></table>"""),
        ("A chromatogram documentation package", [
            "A useful chromatogram package includes the method, the sample preparation, the injection sequence, the suitability results and the integration record. The image alone is a summary.",
            "Ask whether the chromatogram is linked to the lot and whether the raw data are retained. A PDF image can be edited; a controlled data record is stronger evidence.",
            "If the supplier cannot provide the method and suitability data, the buyer can still review the image, but should describe the result as a screening observation rather than a verified method result.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>What it shows</th><th>Buyer use</th></tr></thead>
<tbody>
<tr><td>Method</td><td>Column, gradient, wavelength, run time</td><td>Assess comparability</td></tr>
<tr><td>Suitability</td><td>Resolution, tailing, plates, repeatability</td><td>Check method performance</td></tr>
<tr><td>Integration</td><td>Baseline and peak limits</td><td>Understand area %</td></tr>
<tr><td>Sample prep</td><td>Concentration and solvent</td><td>Check consistency</td></tr>
<tr><td>Lot link</td><td>COA and batch record</td><td>Verify traceability</td></tr>
</tbody></table>"""),
        ("A final method check", [
            "Before accepting the chromatogram, confirm that the method on the image is the method in the COA and that the lot is identified. If the method is missing, the image cannot be tied to a reportable result.",
            "A short method check is enough: column, mobile phase, gradient, wavelength and run time. If any of those is absent, ask for the method record.",
        ], """<table class="data-table">
<thead><tr><th>Method field</th><th>Present?</th><th>Action if missing</th></tr></thead>
<tbody>
<tr><td>Column</td><td>Yes / no</td><td>Request method</td></tr>
<tr><td>Mobile phase</td><td>Yes / no</td><td>Request method</td></tr>
<tr><td>Gradient</td><td>Yes / no</td><td>Request method</td></tr>
<tr><td>Wavelength</td><td>Yes / no</td><td>Request method</td></tr>
</tbody></table>"""),
        ("A final practical check", [
            "Open the chromatogram and the COA together. Does the lot number match? Does the method in the COA match the method on the chromatogram? Does the reported result match the integration shown? These three checks catch many documentation errors.",
            "If any answer is no, stop and ask for the correct record. A chromatogram that cannot be tied to the lot is a picture, not a batch record.",
        ]),
        ("What the buyer can conclude", [
            "A chromatogram can support a conclusion about separation under a defined method. It cannot, by itself, prove identity, content or stability. Those require the MS record, the assay and the storage data.",
            "A buyer can conclude that the main peak is the dominant detected peak when the method and suitability data support the integration. That is a narrower, more defensible statement than “the peptide is pure”.",
            "If the chromatogram is the only record provided, treat it as an image for discussion. Ask for the method, suitability and lot link before using it in a supplier approval.",
            "Record the conclusion in the batch file: what was reviewed, what was not available and what the result supports. That record is more valuable than a folder of unlabelled images.",
        ]),
        ("A buyer checklist", [
            "Ask for the method, the suitability table, the integration record and the reportable result. If the supplier provides only an image, request the supporting record.",
            "A complete review should be repeatable by another analyst from the file alone. If the file does not identify the method, the lot and the integration, the review is anecdotal rather than verifiable.",
            "Keep the chromatogram with the COA and the incoming inspection record. The three documents should tell the same story about the same lot. If the lot in the chromatogram cannot be matched to the lot in the COA, the file should be treated as incomplete until the supplier provides the correct record and an explanation of the discrepancy. A complete file lets a second reviewer reach the same conclusion without repeating the entire investigation, and it makes the next lot easier to compare. The record should be dated and retained with the batch file. A simple index of method, lot and result is enough to make retrieval practical, and it prevents a later review from depending on memory or a colleague's email. That index also makes an internal audit faster and more consistent. It is a small control with a large effect.",
        ], """<table class="data-table">
<thead><tr><th>#</th><th>Check</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>1</td><td>Method identified</td><td>Column, mobile phase, gradient, wavelength</td></tr>
<tr><td>2</td><td>Suitability met</td><td>Criteria and results recorded</td></tr>
<tr><td>3</td><td>Integration defined</td><td>Baseline and peak limits stated</td></tr>
<tr><td>4</td><td>Result reported</td><td>Area % with method reference</td></tr>
<tr><td>5</td><td>Lot linked</td><td>Chromatogram tied to the COA lot</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "tb-500", "ghk-cu", "nad-plus"],
    "faqs": [
        ("What is retention time?", "The time a compound spends in the chromatographic system before detection. It is method- and column-specific."),
        ("What does peak area percentage mean?", "It is the area of the main peak divided by the total integrated peak area under the method conditions."),
        ("Can I compare chromatograms from different methods?", "Not directly. Method, column, gradient, wavelength and integration must be comparable before the results can be compared."),
        ("What is system suitability?", "The method's performance checks, such as resolution, tailing, plate count and repeatability, run with the sample set."),
        ("Does a clean chromatogram prove identity?", "No. Identity is supported by the MS record and the specification; the chromatogram supports purity/separation."),
        ("Why does the baseline matter?", "It affects how small peaks are integrated and therefore the reported area percentage."),
        ("Can I request the raw chromatogram data?", "Ask for the method, suitability table and integration record. Availability depends on the supplier's data policy."),
        ("What should I do if the retention time shifts?", "Ask whether the column, method or sample preparation changed before treating the result as a lot difference."),
    ],
    "related": ["hplc-purity-vs-peptide-content", "read-esi-ms-peptide-spectrum", "peptide-coa-red-flags"],
}
