# -*- coding: utf-8 -*-
"""Long-form category guides used by build_categories."""

CATEGORY_GUIDES = {
    "cosmetic": [
        ("Where these cosmetic actives fit", [
            "This category covers two different formulation routes: copper peptides (GHK-Cu and AHK-Cu) and carrier or expression-line peptides (Snap-8 and Matrixyl), alongside antioxidant and small-molecule actives such as glutathione, ergothioneine and CoQ10. The catalogue is a research-material range, not a finished cosmetic line.",
            "The right starting point is the intended formulation system, not the product name alone. A copper peptide and a carrier peptide can have different solubility, pH and compatibility questions, so the specification should be agreed before a pack size is selected.",
        ]),
        ("Copper peptides versus carrier peptides", [
            "GHK-Cu and AHK-Cu are blue to blue-green copper complexes. Their colour is characteristic of the material, but it is not a purity grade. Formulators should evaluate chelators, reducing agents, preservatives and packaging together because the copper complex can interact with the base.",
            "Snap-8 and Matrixyl are white to off-white powders with different sequences and molecular weights. They are not interchangeable. If a project compares both, keep separate samples and separate analytical records so the results can be attributed to the correct molecule.",
        ]),
        ("What to settle before requesting a quote", [
            "Confirm the application category, the target base or pH range, the required pack size, the destination and the documentation scope. If the project needs a custom fill, label or a specific analytical method, state it in the first inquiry rather than after the quotation.",
            "For bulk actives such as TMG, ergothioneine, R-lipoic acid, curcumin and CoQ10, the pack unit is grams or kilograms. For the peptide kits, the unit is a 10-vial kit. Comparing the two without normalising the unit will produce a misleading price comparison.",
        ]),
        ("Documentation and research-use boundary", [
            "Every catalogue lot is described with a COA, HPLC data, MS identity and SDS. Request the records for the exact lot and pack size. The COA is lot-specific; a catalogue purity figure is not a substitute for the measured result.",
            "All products on this page are for laboratory research and formulation evaluation only. The catalogue does not provide a finished formulation, a stability guarantee for a customer-specific base or a medical claim.",
        ]),
    ],
    "repair": [
        ("How the repair group is organised", [
            "The repair and bioregulator group is not one product family. It includes repair-associated peptides such as BPC-157 and TB-500, short bioregulator peptides such as Epithalon, Pinealon, KPV and the Cortagen/Livagen group, and mitochondrial or stress-response research peptides such as SS-31 and MOTS-c.",
            "The molecules differ in sequence, molecular weight, CAS record and pack size. Buyers should select the exact product and SKU, not a generic category description, before requesting a quotation.",
        ]),
        ("Kits, blends and pack sizes", [
            "Most products in this category are supplied as 10-vial kits. The catalogue aggregates the available fill sizes on one product page so the SKU, price and MOQ can be compared without opening several pages. Some products are also available as fixed blends, such as BPC-157 / TB-500.",
            "A blend is a separate SKU with its own component ratio and release record. Do not infer the blend specification from the single-peptide pages, and do not assume that a custom ratio can be substituted without a new quotation.",
        ]),
        ("Identity and documentation", [
            "Check the CAS number, sequence or composition, molecular weight and form on the product page. Some short peptides do not have a publicly assigned CAS number; the page states that explicitly and relies on the sequence and batch record for identity.",
            "Request the lot COA, HPLC chromatogram, MS identity record and SDS. If the product is a blend, request the component-level records. The catalogue does not publish a batch result that cannot be tied to a lot.",
        ]),
        ("Buyer checklist", [
            "State the product, pack size, quantity, destination and required documentation. Confirm the storage and shipping condition, especially for liquid formats such as LL-37 5 mL and 10 mL. Keep the lot number with the material so a future batch can be compared.",
            "All products in this category are research materials. They are not medicines, foods, veterinary products or finished consumer products, and the catalogue does not provide dosing or medical guidance.",
        ]),
    ],
    "blend": [
        ("How to choose between GLOW and KLOW", [
            "The choice is not “which blend is stronger”. GLOW and KLOW are fixed-ratio research kits built around different component sets. KLOW adds KPV to the GHK-Cu / BPC-157 / TB-500 combination used in GLOW; a project that does not need the KPV component should not default to the larger kit.",
            "Start with the component question, then the pack. The catalogue fixes the 70 mg GLOW and 80 mg KLOW formats; a different component combination or ratio is a custom project, not a substitution between the two catalogue kits.",
        ]),
        ("What the blend category is for", [
            "This category is for buyers who have already decided that a pre-formulated blend fits the research workflow. It is not a shortcut for comparing single peptides, and it is not a substitute for the individual product pages when the study needs one defined molecule.",
            "The useful comparison is component identity, ratio, fill weight and the component-level documentation. Those fields — not the kit name alone — determine whether the blend is appropriate for the intended laboratory use.",
        ]),
        ("Blend QC and batch records", [
            "A blend release should identify the components, the ratio, the fill weight and the analytical record used for each component. Request the component-level HPLC/MS records for the exact kit rather than a single total-milligram statement.",
            "Homogeneity and fill are part of the batch record. If the quotation cannot state the component ratio and fill, the buyer cannot compare it with another blend quotation.",
        ]),
        ("Custom ratios and pack sizes", [
            "The catalogue lists GLOW at 70 mg and KLOW at 80 mg, each as a 10-vial kit. A different ratio, component combination or fill weight is a custom project and should be quoted separately after a feasibility and compatibility review.",
            "Do not assume that a custom ratio will use the same release plan or the same price as the catalogue blend.",
        ]),
        ("Documentation and handling", [
            "Request the blend COA, component HPLC/MS records and SDS for the exact kit. Store the sealed lyophilized blend at -20 °C, desiccated and protected from light, and equilibrate to room temperature before opening.",
            "The blend kits are research materials for laboratory and formulation evaluation only, not finished pharmaceutical or cosmetic products.",
        ]),
    ],
    "nad": [
        ("NAD+ and NMN are different pack formats", [
            "NAD+ is listed in 100 mg, 500 mg and 1000 mg vial kits. NMN is listed in 10 g, 50 g, 100 g and 1 kg bulk packs. The difference is not only the molecule; it is the unit a buyer should plan around.",
            "A 100 mg NAD+ kit and a 10 g NMN pack are not like-for-like. Normalise the price and the quantity before comparing quotations, and confirm whether the laboratory workflow needs a small vial kit or a bulk powder.",
        ]),
        ("Assay and analytical questions", [
            "For NAD+, confirm the fill weight and the kit configuration. For NMN, confirm the assay, the water content and the pack size. Both should have a lot-specific COA and an identity record.",
            "HPLC, MS and water content answer different questions. A purity figure without a method is difficult to interpret; ask for the method and the lot result, not only the catalogue target.",
        ]),
        ("Bulk pack selection", [
            "NMN scales from 10 g to 1 kg. For a first evaluation, a smaller pack reduces commitment; for a larger program, confirm the per-pack price, the lead time and the packaging. A bulk pack should have a label with the lot, net weight, storage condition and research-use statement.",
            "AICAR and 5-Amino-1MQ are listed in milligram vial kits, not gram packs. Check the pack unit on each product page before adding them to the same quotation.",
        ]),
        ("Storage and shipping", [
            "Store sealed NAD+ and NMN at -20 °C, desiccated and protected from light. Equilibrate to room temperature before opening to reduce condensation. The standard express configuration is ambient for normal transit; a validated cold chain can be quoted as a project requirement.",
            "These products are for laboratory research only and are not medicines, foods or retail supplements.",
        ]),
    ],
}
