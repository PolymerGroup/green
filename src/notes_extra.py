# -*- coding: utf-8 -*-
"""30 additional Research Notes. Content is data only; notes.py renders it."""

EXTRA_NOTES = [
    {
        "slug": "verify-research-peptide-supplier",
        "kicker": "Supplier qualification",
        "title": "How to Verify a Research Peptide Supplier: A 12-Point Checklist",
        "h1": "How to verify a research peptide supplier: a 12-point checklist",
        "description": "A practical supplier-qualification checklist for research peptide buyers: identity, COA, HPLC/MS, batch traceability, packaging and red flags.",
        "summary": "A peptide supplier should be evaluated on verifiable documents and batch records, not on a catalogue purity figure alone. This checklist covers the twelve questions a buyer can ask before placing a first order.",
        "intro": [
            "Supplier verification is a procurement exercise, not a trust exercise. The useful evidence is the specification, the lot-specific COA, the analytical records and the ability to answer a technical question consistently.",
            "This checklist is written for laboratory buyers, QA teams and procurement staff who need a repeatable way to compare suppliers.",
        ],
        "sections": [
            ("The 12 checks", [
                "1) Is the legal entity identifiable? 2) Is the product identity stated with CAS, sequence or formula? 3) Is the COA lot-specific? 4) Are HPLC and MS records available? 5) Is the pack size and fill weight unambiguous? 6) Is the storage condition stated? 7) Is the SDS available? 8) Is the shipping configuration described? 9) Is the MOQ clear? 10) Is the quotation itemised? 11) Is there a named contact for technical questions? 12) Are the claims limited to research use?",
                "A supplier does not need a perfect answer to every question, but the answers should be consistent across the website, the quotation and the batch documents.",
            ]),
            ("Documents to request", [
                "Ask for the current lot COA, the HPLC chromatogram, the MS identity record and the SDS for the exact product and pack size. For a blend, ask for the component ratio and the blend release record. For a custom fill, ask for the fill weight, container and label specification.",
                "Read the documents together. A COA that reports a purity number without a method, or an MS trace without an interpretable molecular ion, is not enough for a technical review.",
            ]),
            ("Red flags", [
                "Be cautious when the same generic COA is offered for every product, when the lot number cannot be tied to the pack, when the unit is omitted, or when the supplier cannot explain the difference between purity and content. Those are documentation problems, not marketing problems.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "ghk-cu", "nad-plus"],
        "faqs": [
            ("What is the minimum documentation for a peptide order?", "At minimum, a lot-specific COA and an identity record. For technical work, request the HPLC chromatogram, MS data and SDS as well."),
            ("Should I trust a catalogue purity figure?", "No. The catalogue figure is a specification target; the lot COA is the measured result for the batch."),
            ("Can a supplier answer technical questions before an order?", "A supplier should be able to explain identity, method, pack size and documentation scope before you place a first order."),
        ],
        "related": ["peptide-supplier-audit-checklist", "peptide-coa-red-flags"],
    },
    {
        "slug": "peptide-rfq-template",
        "kicker": "Procurement template",
        "title": "Peptide RFQ Template: What to Send for an Accurate Quote",
        "h1": "Peptide RFQ template: what to send for an accurate quote",
        "description": "A B2B request-for-quotation template for research peptides: molecule, identity, pack size, quantity, documentation, destination and shipping requirements.",
        "summary": "A clear RFQ reduces back-and-forth and makes quotations comparable. The minimum fields are product identity, pack size, quantity, documentation scope, destination and required delivery date.",
        "intro": [
            "Most weak peptide quotations are weak because the request was incomplete. The supplier cannot know whether the buyer needs a catalogue kit, a bulk pack, a custom fill or a specific document set.",
            "Use this template as a copyable starting point for a first inquiry.",
        ],
        "sections": [
            ("The minimum fields", [
                "Product name and synonym; CAS or sequence where known; required form; pack size; number of packs or kits; destination country and postcode; required documentation; required delivery date; and any special labelling or packaging requirement.",
                "If the product is a blend, state the component ratio. If the requirement is a custom fill, state the target fill weight and container. If the requirement is a regulated program, state the additional method or documentation requirement explicitly.",
            ]),
            ("Documentation scope", [
                "Separate the standard release package from additional requirements. A standard package may include a COA, HPLC chromatogram, MS identity record and SDS. Additional requirements could include a specific assay, water content, third-party testing or a customer-specific specification.",
                "Ask the supplier to state what is included in the quoted price and what is quoted separately. That single question prevents most later disputes.",
            ]),
            ("A copyable structure", [
                "Subject: RFQ — [product] — [pack size] — [quantity]. Body: legal entity, delivery country, product identity, pack configuration, documentation, deadline and evaluation criteria. Request a written quotation with the SKU, unit price, lead time and document list.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("What should I include in a peptide RFQ?", "Product identity, pack size, quantity, destination, documentation scope, delivery date and any custom fill or labelling requirement."),
            ("Should I ask for a sample?", "If a sample is available, ask for the sample size, price, freight and the documents supplied with it."),
            ("How do I compare quotations?", "Compare the same SKU, fill weight, documentation scope, shipping terms and currency. Do not compare a kit price with a bulk-pack price."),
        ],
        "related": ["compare-peptide-quotes", "verify-research-peptide-supplier"],
    },
    {
        "slug": "compare-peptide-quotes",
        "kicker": "Procurement analysis",
        "title": "How to Compare Peptide Quotes Without Missing Hidden Costs",
        "h1": "How to compare peptide quotes without missing hidden costs",
        "description": "A B2B guide to comparing peptide quotations: unit basis, fill weight, documentation, testing, freight, duties and lead time.",
        "summary": "Two peptide quotes are comparable only when the product identity, pack basis, documentation and delivery terms match. A lower unit price can hide a smaller fill, missing testing or excluded freight.",
        "intro": [
            "Quotation comparison is a specification exercise. The first question is not which number is lower; it is whether both numbers describe the same product and the same delivery scope.",
            "This note lists the fields that should be normalised before a buyer compares price.",
        ],
        "sections": [
            ("Normalise the unit", [
                "Confirm whether the price is per vial, per 10-vial kit or per gram/kilogram pack. Normalise to a common basis such as price per gram or price per vial before comparing. A 10 g pack and a 100 mg vial kit are not like-for-like.",
                "Check the fill weight and the number of containers. A quotation that lists only a total quantity can hide a different pack configuration.",
            ]),
            ("Normalise the scope", [
                "List what is included: standard COA, HPLC, MS, SDS, third-party testing, custom labelling, cold chain, insurance and freight. Ask whether the price is EXW, FOB, CIF or delivered. A lower product price with excluded freight may be more expensive at the destination.",
                "Check the lead time and the validity period. A quotation that cannot be repeated after the validity date is not a stable supply commitment.",
            ]),
            ("Normalise the risk", [
                "For a first order, consider the cost of a failed documentation review. If the supplier cannot provide the lot-specific records, the apparent saving may be offset by a re-order or a failed incoming inspection.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "nad-plus", "nmn"],
        "faqs": [
            ("Why are peptide prices quoted per kit?", "Many catalogue peptides are supplied as a 10-vial kit. The kit basis reflects the standard pack configuration, not a single vial."),
            ("Should freight be included in the comparison?", "Yes. Compare delivered cost or state the Incoterm consistently; otherwise the comparison is incomplete."),
            ("Is third-party testing included?", "Ask explicitly. It may be optional and quoted separately from the standard release package."),
        ],
        "related": ["peptide-rfq-template", "peptide-third-party-testing"],
    },
    {
        "slug": "peptide-supplier-audit-checklist",
        "kicker": "Supplier audit",
        "title": "Peptide Supplier Audit Checklist for B2B Buyers",
        "h1": "Peptide supplier audit checklist for B2B buyers",
        "description": "A supplier-audit checklist for research peptide procurement: quality system, batch records, analytical methods, traceability, CAPA and change control.",
        "summary": "A peptide supplier audit should test whether the supplier can reproduce a batch specification and trace a lot through its records. The audit is a document and process review, not a product-efficacy review.",
        "intro": [
            "A desktop audit can be performed before a first order; a site audit is a larger project. Both should focus on the same question: can the supplier demonstrate control of identity, purity and batch traceability?",
            "This checklist is a starting structure for a procurement or QA team.",
        ],
        "sections": [
            ("Quality system and documents", [
                "Ask for the quality manual or equivalent, the document-control procedure, the deviation/CAPA process and the change-control process. Check whether the COA and specification are controlled documents with revision numbers.",
                "Confirm who releases a batch and what evidence is required before release. A named release function is more useful than a generic statement that 'every batch is tested'.",
            ]),
            ("Batch records and traceability", [
                "Request a redacted batch record or a batch-record summary for a representative lot. Check the lot number, manufacturing date, analytical results, release date and the link to the COA. Ask how a customer complaint is traced back to the batch.",
                "For a blend, ask how the component ratio is verified. For a bulk pack, ask how the fill weight and container are controlled.",
            ]),
            ("Analytical scope", [
                "Confirm which methods are in-house and which are external. Ask for the method identifiers, the system-suitability criteria and the identity method. A supplier that can explain the method is easier to qualify than one that only sends a number.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("What is a desktop supplier audit?", "A document-based review of the quality system, COA, analytical methods and traceability records, performed before a site visit."),
            ("Do I need a site audit for a first order?", "Not always. Start with a desktop review and a sample batch record; escalate to a site audit if the material is critical or the program requires it."),
            ("What is the most important audit record?", "The link between the lot, the batch record and the COA. If that link is weak, the other documents are harder to rely on."),
        ],
        "related": ["verify-research-peptide-supplier", "peptide-batch-traceability"],
    },
    {
        "slug": "research-use-only-compliance",
        "kicker": "Compliance reference",
        "title": "Research-Use-Only Compliance for Peptide Buyers",
        "h1": "Research-use-only compliance for peptide buyers",
        "description": "A practical reference on research-use-only labelling, claims, buyer responsibilities and documentation for research peptides.",
        "summary": "Research-use-only is a use restriction, not a marketing phrase. It should appear on the label, the product page, the quotation and the terms, and it should be reflected in the claims a supplier makes.",
        "intro": [
            "Peptide products are often supplied for laboratory research and formulation evaluation only. The supplier's language, labels and claims should be consistent with that restriction.",
            "This note explains what a buyer can reasonably expect and what remains the buyer's responsibility.",
        ],
        "sections": [
            ("What the supplier should state", [
                "The product page and the label should state that the material is for research use only and is not for human or veterinary use. The supplier should avoid dosing, treatment or medical-benefit claims.",
                "The terms should describe the buyer's responsibility to use the material in compliance with local law and institutional requirements. A generic disclaimer is weaker than a specific, visible statement.",
            ]),
            ("What the buyer should check", [
                "Confirm that the intended use is laboratory research or formulation evaluation, that the necessary institutional approvals are in place and that import or licensing requirements are understood. If the intended use is outside the research boundary, the catalogue product is not the right supply route.",
                "Keep the batch documents with the material so the research record can be reconstructed.",
            ]),
            ("Label and document consistency", [
                "A label that omits the research-use statement, or a page that makes a medical claim while the terms say research-only, is an inconsistency. Buyers should treat that as a supplier-quality signal.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "cbd"],
        "faqs": [
            ("Does research-use-only mean the material is unregulated?", "No. It describes the intended use; local import, licensing and institutional requirements still apply."),
            ("Can a supplier provide dosing guidance?", "A research-material supplier should not provide dosing or medical guidance. The catalogue is for laboratory research and formulation evaluation."),
            ("Why does the label matter?", "The label is part of the use restriction and the traceability record. It should match the product page and the terms."),
        ],
        "related": ["verify-research-peptide-supplier", "import-documentation-research-peptides"],
    },
    {
        "slug": "custom-peptide-fill-finish",
        "kicker": "Custom supply",
        "title": "Custom Peptide Fill/Finish: A Buyer's Checklist",
        "h1": "Custom peptide fill/finish: a buyer's checklist",
        "description": "A B2B checklist for custom peptide fill/finish: fill weight, container, closure, label, batch record, release testing and change control.",
        "summary": "Custom fill/finish changes the pack, not the molecule. The buyer should specify the fill weight, container, closure, label and release tests before the quotation is finalised.",
        "intro": [
            "Custom fill/finish is useful when a catalogue kit does not match the target fill, container or label. It also adds variables that must be controlled in the specification.",
            "This checklist covers the decisions that should be fixed before a custom quotation is issued.",
        ],
        "sections": [
            ("Pack specification", [
                "Define the fill weight, the container type and size, the closure, the headspace and the label. If the container is customer-supplied, confirm compatibility and sterility requirements. If the material is hygroscopic, specify the desiccant and the sealing method.",
                "Ask how the fill weight is verified and what tolerance applies. A fill weight without a tolerance is not a complete specification.",
            ]),
            ("Release and documentation", [
                "Specify the release tests for the filled unit, the batch record and the label reconciliation. Confirm whether the COA is issued for the bulk material, the filled unit or both.",
                "For a custom label, approve the artwork and the exact text before production. The label should carry the product identity, the fill weight, the lot and the research-use statement.",
            ]),
            ("Change control", [
                "Ask what happens if the container, closure or label changes after approval. A documented change-control step protects both the buyer and the supplier.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "glow", "klow"],
        "faqs": [
            ("What is the minimum for a custom fill?", "Minimums depend on the product and the container. Request a quotation with the target fill and quantity."),
            ("Can I supply my own vials?", "Customer-supplied containers can be evaluated, but compatibility, cleaning and sterility requirements must be agreed before production."),
            ("Is the COA issued for the filled vial?", "Confirm the release scope in the quotation. It may cover the bulk material, the filled unit or both."),
        ],
        "related": ["peptide-oem-odm-qualification", "bulk-powder-packaging"],
    },
    {
        "slug": "peptide-oem-odm-qualification",
        "kicker": "OEM/ODM qualification",
        "title": "How to Qualify a Peptide OEM/ODM Partner",
        "h1": "How to qualify a peptide OEM/ODM partner",
        "description": "A qualification guide for brands evaluating a peptide OEM/ODM partner: capability, documentation, IP, minimums, quality systems and project control.",
        "summary": "An OEM/ODM qualification should establish what the partner can control, what it sources, and how it documents a custom project. Capability claims should be matched to evidence.",
        "intro": [
            "A peptide OEM/ODM project can involve formulation, fill/finish, labelling and documentation. The qualification process should separate the partner's own capabilities from the capabilities of its production network.",
            "This note is a buyer-side framework, not a claim about any specific supplier.",
        ],
        "sections": [
            ("Capability and scope", [
                "Ask which steps are performed in-house and which are subcontracted. For each step, ask for the quality record, the equipment or method and the responsible function. A clear boundary is more useful than a broad 'full-service' claim.",
                "Confirm the minimum batch size, the fill/finish options and the documentation scope. If the project requires a custom analytical method, confirm that it can be supported before the project starts.",
            ]),
            ("Quality and IP", [
                "Review the quality system, change control, deviation/CAPA and batch-release process. For a custom formulation, agree the ownership of the formulation, the artwork and the analytical data in writing.",
                "Ask how confidential information is handled and who can access the project records.",
            ]),
            ("Project control", [
                "Define the specification, the acceptance criteria, the sample approval step and the change-control route. A project without a written specification is difficult to audit later.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "glow", "klow"],
        "faqs": [
            ("What is the difference between OEM and ODM?", "OEM generally follows the buyer's specification; ODM may include formulation or design work by the supplier. Confirm the scope in the agreement."),
            ("Should the partner disclose subcontractors?", "Yes. The buyer should know which steps are subcontracted and how those steps are controlled."),
            ("What documents should be agreed before production?", "Specification, artwork, fill/finish details, release tests, change-control route and confidentiality terms."),
        ],
        "related": ["custom-peptide-fill-finish", "peptide-supplier-audit-checklist"],
    },
    {
        "slug": "import-documentation-research-peptides",
        "kicker": "Import reference",
        "title": "Import Documentation for Research Peptides",
        "h1": "Import documentation for research peptides",
        "description": "A reference on commercial invoice, packing list, COA, SDS, HS classification and broker questions for research peptide imports.",
        "summary": "Import clearance depends on the destination, the product and the buyer's registration status. The supplier can provide product documents, but the importer remains responsible for local requirements.",
        "intro": [
            "Research peptide imports often involve a commercial invoice, packing list, COA, SDS and a customs broker. The exact requirements vary by country and by product.",
            "This note describes the documents a buyer can request and the questions to route to a qualified customs broker.",
        ],
        "sections": [
            ("Core commercial documents", [
                "The commercial invoice should identify the seller, the buyer, the product, the quantity, the unit value, the currency and the Incoterm. The packing list should show the number of packages and the contents. The COA and SDS support the technical description.",
                "Ask the supplier to keep the product name, CAS and intended research use consistent across the invoice, label and COA. Inconsistent descriptions create delays.",
            ]),
            ("Classification and licensing", [
                "HS classification and import licensing are destination-specific. A customs broker or local authority should confirm the classification and any permit requirement. The supplier's opinion is not a substitute for a customs ruling.",
                "If the product is restricted or requires a licence, confirm the requirement before the shipment is booked.",
            ]),
            ("What the supplier can and cannot do", [
                "A supplier can provide product documents and cooperate with the broker. It cannot guarantee clearance or decide the importer's local compliance obligations.",
            ]),
        ],
        "products": ["bpc-157", "nad-plus", "nmn", "cbd"],
        "faqs": [
            ("Which documents are usually requested?", "Commercial invoice, packing list, COA and SDS are common; additional certificates may be required by the destination."),
            ("Who is responsible for import clearance?", "The importer and its broker are responsible for local clearance and licensing. The supplier provides product documents and cooperates with the broker."),
            ("Can SR Biotek recommend an HS code?", "Classification should be confirmed with a qualified customs broker or local authority for the destination and product."),
        ],
        "related": ["research-use-only-compliance", "compare-peptide-quotes"],
    },
    {
        "slug": "hplc-purity-vs-peptide-content",
        "kicker": "Analytical deep dive",
        "title": "HPLC Purity vs Peptide Content: What the Numbers Mean",
        "h1": "HPLC purity vs peptide content: what the numbers mean",
        "description": "A technical note explaining HPLC area purity, peptide content, assay and net peptide basis, and how to read them on a COA.",
        "summary": "HPLC purity and peptide content answer different questions. HPLC purity is a separation result; peptide content or assay is a quantitative measure of the peptide present. A COA should state which one it reports.",
        "intro": [
            "A purity number is often treated as a single quality score. In practice, a chromatogram, an assay and a net-peptide calculation can produce different numbers for the same lot.",
            "This note explains the distinction and the questions a buyer can ask.",
        ],
        "sections": [
            ("HPLC purity", [
                "HPLC purity is usually reported as a percentage of peak area at a defined wavelength. It depends on the method, the gradient, the wavelength, the integration parameters and the sample preparation.",
                "A high area percentage means the main peak dominates the detected chromatogram. It does not automatically report the mass of peptide per vial or the counter-ion content.",
            ]),
            ("Content and assay", [
                "Peptide content or assay is a quantitative measurement, often reported as mg peptide per vial or percentage by mass. It may require a reference standard, a validated method and a correction for counter-ions, water content or salt form.",
                "If a buyer needs a net-peptide basis, the COA should state the calculation and the correction factors. Do not infer net peptide from the HPLC area alone.",
            ]),
            ("What to ask", [
                "Ask which value is reported, which method was used, whether a reference standard was used and whether water/counter-ion corrections are included. These questions make two COAs comparable.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("Is HPLC purity the same as peptide content?", "No. HPLC purity is a separation result; peptide content or assay is a quantitative measure."),
            ("Why can two COAs show different purity for the same specification?", "Different methods, wavelengths, integration parameters, sample preparation and lot history can produce different results."),
            ("Should a COA state the method?", "Yes. A purity number without a method is difficult to interpret or compare."),
        ],
        "related": ["read-peptide-hplc-chromatogram", "peptide-coa-red-flags"],
    },
    {
        "slug": "read-peptide-hplc-chromatogram",
        "kicker": "Analytical deep dive",
        "title": "How to Read a Peptide HPLC Chromatogram",
        "h1": "How to read a peptide HPLC chromatogram",
        "description": "A practical guide to retention time, peak shape, integration, system suitability and common HPLC chromatogram questions for peptide buyers.",
        "summary": "A chromatogram is a method record, not just a picture. The useful information is the method, the retention time, the peak shape, the integration and the system-suitability data.",
        "intro": [
            "A COA may include a chromatogram image, but the image alone is not enough to judge a method. The method parameters and the integration record are part of the evidence.",
            "This note explains the features a buyer can review without re-running the method.",
        ],
        "sections": [
            ("Method and system suitability", [
                "Check the column, mobile phase, gradient, wavelength and run time. System suitability may include resolution, tailing factor, theoretical plates and repeatability. Without those, a peak area percentage is harder to interpret.",
                "The method should be appropriate for the peptide and the impurity profile. A generic method may not resolve closely related impurities.",
            ]),
            ("Peak and integration", [
                "Look at the main peak, the baseline, the integration start and end, and any shoulder or impurity peaks. A high main-peak area with poor peak shape or inconsistent integration may not be comparable to another lot.",
                "Ask whether the reported purity is area percentage or a calibrated content result. The two are not interchangeable.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "ghk-cu", "nad-plus"],
        "faqs": [
            ("What is retention time?", "The time a compound spends in the chromatographic system before detection. It is method- and column-specific."),
            ("What does peak area percentage mean?", "It is the area of the main peak divided by the total integrated peak area under the method conditions."),
            ("Can I compare chromatograms from different methods?", "Not directly. Method, column, gradient, wavelength and integration must be comparable before the results can be compared."),
        ],
        "related": ["hplc-purity-vs-peptide-content", "read-esi-ms-peptide-spectrum"],
    },
    {
        "slug": "read-esi-ms-peptide-spectrum",
        "kicker": "Analytical deep dive",
        "title": "How to Read an ESI-MS Spectrum for Peptide Identity",
        "h1": "How to read an ESI-MS spectrum for peptide identity",
        "description": "A technical note on ESI-MS peptide identity: m/z, charge states, adducts, isotope patterns and what an identity record does and does not prove.",
        "summary": "An ESI-MS identity record supports the expected molecular mass of a peptide. It does not, by itself, establish purity, sequence or biological activity.",
        "intro": [
            "Electrospray ionisation produces multiple charge states and sometimes adducts. The useful question is whether the observed ions are consistent with the expected molecular mass.",
            "This note explains the basic reading and the limits of an identity record.",
        ],
        "sections": [
            ("m/z and charge", [
                "A peptide may appear as several ions with different charge states. The m/z spacing and the charge state can be used to calculate the neutral mass. A single peak is not necessarily the molecular ion.",
                "Adducts such as sodium or potassium may appear alongside the protonated ion. The report should identify the main species and the expected mass.",
            ]),
            ("Identity vs purity", [
                "An MS identity match supports the presence of the expected mass. It does not quantify purity and does not prove the full sequence. Sequence confirmation may require MS/MS or another method.",
                "Read the MS record alongside the HPLC record and the specification. The two methods answer different questions.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "ghk-cu", "epithalon"],
        "faqs": [
            ("What is m/z?", "Mass-to-charge ratio. It is the measured mass of an ion divided by its charge."),
            ("Does an MS match prove purity?", "No. It supports identity; purity is a separate measurement."),
            ("Why are there multiple peaks?", "Multiple charge states, adducts or related species can produce multiple peaks. The report should explain the main species."),
        ],
        "related": ["read-peptide-hplc-chromatogram", "peptide-coa-red-flags"],
    },
    {
        "slug": "peptide-coa-red-flags",
        "kicker": "Documentation review",
        "title": "Peptide COA Red Flags: 12 Things to Check",
        "h1": "Peptide COA red flags: 12 things to check",
        "description": "A buyer-focused list of peptide COA red flags: missing lot, method, units, identity record, release date and inconsistent product details.",
        "summary": "A COA is useful only when it can be tied to a specific lot and a defined method. Missing identifiers, inconsistent units and generic documents are practical red flags.",
        "intro": [
            "Most COA problems are visible before a technical review. The document either identifies the lot and the method, or it does not.",
            "This note lists twelve checks a buyer can apply to a supplier COA.",
        ],
        "sections": [
            ("The 12 checks", [
                "1) Is there a unique lot number? 2) Is the product name consistent with the quotation? 3) Is the CAS or sequence stated? 4) Is the specification stated? 5) Is the analytical method stated? 6) Is the measured result stated? 7) Is the unit unambiguous? 8) Is the release date present? 9) Is the identity record attached or referenced? 10) Is the COA signed or authorised? 11) Is the document revision controlled? 12) Does the pack size match the order?",
                "A single missing field may be fixable; a pattern of missing fields is a supplier-quality signal.",
            ]),
            ("Generic documents", [
                "A COA that looks identical across unrelated products, or that cannot be tied to the specific pack, should be questioned. A certificate without a lot and method is not a batch record.",
            ]),
            ("What to do next", [
                "Ask for the missing field or the current lot record. If the supplier cannot explain the document, consider whether the material is suitable for the intended review.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "nad-plus", "nmn"],
        "faqs": [
            ("What is the most important COA field?", "The lot number and the link to the measured result. Without it, the document cannot be tied to the material."),
            ("Does a COA need a method?", "A purity result without a method is difficult to interpret. The method should be stated or referenced."),
            ("Can a COA be generic?", "A generic certificate is not a lot-specific release record. Ask for the document for the exact lot and pack."),
        ],
        "related": ["peptide-batch-traceability", "hplc-purity-vs-peptide-content"],
    },
    {
        "slug": "peptide-water-content",
        "kicker": "Analytical deep dive",
        "title": "Water Content in Lyophilized Peptides: Why It Matters",
        "h1": "Water content in lyophilized peptides: why it matters",
        "description": "A technical note on residual moisture in lyophilized peptides, Karl Fischer testing, hygroscopic handling and storage.",
        "summary": "Residual moisture affects the stability and the net mass of a lyophilized peptide. Karl Fischer titration is a common way to measure water content; the result should be read with the storage and packaging conditions.",
        "intro": [
            "Lyophilization removes most water, but it does not necessarily remove all of it. Residual moisture is a product-quality variable, especially for hygroscopic peptides.",
            "This note explains why the number matters and how a buyer can ask for it.",
        ],
        "sections": [
            ("Why residual moisture matters", [
                "Water can affect solid-state stability, aggregation and the net mass of the material. A peptide that absorbs moisture during handling may not match the original release specification.",
                "The acceptable moisture range depends on the product, the container and the intended storage. There is no universal target for every peptide.",
            ]),
            ("Karl Fischer and the COA", [
                "Karl Fischer titration is a common method for water content. The COA should state the method, the sample size and the result. If the result is not reported, ask whether it is available for the lot.",
                "Read the water result together with the net-peptide or content result; both affect the mass balance.",
            ]),
            ("Handling", [
                "Equilibrate the sealed vial to room temperature before opening, keep the material desiccated and avoid repeated exposure to ambient humidity. The storage statement on the product page is the starting point.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("Is residual moisture the same as purity?", "No. Moisture is a separate measurement and affects mass balance and stability."),
            ("Is Karl Fischer testing routine?", "It is a common water-content method, but availability varies by product and supplier. Ask for the lot-specific result."),
            ("How should I store a hygroscopic peptide?", "Keep it sealed, desiccated and protected from light; equilibrate to room temperature before opening."),
        ],
        "related": ["peptide-coa-red-flags", "lyophilized-peptide-storage-shipping"],
    },
    {
        "slug": "peptide-appearance-color",
        "kicker": "Quality reference",
        "title": "Peptide Appearance and Colour: What It Does and Does Not Tell You",
        "h1": "Peptide appearance and colour: what it does and does not tell you",
        "description": "A reference on interpreting peptide appearance and colour, including copper peptides, buffer effects and why colour is not a purity grade.",
        "summary": "Appearance is a useful visual descriptor, but it is not a purity measurement. Colour can reflect the molecule, a counter-ion, a copper complex or a processing residue.",
        "intro": [
            "Product pages often describe a peptide as a white to off-white powder. Copper peptides may be blue; other materials may be yellow or orange. Those descriptions are not interchangeable quality grades.",
            "This note explains how to use appearance as one observation among several.",
        ],
        "sections": [
            ("Colour and identity", [
                "GHK-Cu and AHK-Cu contain copper and are expected to be blue or blue-green. A white copper peptide would be a visual inconsistency worth investigating. Other peptides may be white to off-white, but colour alone does not confirm identity.",
                "A colour difference between two lots may reflect processing, moisture, particle size or a counter-ion. It should be investigated against the specification, not assumed to be a purity difference.",
            ]),
            ("Appearance in the specification", [
                "A specification can define an appearance range without using it as the primary purity method. The COA and HPLC/MS data remain the release evidence. If appearance is critical for a formulation, add a visual or colorimetric specification to the custom requirement.",
            ]),
        ],
        "products": ["ghk-cu", "ahk-cu", "glutathione", "curcumin"],
        "faqs": [
            ("Why is GHK-Cu blue?", "The copper-peptide complex has a characteristic blue to blue-green colour."),
            ("Does a white powder mean high purity?", "No. Appearance is a visual descriptor; purity is measured by the analytical method."),
            ("Can colour vary between lots?", "It can vary with processing and moisture. The specification and the analytical record should define the acceptable range."),
        ],
        "related": ["cosmetic-peptides-ghk-cu-snap-8-matrixyl", "peptide-coa-red-flags"],
    },
    {
        "slug": "peptide-batch-traceability",
        "kicker": "Quality systems",
        "title": "Peptide Batch Traceability: From Lot Number to COA",
        "h1": "Peptide batch traceability: from lot number to COA",
        "description": "A reference on peptide lot numbers, batch records, COA links, release dates and recall readiness for B2B buyers.",
        "summary": "Traceability is the ability to connect a vial to a lot, a COA and a batch record. It is the backbone of a supplier's quality response and a buyer's incoming inspection.",
        "intro": [
            "A lot number is not a marketing detail. It is the key that links the material to the analytical record and the release decision.",
            "This note explains what a buyer can check and what a supplier should be able to show.",
        ],
        "sections": [
            ("The traceability chain", [
                "The chain runs from the label lot number to the batch record, the analytical results, the release date and the COA. A supplier should be able to retrieve the record for a specific lot and explain who released it.",
                "For a blend or a custom fill, the chain should also cover the components, the fill record and the label reconciliation.",
            ]),
            ("Incoming inspection", [
                "On receipt, record the lot number, the pack size, the condition of the container and the COA revision. Compare the label and the COA to the purchase order. If any identifier differs, quarantine the material until the discrepancy is resolved.",
            ]),
            ("Recall readiness", [
                "A supplier that can trace a lot can support a recall or a complaint investigation. Ask how a customer complaint is linked back to the batch and how affected lots are identified.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "glow", "nad-plus"],
        "faqs": [
            ("What is a lot number?", "An identifier assigned to a batch or lot so the material can be traced to its production and release records."),
            ("Should the COA match the label?", "Yes. The product, lot and pack size on the COA should match the label and the purchase order."),
            ("What if the lot number is missing?", "Ask for the correct record before accepting the material. A missing lot number weakens traceability."),
        ],
        "related": ["peptide-supplier-audit-checklist", "peptide-coa-red-flags"],
    },
    {
        "slug": "peptide-third-party-testing",
        "kicker": "Testing strategy",
        "title": "Third-Party Testing for Peptides: When and How to Request It",
        "h1": "Third-party testing for peptides: when and how to request it",
        "description": "A buyer guide to third-party peptide testing: scope, sampling, method, report review and when external testing adds value.",
        "summary": "Third-party testing can add an independent check, but it does not replace a supplier's release record. The scope, sample and method should be agreed before testing.",
        "intro": [
            "Third-party testing is most useful when the buyer needs an independent result, a specific method or a second opinion on a critical lot.",
            "This note explains how to define the request and how to read the report.",
        ],
        "sections": [
            ("When external testing helps", [
                "Use external testing when the supplier's method is not sufficient for the buyer's specification, when the material is critical, or when a second laboratory is needed for a dispute. It is not a substitute for the supplier's batch record.",
                "Define the test scope before sampling: identity, purity, assay, water content, counter-ion or a specific impurity method.",
            ]),
            ("Sampling and chain of custody", [
                "Agree the sample size, the sampling procedure and the chain of custody. A result is only as useful as the sample it represents. Record the lot, the container and the date.",
                "Ask the laboratory to state the method and the reporting limit. A report without a method is difficult to compare with the supplier's COA.",
            ]),
            ("Reading the report", [
                "Compare the external result with the supplier's COA and the specification. A difference is not automatically a failure; method, sample preparation and laboratory variation can explain it. Review the method before concluding.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("Does third-party testing replace a COA?", "No. It is an additional check. The supplier's lot-specific COA and batch record remain the release documents."),
            ("What should I test?", "Define the scope against the specification: identity, purity, assay, water or a specific impurity method."),
            ("Can I use any laboratory?", "Use a laboratory with the relevant method and a documented chain of custody. Confirm the method before sending the sample."),
        ],
        "related": ["peptide-supplier-audit-checklist", "hplc-purity-vs-peptide-content"],
    },
    {
        "slug": "bpc-157-specification",
        "kicker": "Product specification",
        "title": "BPC-157 Specification: CAS, Sequence, Purity and Pack Sizes",
        "h1": "BPC-157 specification: CAS, sequence, purity and pack sizes",
        "description": "A product-specific reference for BPC-157: CAS 137525-51-0, sequence, molecular weight, lyophilized form and 10-vial pack sizes.",
        "summary": "BPC-157 is a synthetic pentadecapeptide supplied as a lyophilized powder. The catalogue identity is CAS 137525-51-0, with 2 mg, 5 mg, 10 mg and 20 mg kits.",
        "intro": [
            "This note is a specification reference for the single BPC-157 product. The family-level BPC-157/TB-500 note covers the blend and the comparison; this page focuses on the identity and pack choices for BPC-157 itself.",
            "Use the product page for the current price and the full technical summary.",
        ],
        "sections": [
            ("Identity and form", [
                "The catalogue lists BPC-157 as a lyophilized powder with a white to off-white appearance. The sequence is Gly-Glu-Pro-Pro-Pro-Gly-Lys-Pro-Ala-Asp-Asp-Ala-Gly-Leu-Val and the molecular weight is 1419.53 Da.",
                "The CAS number is 137525-51-0. The product page links to public chemical and literature records for independent identity checks.",
            ]),
            ("Pack sizes and documentation", [
                "Available kits are 2 mg, 5 mg, 10 mg and 20 mg, each containing ten vials. The price is quoted per kit. The SKU and fill weight should be confirmed in the quotation.",
                "Request the lot-specific COA, HPLC chromatogram, MS identity record and SDS for the exact pack. The catalogue purity is a specification target, not a lot result.",
            ]),
            ("Handling", [
                "Store the sealed lyophilized powder at -20 °C, desiccated and protected from light. Equilibrate to room temperature before opening. The material is for laboratory research and formulation evaluation only.",
            ]),
        ],
        "products": ["bpc-157"],
        "faqs": [
            ("What is the CAS number of BPC-157?", "The catalogue lists CAS 137525-51-0."),
            ("What pack sizes are available?", "2 mg, 5 mg, 10 mg and 20 mg kits, each containing ten vials."),
            ("Is the product a powder or a liquid?", "The catalogue BPC-157 is a lyophilized powder. The BPC-157/TB-500 blend is a separate SKU."),
        ],
        "related": ["bpc-157-tb-500-repair-peptides", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "ghk-cu-cosmetic-formulation",
        "kicker": "Cosmetic formulation",
        "title": "GHK-Cu in Cosmetic Formulation: Compatibility and Stability",
        "h1": "GHK-Cu in cosmetic formulation: compatibility and stability",
        "description": "A formulation reference for GHK-Cu: copper-peptide compatibility, pH, chelators, packaging and stability-testing questions.",
        "summary": "GHK-Cu is a copper-peptide complex. Formulation work should account for pH, chelators, packaging and the interaction of copper with other ingredients; the catalogue does not provide a finished formulation.",
        "intro": [
            "GHK-Cu is supplied as a blue to blue-green lyophilized powder for cosmetic formulation research. Its colour is characteristic of the copper complex, but it also signals that formulation chemistry matters.",
            "This note lists the compatibility questions a formulator should test in the intended base.",
        ],
        "sections": [
            ("Copper and the formulation", [
                "Copper ions can interact with chelators, reducing agents and some polymers. A formula that works with a non-copper peptide may not behave the same way with GHK-Cu. Test the intended base rather than assuming compatibility.",
                "The pH range, the buffer and the preservative system should be evaluated together. The catalogue does not provide a universal pH or preservative recommendation for a customer-specific formula.",
            ]),
            ("Stability testing", [
                "Evaluate appearance, pH, viscosity and peptide identity over the intended shelf life. A visual colour change may indicate a chemical or physical change, but it is not a substitute for analytical testing.",
                "Packaging and light exposure matter. Choose a container and closure that protect the formula and confirm compatibility with the preservative system.",
            ]),
            ("Sourcing and documentation", [
                "Request the lot COA, HPLC/ MS records and SDS for the GHK-Cu grade used in the study. Keep the lot number with the formulation record so a future batch can be compared.",
            ]),
        ],
        "products": ["ghk-cu", "ahk-cu"],
        "faqs": [
            ("Can GHK-Cu be used in any cosmetic base?", "Compatibility depends on the base, pH, chelators and preservatives. Test the intended formula; the catalogue does not provide a universal base recommendation."),
            ("Why is the colour blue?", "The copper-peptide complex is blue to blue-green. Colour is not a purity measurement."),
            ("Do you provide a stability protocol?", "The catalogue is a research-material reference. Stability testing for a customer-specific formula remains the formulator's responsibility."),
        ],
        "related": ["cosmetic-peptides-ghk-cu-snap-8-matrixyl", "cosmetic-peptide-stability"],
    },
    {
        "slug": "snap-8-matrixyl-formulation",
        "kicker": "Cosmetic comparison",
        "title": "Snap-8 and Matrixyl: Formulation and Sourcing Comparison",
        "h1": "Snap-8 and Matrixyl: formulation and sourcing comparison",
        "description": "A comparison note for Snap-8 and Matrixyl: identity, appearance, pack sizes and formulation questions for cosmetic buyers.",
        "summary": "Snap-8 and Matrixyl are different cosmetic peptides with different sequences and molecular weights. They can be evaluated in the same formulation program, but they are not interchangeable ingredients.",
        "intro": [
            "Snap-8 (acetyl octapeptide-3) and Matrixyl (palmitoyl pentapeptide-4) are often listed together in cosmetic peptide catalogues. Similar appearance does not mean equivalent function or equivalent formulation behaviour.",
            "This note compares the catalogue facts and the questions to ask before selecting a pack.",
        ],
        "sections": [
            ("Identity and appearance", [
                "Both are supplied as white to off-white lyophilized powders, but they have different CAS numbers, sequences and molecular weights. The product pages list the identifiers for each molecule.",
                "The catalogue packs Snap-8 at 10 mg and 100 mg, and Matrixyl at 10 mg. Confirm the SKU and fill weight in the quotation.",
            ]),
            ("Formulation questions", [
                "Solubility, pH compatibility and preservation should be evaluated for each peptide in the intended base. A formulation developed for one peptide is not automatically suitable for the other.",
                "If the program compares both, keep separate samples and separate analytical records so the results can be attributed to the correct molecule.",
            ]),
            ("Sourcing", [
                "Request the lot COA, HPLC/ MS records and SDS for each peptide. A combined quotation should still list separate SKUs and separate documentation.",
            ]),
        ],
        "products": ["snap-8", "matrixyl"],
        "faqs": [
            ("Are Snap-8 and Matrixyl the same type of peptide?", "No. They have different sequences and molecular weights; the catalogue lists them as separate products."),
            ("Can I use them in the same formula?", "That is a formulation decision. Evaluate each peptide's compatibility and stability in the intended base rather than assuming they behave the same way."),
            ("What pack sizes are listed?", "Snap-8 at 10 mg and 100 mg; Matrixyl at 10 mg. Confirm the exact kit in the quotation."),
        ],
        "related": ["cosmetic-peptides-ghk-cu-snap-8-matrixyl", "cosmetic-peptide-stability"],
    },
    {
        "slug": "nad-plus-nmn-bulk-selection",
        "kicker": "Bulk selection",
        "title": "NAD+ vs NMN Bulk Selection: Pack Size, Assay and Handling",
        "h1": "NAD+ vs NMN bulk selection: pack size, assay and handling",
        "description": "A buyer guide to selecting NAD+ or NMN pack formats: milligram vial kits versus gram/kilogram bulk packs, assay, water content and storage.",
        "summary": "NAD+ is listed in milligram vial kits; NMN is listed in gram and kilogram bulk packs. The first selection question is the pack unit, not the molecule name.",
        "intro": [
            "NAD+ and NMN are related raw materials with different catalogue formats. The wrong pack unit can make a price comparison misleading and create unnecessary handling work.",
            "This note focuses on the selection decision; the material-level reference is covered in the NAD+/NMN product note.",
        ],
        "sections": [
            ("Start with the pack unit", [
                "NAD+ is offered in 100 mg, 500 mg and 1000 mg vial kits. NMN is offered in 10 g, 50 g, 100 g and 1 kg packs. If the study needs a small number of vials, the NAD+ kit may be the practical format. If the work needs a bulk powder, NMN is the gram/kilogram route.",
                "Do not compare the price of a 100 mg NAD+ kit with a 10 g NMN pack without normalising the unit.",
            ]),
            ("Assay and water content", [
                "Ask for the lot COA, assay method and water-content result. The net mass and the stability of a bulk powder depend on the form and the residual moisture, not only the label purity.",
                "The storage recommendation is -20 °C, desiccated and protected from light for both materials. Confirm the shipping configuration for the destination.",
            ]),
        ],
        "products": ["nad-plus", "nmn", "aicar"],
        "faqs": [
            ("Is NAD+ sold in grams?", "The catalogue NAD+ is listed in milligram vial kits. NMN is listed in gram and kilogram packs."),
            ("Which is easier for a small study?", "A milligram vial kit may be more practical for a small study; the choice depends on the required quantity and handling."),
            ("What documents should I request?", "The lot COA, HPLC/ MS records, water-content result where available, and SDS."),
        ],
        "related": ["nad-plus-nmn-raw-materials", "bulk-powder-packaging"],
    },
    {
        "slug": "epithalon-pinealon-reference",
        "kicker": "Product pair",
        "title": "Epithalon and Pinealon: A Paired Product Reference",
        "h1": "Epithalon and Pinealon: a paired product reference",
        "description": "A reference note on Epithalon and Pinealon: CAS records, sequences, pack sizes and documentation for the two bioregulator peptides.",
        "summary": "Epithalon and Pinealon are short bioregulator peptides with different sequences and CAS records. They are supplied as lyophilized powders in 10-vial kits.",
        "intro": [
            "Epithalon (Epitalon, AEDG) and Pinealon (EDR) are often requested together because both are short bioregulator peptides. They are separate molecules with separate specifications.",
            "This note provides a compact identity and pack reference; the wider family table is in the bioregulator note.",
        ],
        "sections": [
            ("Identity", [
                "Epithalon is listed with CAS 307297-39-8 and a molecular weight of 390.35 Da. Pinealon is listed with CAS 175175-23-2. The product pages state the sequence or composition and the available pack sizes.",
                "The catalogue forms are lyophilized powders with a white to off-white appearance.",
            ]),
            ("Packs and documents", [
                "Epithalon is listed at 10 mg and 50 mg kits; Pinealon at 5 mg, 10 mg and 20 mg kits. Each kit contains ten vials. Request the lot COA, HPLC/ MS records and SDS for the exact SKU.",
            ]),
        ],
        "products": ["epithalon", "pinealon"],
        "faqs": [
            ("Are Epithalon and Pinealon the same peptide?", "No. They have different sequences and CAS records."),
            ("What are the pack sizes?", "Epithalon: 10 mg and 50 mg kits. Pinealon: 5 mg, 10 mg and 20 mg kits."),
            ("What documents are available?", "A lot-specific COA, HPLC chromatogram, MS identity record and SDS can be requested."),
        ],
        "related": ["bioregulator-peptide-reference", "peptide-coa-red-flags"],
    },
    {
        "slug": "ll-37-liquid-vs-powder",
        "kicker": "Format reference",
        "title": "LL-37 Liquid vs Powder: Format, Handling and Documentation",
        "h1": "LL-37 liquid vs powder: format, handling and documentation",
        "description": "A format reference for LL-37: 5 mg lyophilized powder versus 5 mL and 10 mL liquid configurations, handling and documents.",
        "summary": "LL-37 is listed in a 5 mg lyophilized powder and in 5 mL and 10 mL liquid configurations. The format changes the handling and shipping questions; it is not only a different pack size.",
        "intro": [
            "The LL-37 catalogue page includes both a lyophilized powder and liquid configurations. Buyers should select the format that matches the laboratory workflow and confirm the shipping condition.",
            "This note focuses on the format decision, not on biological claims.",
        ],
        "sections": [
            ("Powder versus liquid", [
                "The 5 mg configuration is a lyophilized powder. The 5 mL and 10 mL configurations are liquid formats. The storage, handling and shipping requirements may differ, so the exact SKU and format should be confirmed in the quotation.",
                "Do not assume the liquid format can be stored or handled in the same way as the lyophilized powder.",
            ]),
            ("Documentation", [
                "Request the lot COA, analytical records and SDS for the exact format. For a liquid, confirm the concentration, the container and the storage condition. For a powder, confirm the fill weight and the reconstitution question separately.",
            ]),
        ],
        "products": ["ll-37"],
        "faqs": [
            ("Is LL-37 always a powder?", "The catalogue includes a 5 mg lyophilized powder and 5 mL / 10 mL liquid configurations."),
            ("Do the formats have the same storage?", "Confirm the storage and shipping condition for the exact format; the powder and liquid configurations may differ."),
            ("Can I request a COA for the liquid?", "Yes. Request the lot-specific document for the exact SKU and format."),
        ],
        "related": ["bioregulator-peptide-reference", "lyophilized-peptide-storage-shipping"],
    },
    {
        "slug": "mots-c-ss-31-mitochondrial",
        "kicker": "Research pair",
        "title": "MOTS-c and SS-31: A Mitochondrial Research Pair",
        "h1": "MOTS-c and SS-31: a mitochondrial research pair",
        "description": "A paired reference for MOTS-c and SS-31: identity, molecular weight, pack sizes and documentation for mitochondrial research.",
        "summary": "MOTS-c and SS-31 are different research peptides used in mitochondrial research models. They have different sequences and pack sizes and should not be treated as interchangeable.",
        "intro": [
            "MOTS-c and SS-31 are often grouped in mitochondrial research discussions, but the catalogue lists them as separate products with separate identities.",
            "This note gives a short paired reference for buyers who need both.",
        ],
        "sections": [
            ("Identity", [
                "MOTS-c is listed with CAS 1627580-64-6 and a molecular weight of 2174.56 Da. SS-31 (elamipretide) is listed with CAS 736992-21-5 and a molecular weight of 639.77 Da. The sequences and pack sizes are on the individual product pages.",
                "The catalogue forms are lyophilized powders with a white to off-white appearance.",
            ]),
            ("Packs and documentation", [
                "MOTS-c is listed at 10, 15, 20 and 40 mg kits; SS-31 at 5, 10 and 50 mg kits. Request the lot COA, HPLC/ MS records and SDS for each product separately.",
            ]),
        ],
        "products": ["mots-c", "ss-31"],
        "faqs": [
            ("Are MOTS-c and SS-31 the same molecule?", "No. They have different sequences, CAS numbers and molecular weights."),
            ("What pack sizes are available?", "MOTS-c: 10, 15, 20 and 40 mg kits. SS-31: 5, 10 and 50 mg kits."),
            ("Can I get both in one quotation?", "Yes, but the quotation should list each SKU and document set separately."),
        ],
        "related": ["mitochondrial-longevity-peptides", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "kpv-thymosin-alpha-1-ara-290",
        "kicker": "Research triad",
        "title": "KPV, Thymosin Alpha-1 and ARA-290: Identity and Sourcing",
        "h1": "KPV, Thymosin Alpha-1 and ARA-290: identity and sourcing",
        "description": "A reference note on KPV, Thymosin Alpha-1 and ARA-290: identity, pack sizes and documentation for three immune-signalling research peptides.",
        "summary": "KPV, Thymosin Alpha-1 and ARA-290 are distinct research peptides with different sequences, molecular weights and pack sizes. They are not interchangeable.",
        "intro": [
            "These three peptides are often grouped in immune-signalling research discussions. The catalogue treats them as separate products with separate specs.",
            "This note is an identity and sourcing reference.",
        ],
        "sections": [
            ("Identity", [
                "KPV is listed with CAS 67727-97-3. Thymosin Alpha-1 is listed with CAS 62304-98-7. ARA-290 (cibinetide) is listed with CAS 1208243-50-8. The product pages provide the sequences and molecular weights.",
                "All three are lyophilized powders in the catalogue.",
            ]),
            ("Packs and documents", [
                "KPV is listed at 5 and 10 mg kits; Thymosin Alpha-1 at 5 and 10 mg; ARA-290 at 10, 16 and 40 mg. Request the lot COA, HPLC/ MS records and SDS for each SKU.",
            ]),
        ],
        "products": ["kpv", "thymosin-alpha-1", "ara-290"],
        "faqs": [
            ("Are these peptides interchangeable?", "No. They have different sequences, CAS numbers and molecular weights."),
            ("What are the pack sizes?", "KPV: 5 and 10 mg. Thymosin Alpha-1: 5 and 10 mg. ARA-290: 10, 16 and 40 mg."),
            ("What documents should I request?", "A lot-specific COA, HPLC chromatogram, MS identity record and SDS for each product."),
        ],
        "related": ["bioregulator-peptide-reference", "peptide-coa-red-flags"],
    },
    {
        "slug": "glutathione-aicar-5-amino-1mq",
        "kicker": "Small-molecule reference",
        "title": "Glutathione, AICAR and 5-Amino-1MQ: A Small-Molecule Reference",
        "h1": "Glutathione, AICAR and 5-Amino-1MQ: a small-molecule reference",
        "description": "A reference on glutathione, AICAR and 5-Amino-1MQ: forms, appearance, milligram vial kits and documentation.",
        "summary": "Glutathione, AICAR and 5-Amino-1MQ are non-peptide small molecules supplied in milligram vial kits. Their appearance and handling differ, and they should not be treated as a generic 'research powder'.",
        "intro": [
            "These three products are often grouped with peptide actives, but they are small molecules with their own identities, forms and analytical questions.",
            "This note is a compact reference for buyers comparing the catalogue formats.",
        ],
        "sections": [
            ("Forms and appearance", [
                "Glutathione is listed as a white crystalline powder; AICAR as white to off-white; 5-Amino-1MQ as yellow to orange. The colour difference is expected and is not a purity grade.",
                "The catalogue packs these products in milligram vial kits rather than gram bulk packs.",
            ]),
            ("Documentation", [
                "Request the lot COA, HPLC chromatogram, MS identity record and SDS for the exact product. Confirm the fill weight and the number of vials in the kit.",
            ]),
        ],
        "products": ["glutathione", "aicar", "5-amino-1mq"],
        "faqs": [
            ("Are these products peptides?", "No. They are non-peptide small molecules listed in the catalogue."),
            ("Why is 5-Amino-1MQ yellow?", "The catalogue describes it as a yellow to orange powder; colour is a visual descriptor, not a purity grade."),
            ("What pack format is used?", "Milligram vial kits. Confirm the exact fill and kit configuration in the quotation."),
        ],
        "related": ["specialty-actives-small-molecules", "peptide-coa-red-flags"],
    },
    {
        "slug": "cbd-isolate-jurisdiction",
        "kicker": "Regulated material",
        "title": "CBD Isolate: Handling, Documentation and Jurisdiction Checks",
        "h1": "CBD isolate: handling, documentation and jurisdiction checks",
        "description": "A reference on CBD isolate handling, documentation and jurisdiction checks for laboratory research buyers.",
        "summary": "CBD isolate is supplied for laboratory research only. Import, licensing and possession requirements vary by jurisdiction and must be confirmed before ordering.",
        "intro": [
            "CBD is regulated differently across countries and, in some countries, across states or regions. The catalogue product is a research-grade isolate, not a consumer product.",
            "This note focuses on the buyer's compliance and documentation checks.",
        ],
        "sections": [
            ("Product and documentation", [
                "The catalogue lists CBD isolate as a white to off-white crystalline powder with a stated purity. Request the lot COA, HPLC/ MS records and SDS for the exact pack.",
                "Check the cannabinoid profile reported on the COA and the storage recommendation. Keep the lot record with the material.",
            ]),
            ("Jurisdiction checks", [
                "Before ordering, confirm the import, licensing and research-use requirements for the destination. A supplier cannot decide the buyer's local compliance position.",
                "If a permit or import authorisation is required, confirm the requirement before the shipment is booked.",
            ]),
        ],
        "products": ["cbd"],
        "faqs": [
            ("Is CBD legal in my country?", "CBD is regulated differently in every jurisdiction. Confirm the import, licensing and research-use requirements for your destination."),
            ("Is this a consumer product?", "No. The catalogue CBD isolate is supplied for laboratory research only."),
            ("What documents are available?", "A lot-specific COA, HPLC/ MS records and SDS can be requested for the exact pack."),
        ],
        "related": ["specialty-actives-small-molecules", "research-use-only-compliance"],
    },
    {
        "slug": "cosmetic-peptide-stability",
        "kicker": "Formulation science",
        "title": "Cosmetic Peptide Stability: pH, Preservatives and Packaging",
        "h1": "Cosmetic peptide stability: pH, preservatives and packaging",
        "description": "A formulation reference on cosmetic peptide stability: pH, preservative interactions, packaging, light and accelerated testing.",
        "summary": "Cosmetic peptide stability is formulation-specific. pH, preservatives, chelators, packaging and light can change the peptide or the formula, so a supplier's bulk specification is not a finished-formula stability claim.",
        "intro": [
            "A cosmetic peptide can be stable as a raw material and unstable in a finished formula. The finished formula has its own pH, water activity, preservative system and packaging.",
            "This note lists the variables a formulator should include in a stability program.",
        ],
        "sections": [
            ("pH and solubility", [
                "The pH of the base can affect peptide solubility, charge and interactions with other ingredients. Test the intended pH range rather than relying on a generic recommendation.",
                "If the peptide is not freely soluble at the target pH, a solubiliser or a different base may be required. Confirm the final appearance and homogeneity.",
            ]),
            ("Preservatives and packaging", [
                "Preservatives and chelators can interact with peptides or with copper complexes. Evaluate the preservative system in the final formula, not only in a blank base.",
                "Packaging affects light, oxygen and moisture exposure. Choose a container and closure that protect the formula and confirm compatibility with the preservative system.",
            ]),
            ("Testing", [
                "A stability program should include appearance, pH, viscosity and a peptide-specific analytical method at defined time points. A visual check alone is not a stability result.",
            ]),
        ],
        "products": ["ghk-cu", "snap-8", "matrixyl"],
        "faqs": [
            ("Can you recommend a pH for a cosmetic peptide?", "The appropriate pH depends on the peptide, the base and the preservative system. Test the intended formula rather than using a universal value."),
            ("Do preservatives affect peptides?", "They can. Evaluate the complete preservative system in the final formula."),
            ("Is a visual stability check enough?", "No. Include pH, appearance, viscosity and a peptide-specific analytical method at defined time points."),
        ],
        "related": ["ghk-cu-cosmetic-formulation", "snap-8-matrixyl-formulation"],
    },
    {
        "slug": "peptide-solubility-reconstitution",
        "kicker": "Laboratory handling",
        "title": "Peptide Solubility and Reconstitution for Laboratory Use",
        "h1": "Peptide solubility and reconstitution for laboratory use",
        "description": "A laboratory reference on peptide solubility, solvent choice, concentration, pH and handling before analysis.",
        "summary": "Peptide solubility depends on the sequence, the counter-ion, the pH and the solvent. A single reconstitution recipe does not apply to every peptide.",
        "intro": [
            "A lyophilized peptide must be brought into solution for many laboratory methods. The wrong solvent or concentration can produce incomplete dissolution, aggregation or a misleading analytical result.",
            "This note is a general laboratory reference, not a protocol for a specific product.",
        ],
        "sections": [
            ("Solvent and pH", [
                "Start with the solvent and pH recommended for the specific peptide and method. Some peptides dissolve readily in water; others require a buffer, a small amount of organic solvent or a pH adjustment.",
                "Add the solvent gradually and observe the solution. Do not assume that a cloudy solution is a purity problem; it may be a solubility or pH issue.",
            ]),
            ("Concentration and handling", [
                "Prepare the concentration required by the method and avoid unnecessary freeze-thaw cycles. Keep the solution protected from light and use it within the validated window for the method.",
                "For a quantitative assay, confirm that the peptide is fully dissolved and that the sample preparation is compatible with the analytical method.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("What solvent should I use?", "It depends on the peptide, the counter-ion and the method. Start with the product-specific guidance and confirm solubility experimentally."),
            ("Why is my peptide cloudy?", "Incomplete dissolution, pH, concentration or aggregation can cause cloudiness. Review the solvent and preparation before assuming a purity issue."),
            ("Can I freeze-thaw a solution?", "Avoid unnecessary freeze-thaw cycles. Prepare the amount needed for the method and follow the validated storage conditions."),
        ],
        "related": ["lyophilized-peptide-storage-shipping", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "bulk-powder-packaging",
        "kicker": "Packaging reference",
        "title": "Bulk Powder Packaging: Moisture, Static and Container Choice",
        "h1": "Bulk powder packaging: moisture, static and container choice",
        "description": "A packaging reference for bulk research powders: moisture barrier, desiccant, static, headspace, container compatibility and labelling.",
        "summary": "Bulk powder packaging should control moisture, static and contamination. The container, closure, desiccant and label are part of the specification, not an afterthought.",
        "intro": [
            "A bulk powder is exposed to more handling than a sealed vial kit. Packaging decisions affect moisture uptake, static loss and the ability to recover the material cleanly.",
            "This note covers the buyer-side questions for a bulk pack specification.",
        ],
        "sections": [
            ("Moisture and headspace", [
                "Choose a container and closure that limit moisture ingress. A desiccant may be appropriate for a hygroscopic powder; confirm that it is compatible with the material and the container.",
                "Headspace and fill weight should be defined. A partially filled container with a large headspace may be more sensitive to moisture and static.",
            ]),
            ("Static and recovery", [
                "Fine powders can carry static and adhere to the container or the weighing tool. The container material and the handling procedure should be chosen to reduce loss and contamination.",
                "For a custom pack, ask how the fill weight is verified and how the material is dispensed without cross-contamination.",
            ]),
            ("Labelling", [
                "The label should identify the product, the lot, the net weight, the storage condition and the research-use statement. A bulk label without a lot number is a traceability problem.",
            ]),
        ],
        "products": ["nmn", "tmg", "ergothioneine", "cbd"],
        "faqs": [
            ("Does a bulk pack need a desiccant?", "It depends on the material's hygroscopicity and the container. Ask for the packaging specification and the storage condition."),
            ("How is fill weight verified?", "The supplier should state the weighing or dispensing method and the tolerance for the pack."),
            ("What should the label include?", "Product, lot, net weight, storage condition and the research-use statement."),
        ],
        "related": ["nad-plus-nmn-bulk-selection", "lyophilized-peptide-storage-shipping"],
    },
    {
        "slug": "peptide-sequence-nomenclature",
        "kicker": "Identity reference",
        "title": "Peptide Sequence, Nomenclature and Synonyms: A Buyer's Reference",
        "h1": "Peptide sequence, nomenclature and synonyms: a buyer's reference",
        "description": "A reference on peptide sequences, one-letter and three-letter notation, synonyms, CAS numbers and how to avoid identity mismatches.",
        "summary": "A peptide can appear under a common name, a synonym and a sequence. The buyer should confirm the identity from the sequence, molecular weight and CAS record, not from the product name alone.",
        "intro": [
            "Product names are not standardized across suppliers. BPC-157, TB-500, GHK-Cu and other peptides may appear with synonyms, abbreviations or a sequence notation.",
            "This note explains the identity fields to compare before a purchase order.",
        ],
        "sections": [
            ("Names and synonyms", [
                "A common name may refer to a peptide family, a fragment or a specific synthetic construct. Check the synonym list on the product page and the full name, not only the short label.",
                "For a blend, the component names and the ratio matter more than a marketing name.",
            ]),
            ("Sequence and molecular weight", [
                "The sequence and the molecular weight are stronger identifiers than a trade name. Compare the sequence notation, the calculated mass and the MS identity record.",
                "A single-letter sequence can be ambiguous if the terminal groups or modifications are not stated. Ask for the full chemical description when the modification matters.",
            ]),
            ("CAS and public records", [
                "Use the CAS record and the public chemical links as additional identity checks. A CAS number alone does not prove the batch identity; it should be consistent with the sequence and the analytical data.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "ghk-cu", "epithalon"],
        "faqs": [
            ("Is the product name enough to identify a peptide?", "No. Confirm the full name, sequence, molecular weight and CAS record where available."),
            ("What is the difference between one-letter and three-letter notation?", "They are two ways to represent the amino-acid sequence. The terminal groups and modifications still need to be stated."),
            ("Can two suppliers use different names for the same peptide?", "Yes. Compare the identity fields rather than relying on the short name."),
        ],
        "related": ["verify-research-peptide-supplier", "peptide-coa-red-flags"],
    },
]
