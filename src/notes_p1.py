# -*- coding: utf-8 -*-
"""P1 rewrites: NAD+/NMN division and category duplication."""

P1 = {}

P1["nad-plus-nmn-raw-materials"] = {
    "slug": "nad-plus-nmn-raw-materials",
    "kicker": "Raw material reference",
    "title": "NAD+ and NMN Raw Materials: Forms, Assay and Batch Documentation",
    "h1": "NAD+ and NMN raw materials: forms, assay and batch documentation",
    "description": "A raw-material reference for NAD+ and NMN: identity, form, assay, water content, storage and lot documentation.",
    "summary": "NAD+ and NMN are different molecules with different forms and analytical questions. This note focuses on identity, assay, water content, storage and lot documentation; pack selection is covered separately.",
    "intro": [
        "This note is the material-level reference. It does not repeat the pack-selection comparison; the commercial pack guide is linked separately.",
        "Use it when the question is what the material is, how it is measured and what the batch record should contain.",
    ],
    "sections": [
        ("NAD+ and NMN are different molecules", [
            "NAD+ is the dinucleotide coenzyme listed under CAS 53-84-9. NMN is the mononucleotide precursor listed under CAS 1094-61-7. They are related biochemically but are not interchangeable raw materials, and a specification for one should not be applied to the other.",
            "The catalogue lists NAD+ in milligram vial kits and NMN in gram/kilogram packs. That packaging difference is a procurement fact, not a definition of the molecules; the pack comparison is handled in the bulk-selection note.",
        ]),
        ("Assay, water and net mass", [
            "A purity figure from HPLC and an assay or content result answer different questions. For a raw material, the buyer should ask which value is reported, which method was used and whether water or counter-ion corrections are included.",
            "Water content matters because it affects net mass and stability. A COA that reports assay without a water result may still be valid, but the buyer should know whether the content is calculated on an as-is or dried basis.",
            "Do not infer net peptide or net coenzyme mass from an HPLC area percentage alone. Ask for the calculation and the basis if the mass balance matters to the study.",
        ]),
        ("Storage and batch documentation", [
            "The catalogue storage recommendation is -20 °C, desiccated and protected from light. Equilibrate the sealed container to room temperature before opening and avoid repeated temperature cycling.",
            "The lot file should connect the material to a COA, an analytical method and a batch record. For NAD+ and NMN, the identity record and the assay result should be read together rather than as a single marketing number.",
            "If third-party testing is required, state the method and scope before the sample is sent. A general “third-party tested” statement is less useful than a report tied to the lot and method.",
        ]),
        ("What to request before comparing suppliers", [
            "Request the current lot COA, the HPLC/assay method, the water-content result where available and the SDS. Confirm whether the COA describes the exact pack size and form being quoted.",
            "Ask how the supplier distinguishes NAD+ from NMN in its identity record. A name-only match is not enough for two related nucleotides with different masses and functions.",
            "If the supplier cannot state the assay basis, treat the quote as comparison-incomplete. The lower price may reflect a different unit, form or analytical scope rather than a better material.",
        ]),
        ("Where the pack guide fits", [
            "Once the material identity and documentation are acceptable, use the bulk-selection note for pack units, MOQ, price normalization and first-order planning. The two notes are deliberately separate.",
        ]),
    ],
    "products": ["nad-plus", "nmn", "aicar"],
    "faqs": [
        ("Are NAD+ and NMN the same raw material?", "No. They are different molecules with different CAS records, masses and forms. A specification for one should not be applied to the other."),
        ("What assay basis should I request?", "Ask whether the result is as-is or dried, which method was used and whether water or counter-ion corrections are included."),
        ("Does HPLC purity equal content?", "No. HPLC area purity and assay/content are different measurements. The COA should state which one is reported."),
        ("How should NAD+ and NMN be stored?", "The catalogue recommends -20 °C, desiccated and protected from light. Equilibrate sealed material before opening."),
        ("What documents should accompany the lot?", "A lot-specific COA, analytical method, water-content result where available, SDS and any agreed third-party report."),
        ("Where is pack selection covered?", "In the NAD+ vs NMN bulk-selection note, which focuses on units, MOQ and procurement rather than material identity."),
    ],
    "related": ["nad-plus-nmn-bulk-selection", "hplc-purity-vs-peptide-content", "lyophilized-peptide-storage-shipping"],
}

P1["nad-plus-nmn-bulk-selection"] = {
    "slug": "nad-plus-nmn-bulk-selection",
    "kicker": "Bulk procurement",
    "title": "NAD+ vs NMN Bulk Selection: Pack Units, MOQ and First-Order Planning",
    "h1": "NAD+ vs NMN bulk selection: pack units, MOQ and first-order planning",
    "description": "A procurement guide to NAD+ milligram kits versus NMN gram/kilogram packs, MOQ, price normalization and first-order planning.",
    "summary": "The first bulk-selection question is the pack unit and the quantity you can actually use, not the molecule name. This note covers pack units, MOQ, price normalization and first-order planning; material identity and assay are covered separately.",
    "intro": [
        "This note is the commercial pack guide. It deliberately avoids repeating the NAD+/NMN identity and assay explanation; the raw-material note is linked separately.",
        "Use it when the question is which pack to buy, how to compare a kit with a bulk pack and how much to order for a first study.",
    ],
    "sections": [
        ("Start with the pack unit", [
            "NAD+ is listed in 100 mg, 500 mg and 1000 mg vial kits. NMN is listed in 10 g, 50 g, 100 g and 1 kg packs. The same catalogue can contain both, but the units are not interchangeable.",
            "A small study that needs a few vials should not be forced into a kilogram pack. A larger formulation or analytical program should not buy dozens of milligram kits if a gram pack is the practical unit.",
        ]),
        ("Normalize price before comparing", [
            "Convert the quote to a common basis, such as price per gram or price per milligram, and state the fill used in the calculation. A 100 mg NAD+ kit and a 10 g NMN pack are not a like-for-like price comparison.",
            "Add the documentation, freight and testing scope before ranking the quotes. A lower unit price with excluded documents or freight is not automatically the lower delivered cost.",
        ]),
        ("MOQ and quantity planning", [
            "For NAD+, the MOQ is one kit, which contains ten vials. For NMN, the MOQ starts at 10 g. Confirm whether the quote is per kit or per pack and whether a partial pack is available.",
            "Plan the first order around the amount that can be used within the storage window. A larger pack may lower the unit price but increase the risk of unused material if the study is small.",
            "Ask for the lead time and the documentation lead time separately. A stock pack and a custom fill do not have the same planning horizon.",
        ]),
        ("Choosing a pack for a first study", [
            "For a first evaluation, choose the smallest pack that supports the number of experiments and the required replicates. Keep the lot number and COA with the material so a repeat order can be compared.",
            "If the program needs both NAD+ and NMN, keep the two SKUs and their documents separate. A combined quotation should still identify each unit, pack and document set.",
        ]),
        ("What not to compare", [
            "Do not use this note to decide which molecule is biologically appropriate; that is a research-design question. Do not use an HPLC area percentage from one material to infer the content of the other.",
        ]),
    ],
    "products": ["nad-plus", "nmn", "aicar"],
    "faqs": [
        ("Is NAD+ sold by the gram?", "The catalogue lists NAD+ in milligram vial kits. NMN is listed in gram and kilogram packs."),
        ("How do I compare a kit with a bulk pack?", "Convert both to price per milligram or gram, state the fill and add the documentation and delivery scope."),
        ("What is the NMN MOQ?", "The catalogue starts at 10 g. Confirm the exact pack and price in the quotation."),
        ("What is the NAD+ MOQ?", "One kit containing ten vials. Confirm the fill and SKU before ordering."),
        ("Should I buy the largest pack?", "Only if the quantity can be used within the storage window and the documentation supports the lot. A larger pack is not automatically better value."),
        ("Where are identity and assay covered?", "In the NAD+/NMN raw-material note. This note covers pack units, MOQ and procurement."),
    ],
    "related": ["nad-plus-nmn-raw-materials", "compare-peptide-quotes", "peptide-rfq-template"],
}
