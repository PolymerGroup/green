# -*- coding: utf-8 -*-
"""Research Notes: product encyclopedia hub and reference articles."""
from urllib.parse import quote

from data import (SITE, BRAND, COMPANY, UPDATED, UPDATED_HUMAN, PUBLISHED,
                  BY_SLUG, PRODUCTS)
from ui import e, icon, breadcrumb, cta_band, faq_block
from build import org_node, breadcrumb_schema, faq_schema
from notes_extra import EXTRA_NOTES
from notes_batch1 import BATCH1
from notes_batch2 import BATCH2
from notes_p1 import P1
from notes_b1 import B1
from notes_b2 import B2
from notes_b2_specialty import B2_SPECIALTY
from notes_b2_rest import B2_REST
from notes_b3 import B3
from notes_b3_epi_extra import EXTRA as B3_EPI_EXTRA
from notes_b3_ll37_extra import EXTRA as B3_LL37_EXTRA
from notes_b3_mots_extra import EXTRA as B3_MOTS_EXTRA
from notes_b3_kpv_extra import EXTRA as B3_KPV_EXTRA
from notes_b3_gsh_extra import EXTRA as B3_GSH_EXTRA

for _extra in (B3_EPI_EXTRA, B3_LL37_EXTRA, B3_MOTS_EXTRA, B3_KPV_EXTRA, B3_GSH_EXTRA):
    for _slug, _sections in _extra.items():
        B3[_slug]["sections"].extend(_sections)

NOTE_DATE = "2026-12-07"

NOTES = [
    {
        "slug": "bpc-157-tb-500-repair-peptides",
        "kicker": "Repair peptide reference",
        "title": "BPC-157, TB-500 and the Repair Peptide Reference",
        "h1": "BPC-157, TB-500 and the repair peptide reference",
        "description": "A product encyclopedia note on BPC-157, TB-500 and their fixed blend: identity, sequence, pack formats, documentation and research-use boundaries.",
        "summary": "BPC-157 and TB-500 are synthetic research peptides supplied as lyophilized powders. This note explains how their identities, pack formats and batch documents differ, and why the BPC-157 / TB-500 blend is documented as a separate SKU.",
        "intro": [
            "BPC-157 and TB-500 are two of the most frequently requested repair-research peptides in the SR Biotek catalogue. They are often discussed together, but they are different molecules with different sequences, molecular weights and batch specifications.",
            "This reference is written for laboratory buyers, formulation teams and procurement staff who need to compare identity data, pack configurations and documentation before requesting a quote.",
        ],
        "sections": [
            ("Identity is the first comparison", [
                "BPC-157 is a synthetic pentadecapeptide with the sequence Gly-Glu-Pro-Pro-Pro-Gly-Lys-Pro-Ala-Asp-Asp-Ala-Gly-Leu-Val. TB-500 corresponds to the actin-binding region of thymosin beta-4 and has a different sequence and molecular weight. Neither identity can be confirmed from a product name alone; the batch COA and MS data are the relevant records.",
                "The catalogue lists both molecules as lyophilized powders with a white to off-white appearance. Pack sizes are stated as 10-vial kits, and the price is quoted per kit rather than per vial.",
            ]),
            ("Pack formats and documentation", [
                "BPC-157 is listed in 2 mg, 5 mg, 10 mg and 20 mg kits. TB-500 is listed in 2 mg, 5 mg and 10 mg kits. Each kit contains ten vials of the selected fill size. The SKU on the label, the pack size on the quotation and the lot number on the COA should all refer to the same configuration.",
                "The standard release package described on the Quality & Documentation page is a batch COA, an HPLC chromatogram, an ESI-MS identity record and an SDS. The COA is lot-specific; a catalogue specification is not a substitute for the measured result for a particular batch.",
            ]),
            ("Why the blend is a separate reference", [
                "The BPC-157 / TB-500 blend is not a synonym for either single peptide. It is a fixed-ratio blend supplied in 10 mg (5 + 5 mg), 20 mg (10 + 10 mg) and 30 mg (15 + 15 mg) kits. The component ratio, the fill weight and the analytical release should be read from the blend specification, not inferred from the single-peptide pages.",
                "For procurement, state the blend SKU and the component ratio in the request. If the intended work requires a different ratio, ask for a custom quotation rather than assuming the catalogue blend can be altered without a new specification.",
            ]),
            ("Research-use boundary", [
                "These materials are supplied for laboratory research and formulation evaluation only. The catalogue does not provide dosing, medical or veterinary guidance. Buyers are responsible for confirming that their intended use, import requirements and local licensing are appropriate.",
            ]),
        ],
        "products": ["bpc-157", "tb-500", "bpc-157-tb-500-blend"],
        "faqs": [
            ("Are BPC-157 and TB-500 the same peptide?", "No. They have different sequences and molecular weights. The product pages list the identity data for each molecule, and the blend has its own ratio and specification."),
            ("Can I receive a COA before ordering?", "Yes. Share the molecule, pack size and destination. SR Biotek can provide the current batch COA, HPLC chromatogram and MS identity record for review before an order is placed."),
            ("What is the difference between a 10-vial kit and a bulk order?", "The catalogue kit contains ten vials of one fill size. A bulk quotation can combine multiple kits or a custom fill; the SKU, fill weight and documentation should be confirmed in the quotation."),
            ("Does the blend contain 5 mg of each peptide?", "The 10 mg blend is listed as 5 + 5 mg. The 20 mg and 30 mg blends use 10 + 10 mg and 15 + 15 mg respectively. Always confirm the ratio on the blend specification."),
        ],
        "related": ["glow-klow-peptide-blends", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "cosmetic-peptides-ghk-cu-snap-8-matrixyl",
        "kicker": "Cosmetic peptide reference",
        "title": "Cosmetic Peptides: GHK-Cu, AHK-Cu, Snap-8 and Matrixyl",
        "h1": "Cosmetic peptides: GHK-Cu, AHK-Cu, Snap-8 and Matrixyl",
        "description": "A product encyclopedia note on copper peptides and carrier peptides used in cosmetic formulation research: identity, appearance, pack sizes and documentation.",
        "summary": "GHK-Cu and AHK-Cu are copper peptides with a characteristic blue appearance; Snap-8 and Matrixyl are carrier/expression-line peptides supplied as white to off-white powders. Their formulation and documentation requirements are not interchangeable.",
        "intro": [
            "Cosmetic peptide buyers usually compare two very different groups: copper peptides and carrier or expression-line peptides. The distinction matters for appearance, solubility, compatibility testing and the analytical methods used to confirm identity.",
            "This note summarizes the four cosmetic peptides in the SR Biotek catalogue and the questions a formulator or ingredient buyer should ask before selecting a pack size.",
        ],
        "sections": [
            ("Copper peptides are not white powders", [
                "GHK-Cu (copper tripeptide-1) and AHK-Cu are supplied as lyophilized powders with a blue to blue-green or blue appearance. The colour is part of the material's visual identity, but it is not a purity measurement. Identity and purity are confirmed by the COA, HPLC and MS records.",
                "Formulators should evaluate copper-peptide compatibility with the intended base, pH range, chelators and packaging. The catalogue does not provide a finished formulation or a stability claim for a customer-specific base.",
            ]),
            ("Carrier and expression-line peptides", [
                "Snap-8 (acetyl octapeptide-3) and Matrixyl (palmitoyl pentapeptide-4) are supplied as white to off-white lyophilized powders. They are different molecules with different sequences and molecular weights; the similarity of their appearance does not make them interchangeable.",
                "For cosmetic evaluation, request the identity data for the exact peptide and confirm the recommended laboratory handling. The product page lists the available kit sizes and the relevant CAS number where one is publicly assigned.",
            ]),
            ("Appearance, pack size and documentation", [
                "The catalogue uses 10-vial kits for these cosmetic peptides. GHK-Cu and AHK-Cu are listed at 50 mg and 100 mg; Snap-8 at 10 mg and 100 mg; Matrixyl at 10 mg. A quotation should state the exact SKU and fill weight.",
                "The standard documentation package is a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. If a formulation project requires a additional analytical method or a custom specification, request it explicitly rather than assuming it is part of the standard release.",
            ]),
            ("What to send with an inquiry", [
                "For a cosmetic ingredient inquiry, include the intended application category, the target pH or base system, the pack size, the destination and any documentation requirement. That information helps separate a catalogue quotation from a custom sourcing request.",
            ]),
        ],
        "products": ["ghk-cu", "ahk-cu", "snap-8", "matrixyl"],
        "faqs": [
            ("Why is GHK-Cu blue?", "The blue to blue-green colour is characteristic of the copper-peptide material. Colour is not a substitute for HPLC purity or MS identity data."),
            ("Are Snap-8 and Matrixyl interchangeable?", "No. They are different peptides with different sequences and molecular weights. Select the molecule that matches the intended research or formulation program."),
            ("Do you provide formulation guidance?", "The catalogue is a research-material reference. It does not provide a finished formulation or a stability guarantee for a customer-specific base; formulation evaluation remains the buyer's responsibility."),
            ("Can I request a custom fill?", "Custom fill, labelling and kit assembly can be quoted from modest minimums. State the target fill weight and documentation requirement in the inquiry."),
        ],
        "related": ["specialty-actives-small-molecules", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "nad-plus-nmn-raw-materials",
        "kicker": "NAD+ / NMN reference",
        "title": "NAD+ and NMN Raw Materials: Forms, Assay and Pack Sizes",
        "h1": "NAD+ and NMN raw materials: forms, assay and pack sizes",
        "description": "A product encyclopedia note on NAD+ and NMN raw materials: crystalline forms, g and mg pack sizes, assay, storage and batch documentation.",
        "summary": "NAD+ is listed in milligram vial kits; NMN is listed in gram and kilogram bulk packs. The units are not interchangeable, and the correct pack format depends on the intended laboratory workflow.",
        "intro": [
            "NAD+ and NMN are related but distinct raw materials. The SR Biotek catalogue lists NAD+ as a crystalline / lyophilized powder in 100 mg, 500 mg and 1000 mg vial kits, while NMN is a crystalline powder in 10 g, 50 g, 100 g and 1 kg packs.",
            "This note explains the unit distinction and the documentation a buyer should request for each format.",
        ],
        "sections": [
            ("Read the unit before comparing price", [
                "NAD+ prices are quoted per kit containing ten vials of the selected milligram fill. NMN prices are quoted per gram or kilogram pack. A direct price comparison between a 100 mg NAD+ kit and a 10 g NMN pack is not like-for-like.",
                "The catalogue states the unit on each product page and in the quotation. Confirm whether the requirement is a small vial kit for a study or a bulk powder pack for a larger formulation or analytical program.",
            ]),
            ("Identity and analytical documentation", [
                "NAD+ (β-nicotinamide adenine dinucleotide) and NMN (β-nicotinamide mononucleotide) have different CAS numbers, molecular formulas and molecular weights. The product pages list those identifiers and link to public chemical records.",
                "The release package includes a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. For a bulk NMN pack, confirm the assay method, the water content and the storage recommendation on the COA; for NAD+, confirm the fill weight and the vial configuration.",
            ]),
            ("Storage and handling", [
                "The catalogue recommends -20 °C, desiccated and protected from light for both materials. Equilibrate sealed material to room temperature before opening to reduce condensation, and avoid repeated temperature cycling.",
                "The solid form is shipped at ambient temperature in the standard express configuration described on the Quality & Documentation page. If a study requires a cold-chain or validated shipping condition, request a quotation rather than assuming the default transit condition applies.",
            ]),
        ],
        "products": ["nad-plus", "nmn", "aicar", "5-amino-1mq"],
        "faqs": [
            ("Is NMN sold in a vial?", "The catalogue NMN is a bulk crystalline powder sold in 10 g, 50 g, 100 g and 1 kg packs. NAD+ is the product listed in milligram vial kits."),
            ("What is the difference between NAD+ and NMN?", "They are different molecules with different CAS numbers, formulas and molecular weights. Review the identity table on each product page and select the material that matches the research protocol."),
            ("Can I get a COA for a bulk pack?", "Yes. Request the current lot COA, HPLC chromatogram, MS identity record and SDS for the exact pack size and quantity."),
            ("Do you ship at ambient temperature?", "The standard express configuration is ambient for normal transit. If your protocol requires a cold chain, state that requirement in the inquiry."),
        ],
        "related": ["specialty-actives-small-molecules", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "glow-klow-peptide-blends",
        "kicker": "Blend reference",
        "title": "GLOW and KLOW Peptide Blends: Composition and QC",
        "h1": "GLOW and KLOW peptide blends: composition and QC",
        "description": "A product encyclopedia note on GLOW and KLOW fixed-ratio peptide blends: components, pack sizes, blend documentation and handling.",
        "summary": "GLOW and KLOW are fixed-ratio research blends, not single peptides. GLOW combines GHK-Cu, BPC-157 and TB-500; KLOW adds KPV. The blend ratio and component identity belong in the specification.",
        "intro": [
            "GLOW and KLOW are supplied as lyophilized blend kits. They are intended for laboratory research and formulation evaluation, not for human or veterinary use.",
            "The most important procurement question is not only the total fill weight but the component ratio and the analytical release for the blend.",
        ],
        "sections": [
            ("Composition", [
                "GLOW is listed as a 70 mg blend of GHK-Cu 50 mg, BPC-157 10 mg and TB-500 10 mg. KLOW is listed as an 80 mg blend of GHK-Cu 50 mg, BPC-157 10 mg, TB-500 10 mg and KPV 10 mg. The catalogue presents each as a single SKU with a stated component ratio.",
                "The blue to off-white appearance reflects the copper-peptide component. Appearance is not a replacement for component identity, ratio verification or HPLC/MS release data.",
            ]),
            ("Blend documentation", [
                "A blend COA should identify the lot, the component ratio, the fill weight and the analytical results used for release. Ask for the component-level identity records when the project requires them.",
                "The standard documentation package includes a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. If the blend is intended for a regulated or customer-specific program, discuss the additional method requirements before placing the order.",
            ]),
            ("Handling and pack sizes", [
                "GLOW is listed as a 70 mg kit and KLOW as an 80 mg kit; each kit contains ten vials. Store the sealed material at -20 °C, desiccated and protected from light, and equilibrate to room temperature before opening.",
                "For a custom ratio or a different fill weight, request a separate quotation. Do not assume the catalogue ratio can be changed without a new specification and release plan.",
            ]),
        ],
        "products": ["glow", "klow", "bpc-157-tb-500-blend"],
        "faqs": [
            ("What is the difference between GLOW and KLOW?", "KLOW adds KPV to the GHK-Cu, BPC-157 and TB-500 combination used in GLOW. The total fill weight and component ratio differ."),
            ("Is the blend ratio fixed?", "The catalogue SKUs have stated ratios. A different ratio requires a custom specification and quotation."),
            ("Does the blue colour indicate purity?", "No. The colour is associated with the copper-peptide component. Purity and identity are established by the COA, HPLC and MS records."),
            ("Can I get component-level documents?", "Ask for the component identity records when your project requires them. The standard package includes the blend COA, HPLC, MS and SDS."),
        ],
        "related": ["bpc-157-tb-500-repair-peptides", "cosmetic-peptides-ghk-cu-snap-8-matrixyl"],
    },
    {
        "slug": "bioregulator-peptide-reference",
        "kicker": "Bioregulator reference",
        "title": "Bioregulator Peptides: Identity and Pack Reference",
        "h1": "Bioregulator peptides: identity and pack reference",
        "description": "A product encyclopedia note on the bioregulator peptide family: identity, CAS records, pack sizes and documentation for Epithalon, Pinealon, KPV, Thymalin and related products.",
        "summary": "The bioregulator group is a family of short synthetic peptides supplied as lyophilized powders in 10-vial kits. Each molecule has its own sequence, CAS record and pack configuration; they should not be treated as interchangeable.",
        "intro": [
            "The SR Biotek catalogue includes a large bioregulator peptide group, from Epithalon and Pinealon to Cortagen, Livagen, Crystagen, Testagen, Vesugen, Cardiogen, Cartalax, Pancragen, Prostamax and Thymalin.",
            "This note provides a single identity and pack reference for buyers who need to compare the family before opening individual product pages.",
        ],
        "sections": [
            ("A family, not a single specification", [
                "The products share a lyophilized-powder format and a 10-vial kit configuration, but their sequences, molecular weights and CAS records differ. Some short peptides have no publicly assigned CAS number; the product page states that explicitly rather than inventing one.",
                "For procurement, identify the exact product name and SKU. A request for a generic 'bioregulator peptide' is not sufficient to select a batch or a specification.",
            ]),
            ("Pack sizes and documentation", [
                "Most products in this group are listed at 10 mg or 20 mg per vial, with some 5 mg and 50 mg configurations. The table below lists the catalogue pack sizes; the quotation should repeat the exact SKU.",
                "The standard release package is a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. For products with no public CAS number, the COA and sequence record are especially important for identity confirmation.",
            ]),
            ("LL-37 and the liquid formats", [
                "LL-37 is included in this reference because it is part of the repair/bioregulator catalogue. The 5 mg configuration is a lyophilized powder; the 5 mL and 10 mL configurations are liquid formats. Do not assume the powder and liquid formats share the same handling or shipping requirements.",
            ]),
            ("Research-use boundary", [
                "These are research materials. The catalogue does not provide dosing, medical or veterinary guidance. Buyers should confirm the intended laboratory use and any local import or licensing requirement.",
            ]),
        ],
        "products": ["epithalon", "pinealon", "kpv", "thymosin-alpha-1", "ara-290", "ll-37", "thymalin", "cortagen", "livagen", "crystagen", "testagen", "vesugen", "cardiogen", "cartalax", "pancragen", "prostamax"],
        "faqs": [
            ("Why do some bioregulator peptides have no CAS number?", "A public CAS registry number has not been assigned for some short peptides. The product page states this explicitly; identity should be checked against the sequence and the batch COA."),
            ("Are all bioregulator peptides 20 mg?", "No. Pack sizes vary by product. Refer to the table and the specific product page for the exact kit configuration."),
            ("Is LL-37 a powder or a liquid?", "The 5 mg configuration is a lyophilized powder. The 5 mL and 10 mL configurations are liquid formats and should be handled as such."),
            ("Can I get a sequence for each product?", "Yes. The sequence or composition is listed on the product page and in the technical summary; confirm the lot-specific identity against the COA and MS data."),
        ],
        "related": ["bpc-157-tb-500-repair-peptides", "mitochondrial-longevity-peptides"],
    },
    {
        "slug": "mitochondrial-longevity-peptides",
        "kicker": "Mitochondrial research reference",
        "title": "SS-31, MOTS-c, FOXO4-DRI and Humanin",
        "h1": "SS-31, MOTS-c, FOXO4-DRI and Humanin",
        "description": "A product encyclopedia note on mitochondrial and longevity research peptides: SS-31, MOTS-c, FOXO4-DRI and Humanin, with identity and pack data.",
        "summary": "SS-31, MOTS-c, FOXO4-DRI and Humanin are distinct research peptides used in mitochondrial, metabolic and cellular-senescence research models. They differ in sequence, molecular weight and pack size.",
        "intro": [
            "This group is often grouped under mitochondrial or longevity research, but the molecules have different sequences and research contexts. The catalogue treats them as separate products with separate specifications.",
            "The reference below is for identity, pack selection and documentation, not for efficacy or clinical guidance.",
        ],
        "sections": [
            ("Identity and catalogue position", [
                "SS-31 (elamipretide) is listed in 5 mg, 10 mg and 50 mg kits. MOTS-c is listed in 10 mg, 15 mg, 20 mg and 40 mg kits. FOXO4-DRI is listed in 2 mg and 10 mg kits. Humanin is listed as a 10 mg kit.",
                "Each product page provides the CAS number, molecular formula, molecular weight and sequence. Use those identifiers to compare the molecules rather than relying on a broad research label.",
            ]),
            ("Documentation and handling", [
                "The standard release package is a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. The products are lyophilized powders and should be stored at -20 °C, desiccated and protected from light.",
                "For a laboratory protocol, confirm the fill size, the number of vials and the intended solvent or handling condition. The catalogue does not provide a validated reconstitution protocol for a customer-specific study.",
            ]),
            ("What this note does not claim", [
                "The existence of a research peptide in the catalogue is not a claim that it treats, prevents or diagnoses any disease. The product pages use research-use language and should be read within that boundary.",
            ]),
        ],
        "products": ["ss-31", "mots-c", "foxo4-dri", "humanin"],
        "faqs": [
            ("Are these peptides interchangeable?", "No. They have different sequences, molecular weights and catalogue specifications."),
            ("What documentation is supplied?", "A lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS are the standard release documents."),
            ("What is the storage recommendation?", "The catalogue recommends -20 °C, desiccated and protected from light for the lyophilized powders."),
            ("Can I request a different pack size?", "Custom fill and pack configurations can be quoted from modest minimums; state the target fill and documentation requirement."),
        ],
        "related": ["bioregulator-peptide-reference", "peptide-coa-hplc-ms-reference"],
    },
    {
        "slug": "specialty-actives-small-molecules",
        "kicker": "Specialty actives reference",
        "title": "Specialty Actives and Small Molecules: Forms and Handling",
        "h1": "Specialty actives and small molecules: forms and handling",
        "description": "A product encyclopedia note on glutathione, AICAR, 5-Amino-1MQ, TMG, ergothioneine, R-lipoic acid, curcumin, CoQ10 and CBD: forms, solubility and documentation.",
        "summary": "The specialty actives group spans crystalline powders, fine powders and bulk pack formats. Appearance, solubility and pack unit differ by product, so a single handling instruction does not apply across the group.",
        "intro": [
            "This reference covers the non-peptide specialty actives in the SR Biotek catalogue: glutathione, AICAR, 5-Amino-1MQ, TMG, ergothioneine, R-lipoic acid, curcumin, CoQ10 and CBD.",
            "The products are supplied as crystalline or fine powders, with different colours and bulk units. Buyers should read the product-specific page before comparing price or pack size.",
        ],
        "sections": [
            ("Forms and appearance", [
                "Glutathione, AICAR, TMG, ergothioneine and CBD are listed as white to off-white crystalline powders. 5-Amino-1MQ is yellow to orange, R-lipoic acid is pale yellow, curcumin is orange-yellow and CoQ10 is yellow to orange.",
                "Appearance is a visual descriptor, not a purity grade. The COA and HPLC data are the release records for identity and purity.",
            ]),
            ("Pack units are not uniform", [
                "Glutathione and AICAR are listed in milligram vial kits. TMG, ergothioneine, R-lipoic acid, curcumin, CoQ10 and CBD are listed in gram or kilogram bulk packs. Confirm whether the requirement is a vial kit or a bulk pack before comparing quotations.",
                "CBD is supplied for laboratory research only and is subject to jurisdiction-specific restrictions. Buyers must confirm import, licensing and research-use requirements before ordering.",
            ]),
            ("Solubility and handling", [
                "Solubility differs across the group. Curcumin, CoQ10 and CBD are not freely water-soluble; glutathione and AICAR have different solution behaviour again. The catalogue does not provide a universal reconstitution protocol. Confirm the intended solvent and handling conditions for the specific material.",
                "Store sealed powders at -20 °C, desiccated and protected from light unless the product page states otherwise. Equilibrate to room temperature before opening.",
            ]),
        ],
        "products": ["glutathione", "aicar", "5-amino-1mq", "tmg", "ergothioneine", "r-lipoic-acid", "curcumin", "coq10", "cbd"],
        "faqs": [
            ("Why are some products sold in grams and others in milligrams?", "The catalogue uses the pack format that fits the material and its typical research use. Vial kits are milligram-based; bulk actives are gram or kilogram packs."),
            ("Is appearance a purity grade?", "No. Appearance is a visual description. Purity is reported by the COA and HPLC method for the lot."),
            ("Is CBD restricted in my country?", "CBD is regulated differently in every jurisdiction. SR Biotek supplies it for laboratory research only; buyers must confirm import, licensing and research-use requirements."),
            ("Can I get a COA for a bulk pack?", "Yes. Request the current lot COA, HPLC chromatogram, MS identity record and SDS for the exact pack size."),
        ],
        "related": ["nad-plus-nmn-raw-materials", "lyophilized-peptide-storage-shipping"],
    },
    {
        "slug": "peptide-coa-hplc-ms-reference",
        "kicker": "Analytical reference",
        "title": "Peptide COA, HPLC and MS: A Buyer's Reference",
        "h1": "Peptide COA, HPLC and MS: a buyer's reference",
        "description": "A technical reference on reading a peptide COA, HPLC chromatogram and ESI-MS identity record, and what to request from a supplier.",
        "summary": "A peptide COA is a lot-specific release record. It should identify the lot, the specification, the analytical method, the measured purity and the identity result. A catalogue purity figure alone is not a batch result.",
        "intro": [
            "Buyers often compare peptide suppliers on a single purity number. That number is only meaningful when the method, the lot and the identity record are visible.",
            "This note explains the documents SR Biotek describes in its Quality & Documentation page and the questions a buyer can ask before accepting a batch.",
        ],
        "sections": [
            ("What a COA should contain", [
                "A useful COA identifies the product, the lot number, the fill weight, the specification, the analytical method, the measured result and the release date. For a peptide, the identity record should be consistent with the stated sequence and molecular weight.",
                "The COA is not a certificate of safety, efficacy or regulatory approval. It is a batch release document. Read it together with the SDS and the product specification.",
            ]),
            ("HPLC and MS are different questions", [
                "HPLC reports a separation-based purity or content result. ESI-MS reports a mass-to-charge pattern consistent with the expected molecular ion. A high HPLC area percentage does not by itself prove identity, and an MS identity match does not by itself establish purity.",
                "Ask for the chromatogram and the mass spectrum, not only the summary number. The method, wavelength, integration parameters and observed ion should be readable.",
            ]),
            ("What to request before ordering", [
                "Request the current lot COA, HPLC chromatogram, MS identity record and SDS for the exact product and pack size. If the material is a blend, request the component ratio and the blend release record.",
                "For a regulated or customer-specific program, discuss additional methods, third-party testing or a custom specification before the order is placed. Do not assume a catalogue release package meets a regulatory requirement.",
            ]),
        ],
        "products": ["bpc-157", "nad-plus", "nmn", "ghk-cu"],
        "faqs": [
            ("Is a catalogue purity figure a batch result?", "No. The catalogue figure is a specification target. The lot-specific COA reports the measured result for that batch."),
            ("What is the difference between HPLC purity and peptide content?", "HPLC purity is a separation-based area or content result. Net peptide content is a different measurement and should be stated explicitly if it is required."),
            ("Do you provide third-party testing?", "Third-party testing can be discussed as a project requirement. The standard catalogue release package is described on the Quality & Documentation page."),
            ("Can I see a sample COA before ordering?", "Request the current lot COA and chromatogram for the product and pack size. Availability depends on the batch and the documentation scope."),
        ],
        "related": ["bpc-157-tb-500-repair-peptides", "lyophilized-peptide-storage-shipping"],
    },
    {
        "slug": "lyophilized-peptide-storage-shipping",
        "kicker": "Handling reference",
        "title": "Lyophilized Peptide Storage, Shipping and Handling",
        "h1": "Lyophilized peptide storage, shipping and handling",
        "description": "A technical reference on storage, ambient shipping, moisture control and handling of lyophilized research peptides.",
        "summary": "Lyophilized peptides are shipped as sealed solids. The practical risks are moisture, heat and repeated temperature cycling, not the absence of a cold chain during normal express transit.",
        "intro": [
            "Most SR Biotek peptides are supplied as lyophilized powders in sealed vials. The catalogue's standard shipping configuration is ambient express, not refrigerated.",
            "This note explains the handling logic behind that configuration so buyers can decide whether a study needs a different shipping or storage arrangement.",
        ],
        "sections": [
            ("Storage before opening", [
                "The catalogue recommends -20 °C, desiccated and protected from light for the lyophilized powders. Keep the vial sealed until it has equilibrated to room temperature; opening a cold vial immediately can draw moisture onto the solid.",
                "Avoid repeated temperature cycling. A working aliquot plan is usually better than warming and cooling the entire stock repeatedly.",
            ]),
            ("Ambient shipping and the cold-chain question", [
                "The standard express configuration is ambient for normal 3–7 day transit. Because the material is a lyophilized solid in a sealed vial, the absence of ice packs is not automatically a stability failure. If a protocol requires a validated cold chain, state that requirement before the quotation.",
                "The SDS and the batch handling guidance should travel with the shipment. The receiver should inspect the vial seal and the packaging on arrival and record any damage before opening.",
            ]),
            ("Reconstitution and laboratory handling", [
                "The catalogue does not provide a universal reconstitution protocol. The appropriate solvent, concentration and handling depend on the peptide and the study. Use laboratory procedures appropriate to the material and confirm compatibility before preparing solutions.",
                "For products supplied as solutions rather than lyophilized powders, the storage and shipping requirements may differ. Check the exact product page and pack configuration.",
            ]),
        ],
        "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
        "faqs": [
            ("Why is the standard shipment ambient?", "The catalogue materials are sealed lyophilized solids. The standard express configuration is ambient for normal transit; a validated cold chain can be quoted as a project requirement."),
            ("Should I open the vial immediately on arrival?", "Let the sealed vial equilibrate to room temperature first, then open it in a dry environment to reduce condensation."),
            ("Do you provide a reconstitution protocol?", "The catalogue does not provide a universal protocol. The appropriate solvent and concentration depend on the material and the study."),
            ("What if a shipment arrives damaged?", "Record the condition and contact SR Biotek with the order and lot details so the shipment and replacement options can be reviewed."),
        ],
        "related": ["peptide-coa-hplc-ms-reference", "specialty-actives-small-molecules"],
    },
]

NOTES.extend(EXTRA_NOTES)
REWRITES = {**BATCH1, **BATCH2, **P1, **B1, **B2, **B2_SPECIALTY, **B2_REST, **B3}
NOTES = [REWRITES.get(n["slug"], n) for n in NOTES]
NOTE_BY_SLUG = {n["slug"]: n for n in NOTES}
NOTE_ORDER = [n["slug"] for n in NOTES]

SEO_TITLES = {
    "bpc-157-tb-500-repair-peptides": "BPC-157, TB-500 and Repair Peptides | SR Biotek",
    "cosmetic-peptides-ghk-cu-snap-8-matrixyl": "Cosmetic Peptides: GHK-Cu, Snap-8, Matrixyl | SR Biotek",
    "nad-plus-nmn-raw-materials": "NAD+ & NMN Raw Materials: Forms & Packs | SR Biotek",
    "glow-klow-peptide-blends": "GLOW and KLOW Peptide Blends | SR Biotek",
    "bioregulator-peptide-reference": "Bioregulator Peptides: Identity & Packs | SR Biotek",
    "mitochondrial-longevity-peptides": "SS-31, MOTS-c, FOXO4-DRI, Humanin | SR Biotek",
    "specialty-actives-small-molecules": "Specialty Actives: Forms & Handling | SR Biotek",
    "peptide-coa-hplc-ms-reference": "Peptide COA, HPLC and MS Reference | SR Biotek",
    "lyophilized-peptide-storage-shipping": "Lyophilized Peptide Storage & Shipping | SR Biotek",
    "verify-research-peptide-supplier": "Verify a Research Peptide Supplier | SR Biotek",
    "peptide-rfq-template": "Peptide RFQ Template | SR Biotek",
    "compare-peptide-quotes": "Compare Peptide Quotes | SR Biotek",
    "peptide-supplier-audit-checklist": "Peptide Supplier Audit Checklist | SR Biotek",
    "research-use-only-compliance": "Research-Use-Only Compliance | SR Biotek",
    "custom-peptide-fill-finish": "Custom Peptide Fill/Finish | SR Biotek",
    "peptide-oem-odm-qualification": "Qualify a Peptide OEM/ODM Partner | SR Biotek",
    "import-documentation-research-peptides": "Import Documentation for Peptides | SR Biotek",
    "hplc-purity-vs-peptide-content": "HPLC Purity vs Peptide Content | SR Biotek",
    "read-peptide-hplc-chromatogram": "How to Read a Peptide HPLC Chromatogram | SR Biotek",
    "read-esi-ms-peptide-spectrum": "How to Read an ESI-MS Peptide Spectrum | SR Biotek",
    "peptide-coa-red-flags": "Peptide COA Red Flags | SR Biotek",
    "peptide-water-content": "Water Content in Lyophilized Peptides | SR Biotek",
    "peptide-appearance-color": "Peptide Appearance and Colour | SR Biotek",
    "peptide-batch-traceability": "Peptide Batch Traceability | SR Biotek",
    "peptide-third-party-testing": "Third-Party Testing for Peptides | SR Biotek",
    "bpc-157-specification": "BPC-157 Specification | SR Biotek",
    "ghk-cu-cosmetic-formulation": "GHK-Cu Cosmetic Formulation | SR Biotek",
    "snap-8-matrixyl-formulation": "Snap-8 and Matrixyl Formulation | SR Biotek",
    "nad-plus-nmn-bulk-selection": "NAD+ vs NMN Bulk Selection | SR Biotek",
    "epithalon-pinealon-reference": "Epithalon and Pinealon Reference | SR Biotek",
    "ll-37-liquid-vs-powder": "LL-37 Liquid vs Powder | SR Biotek",
    "mots-c-ss-31-mitochondrial": "MOTS-c and SS-31 Reference | SR Biotek",
    "kpv-thymosin-alpha-1-ara-290": "KPV, Thymosin Alpha-1 and ARA-290 | SR Biotek",
    "glutathione-aicar-5-amino-1mq": "Glutathione, AICAR and 5-Amino-1MQ | SR Biotek",
    "cbd-isolate-jurisdiction": "CBD Isolate: Handling and Jurisdiction | SR Biotek",
    "cosmetic-peptide-stability": "Cosmetic Peptide Stability | SR Biotek",
    "peptide-solubility-reconstitution": "Peptide Solubility and Reconstitution | SR Biotek",
    "bulk-powder-packaging": "Bulk Powder Packaging | SR Biotek",
    "peptide-sequence-nomenclature": "Peptide Sequence and Nomenclature | SR Biotek",
}

CORNERSTONE = [
    ("verify-research-peptide-supplier", "Supplier verification", "A 12-point checklist for qualifying a research peptide supplier."),
    ("peptide-coa-hplc-ms-reference", "COA interpretation", "How to read a lot-specific COA, HPLC record and MS identity data."),
    ("hplc-purity-vs-peptide-content", "HPLC vs content", "Why HPLC area purity and peptide content answer different questions."),
    ("lyophilized-peptide-storage-shipping", "Storage & shipping", "Moisture, ambient transit and the cold-chain question for lyophilized peptides."),
    ("peptide-oem-odm-qualification", "OEM/ODM qualification", "A buyer framework for capability, quality systems, IP and project control."),
]


def note_path(slug):
    return "/researchnotes/" + slug


def product_table(slugs):
    rows = []
    for slug in slugs:
        p = BY_SLUG[slug]
        packs = " / ".join(v["label"].replace(" × 10 vials", "") for v in p["variants"])
        cas = p["cas"] if not p["cas"].startswith("Not ") else "Not publicly assigned"
        rows.append(
            "<tr><td><a href=\"%s\">%s</a></td><td class=\"mono\">%s</td><td class=\"mono\">%s</td><td>%s</td><td>%s</td></tr>"
            % (p["path"], e(p["name"]), e(cas), e(p["mw"]), e(p["form"]), e(packs))
        )
    return """<div class="table-wrap note-table-wrap"><table class="data-table note-table">
<thead><tr><th>Product</th><th>CAS</th><th>Molecular weight</th><th>Form</th><th>Catalogue packs</th></tr></thead>
<tbody>%s</tbody></table></div>""" % "".join(rows)


def source_list(slugs):
    items = []
    for slug in slugs[:4]:
        p = BY_SLUG[slug]
        pubchem = "https://pubchem.ncbi.nlm.nih.gov/#query=" + quote(p["name"])
        cas_url = "https://commonchemistry.cas.org/results?q=" + quote(p["cas"] if not p["cas"].startswith("Not ") else p["full_name"])
        scholar = "https://scholar.google.com/scholar?q=%22" + quote(p["full_name"]) + "%22"
        items.append(
            '<li><strong>%s</strong> — <a href="%s" target="_blank" rel="noopener">PubChem</a> · '
            '<a href="%s" target="_blank" rel="noopener">CAS Common Chemistry</a> · '
            '<a href="%s" target="_blank" rel="noopener">Google Scholar</a></li>'
            % (e(p["name"]), e(pubchem), e(cas_url), e(scholar))
        )
    return '<ul class="source-list">%s</ul>' % "".join(items)


def note_card(n):
    product_count = len(n["products"])
    return f'''<article class="note-card">
  <div class="note-kicker">{e(n["kicker"])}</div>
  <h3><a href="{note_path(n["slug"])}">{e(n["title"])}</a></h3>
  <p>{e(n["description"])}</p>
  <div class="note-meta"><span>{product_count} products</span><span>{e(NOTE_DATE)}</span><a href="{note_path(n["slug"])}">Read note {icon("arrow", "arrow")}</a></div>
</article>'''


def hub_body():
    cards = "".join(note_card(n) for n in NOTES)
    product_total = len({s for n in NOTES for s in n["products"]})
    corner_cards = "".join(
        '<a class="cornerstone-card" href="%s"><span>Cornerstone</span><h3>%s</h3><p>%s</p><b>Read guide %s</b></a>'
        % (note_path(slug), e(label), e(desc), icon("arrow", "arrow"))
        for slug, label, desc in CORNERSTONE
    )
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Research Notes", None)])}
    <div class="eyebrow">Product encyclopedia</div>
    <h1>Research Notes</h1>
    <p>Product-family references for buyers who need identity, pack, documentation and handling context before they request a quote. These notes link to the individual catalogue pages and to public chemical records.</p>
    <div class="note-stats"><span><b>{len(NOTES)}</b> reference notes</span><span><b>{product_total}</b> products covered</span><span><b>3</b> knowledge tracks</span></div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Cornerstone guides</div>
      <h2 class="section-title">Five guides to read before the first purchase order.</h2>
      <p class="section-sub">Start with supplier verification, COA interpretation, the HPLC-vs-content distinction, storage and shipping, and OEM/ODM qualification.</p>
    </div>
    <div class="cornerstone-grid">{corner_cards}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Start with the product family</div>
      <h2 class="section-title">Reference notes, not sales slogans.</h2>
      <p class="section-sub">Each note is written for laboratory buyers, formulators and procurement teams. It separates catalogue facts from research-use boundaries and points to the documents that can be requested for a batch.</p>
    </div>
    <div class="note-grid">{cards}</div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap split">
    <div class="split-copy">
      <div class="section-head">
        <div class="eyebrow">How to use this library</div>
        <h2 class="section-title">Read the identity, then ask for the batch record.</h2>
      </div>
      <div class="prose">
        <p>Use a note to compare the molecules, pack units and handling requirements. Use the linked product page for the full specification. For a live quotation, send the product, pack size, quantity and destination.</p>
        <p>If you need a COA, HPLC chromatogram, MS identity record or SDS, request the exact lot and pack configuration. The standard release package is described on the <a href="/quality">Quality &amp; Documentation</a> page.</p>
      </div>
      <div class="product-actions"><a class="btn btn-dark" href="/products/">Browse the catalogue {icon("arrow", "arrow")}</a><a class="btn btn-ghost" href="/contact">Ask a documentation question</a></div>
    </div>
    <div class="split-media"><div class="note-principles">
      <div><b>01</b><span>Start with CAS, sequence and molecular weight.</span></div>
      <div><b>02</b><span>Confirm the pack unit: vial kit or bulk pack.</span></div>
      <div><b>03</b><span>Request the lot-specific document, not a generic claim.</span></div>
      <div><b>04</b><span>Keep the research-use boundary explicit.</span></div>
    </div></div>
  </div>
</section>

{cta_band("Need a product-specific answer?", "Send the molecule, pack size and destination. SR Biotek will reply with the quotation and the current batch documentation available for review.")}
'''


def note_body(n):
    def para(text):
        return text if n.get("rich") else e(text)

    section_parts = []
    toc_parts = []
    for i, item in enumerate(n["sections"]):
        h, paras = item[0], item[1]
        table = item[2] if len(item) > 2 else ""
        body = "".join("<p>%s</p>" % para(p) for p in paras)
        if table:
            body += '<div class="table-wrap">%s</div>' % table
        section_parts.append('<h2 id="s-%d">%s</h2>%s' % (i + 1, e(h), body))
        toc_parts.append('<li><a href="#s-%d">%s</a></li>' % (i + 1, e(h)))
    sections = "".join(section_parts)
    toc = "".join(toc_parts)
    products = n["products"]
    faqs = n["faqs"]
    related = "".join(
        '<li><a href="%s">%s</a></li>' % (note_path(s), e(NOTE_BY_SLUG[s]["title"]))
        for s in n["related"] if s in NOTE_BY_SLUG
    )
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Research Notes", "/researchnotes"), (n["title"], None)])}
    <div class="eyebrow">{e(n["kicker"])}</div>
    <h1>{e(n["h1"])}</h1>
    <p>{e(n["description"])}</p>
    <div class="article-meta"><span>SR Biotek Research Desk</span><span>Technical review: Abel Huang, QC Manager</span><span>Updated {NOTE_DATE}</span><span>{len(products)} product references</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap article-layout">
    <article class="article-body">
      <p class="note-summary" id="note-summary">{e(n["summary"])}</p>
      {sections}
      <h2>Product identity and pack reference</h2>
      {product_table(products)}
      <p class="small muted">Pack labels are catalogue descriptions; confirm the SKU, fill and lot COA in the quotation.</p>
      <h2>Identity sources</h2>
      <p>Public identity and literature links; they do not replace the lot COA, MS record or supplier specification.</p>
      {source_list(products)}
      <h2>Questions buyers ask</h2>
      {faq_block(faqs, heading="Reference FAQ", eyebrow="Product encyclopedia", intro="Short answers to the questions that come up before a documentation request.")}
    </article>
    <aside class="article-aside">
      <div class="aside-card">
        <div class="eyebrow">In this note</div>
        <ol class="toc-list">{toc}</ol>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Products in this note</div>
        <ul class="aside-links">{"".join('<li><a href="%s">%s</a></li>' % (BY_SLUG[s]["path"], e(BY_SLUG[s]["name"])) for s in products)}</ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Related notes</div>
        <ul class="aside-links">{related}</ul>
      </div>
      <div class="aside-card aside-cta">
        <strong>Need the batch record?</strong>
        <p>Send the product, pack size and destination.</p>
        <a class="btn btn-primary btn-sm" href="/contact">Ask for documentation {icon("arrow", "arrow")}</a>
      </div>
    </aside>
  </div>
</section>

{cta_band("Use the product page for the full specification.", "Request the current lot documents and a written quote for the exact SKU.")}
'''


def hub_schema():
    return [
        {
            "@type": "CollectionPage",
            "@id": SITE + "/researchnotes#webpage",
            "url": SITE + "/researchnotes",
            "name": "Research Notes — SR Biotek Product Encyclopedia",
            "description": "Product-family reference notes covering identity, pack sizes, documentation and handling for the SR Biotek catalogue.",
            "datePublished": NOTE_DATE,
            "dateModified": NOTE_DATE,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": {
                "@type": "ItemList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1,
                     "url": SITE + note_path(n["slug"]), "name": n["title"]}
                    for i, n in enumerate(NOTES)
                ],
            },
            "inLanguage": "en",
        },
        breadcrumb_schema([("Home", "/"), ("Research Notes", "/researchnotes")]),
    ]


def note_schema(n):
    url = SITE + note_path(n["slug"])
    return [
        {
            "@type": "TechArticle",
            "@id": url + "#article",
            "headline": n["title"],
            "description": n["description"],
            "datePublished": NOTE_DATE,
            "dateModified": NOTE_DATE,
            "author": {"@type": "Organization", "name": "SR Biotek Research Desk", "url": SITE + "/about"},
            "reviewedBy": {
                "@type": "Person",
                "@id": SITE + "/about/team/abel-huang#person",
                "name": "Abel Huang",
                "jobTitle": "QC Manager",
                "url": SITE + "/about/team/abel-huang",
            },
            "publisher": {"@id": SITE + "/#organization"},
            "mainEntityOfPage": {"@id": url},
            "isPartOf": {"@id": SITE + "/#website"},
            "about": [
                {"@type": "Product", "name": BY_SLUG[s]["full_name"], "url": SITE + BY_SLUG[s]["path"],
                 "sku": BY_SLUG[s]["variants"][0]["sku"]}
                for s in n["products"]
            ],
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#note-summary"]},
            "inLanguage": "en",
        },
        faq_schema(n["faqs"], url + "#faq"),
        breadcrumb_schema([("Home", "/"), ("Research Notes", "/researchnotes"), (n["title"], note_path(n["slug"]))]),
    ]

# B4 extensions
from notes_b4_verify_extra import EXTRA as B4_VERIFY_EXTRA
from notes_b4_rfq_extra import EXTRA as B4_RFQ_EXTRA
from notes_b4_quotes_extra import EXTRA as B4_QUOTES_EXTRA
from notes_b4_audit_extra import EXTRA as B4_AUDIT_EXTRA
for _extra in (B4_VERIFY_EXTRA, B4_RFQ_EXTRA, B4_QUOTES_EXTRA, B4_AUDIT_EXTRA):
    for _slug, _sections in _extra.items():
        BATCH1[_slug]["sections"].extend(_sections)

from notes_b4_ruo_extra import EXTRA as B4_RUO_EXTRA
for _slug, _sections in B4_RUO_EXTRA.items():
    BATCH1[_slug]["sections"].extend(_sections)

# B5 extensions
from notes_b5_fill_extra import EXTRA as B5_FILL_EXTRA
from notes_b5_oem_extra import EXTRA as B5_OEM_EXTRA
from notes_b5_import_extra import EXTRA as B5_IMPORT_EXTRA
from notes_b5_content_extra import EXTRA as B5_CONTENT_EXTRA
from notes_b5_chrom_extra import EXTRA as B5_CHROM_EXTRA
for _extra in (B5_FILL_EXTRA, B5_OEM_EXTRA, B5_IMPORT_EXTRA, B5_CONTENT_EXTRA, B5_CHROM_EXTRA):
    for _slug, _sections in _extra.items():
        BATCH2[_slug]["sections"].extend(_sections)

# B6 extensions
from notes_b6_ms_extra import EXTRA as B6_MS_EXTRA
from notes_b6_coa_extra import EXTRA as B6_COA_EXTRA
from notes_b6_water_extra import EXTRA as B6_WATER_EXTRA
from notes_b6_color_extra import EXTRA as B6_COLOR_EXTRA
from notes_b6_trace_extra import EXTRA as B6_TRACE_EXTRA
for _extra in (B6_MS_EXTRA, B6_COA_EXTRA, B6_WATER_EXTRA, B6_COLOR_EXTRA, B6_TRACE_EXTRA):
    for _slug, _sections in _extra.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)

# B7 extensions
from notes_b7_third_a import EXTRA as B7_THIRD_A
from notes_b7_third_b import EXTRA as B7_THIRD_B
from notes_b7_ghk_a import EXTRA as B7_GHK_A
from notes_b7_ghk_b import EXTRA as B7_GHK_B
from notes_b7_snap_a import EXTRA as B7_SNAP_A
from notes_b7_snap_b import EXTRA as B7_SNAP_B
from notes_b7_nad_a import EXTRA as B7_NAD_A
from notes_b7_nad_b import EXTRA as B7_NAD_B
from notes_b7_cbd_a import EXTRA as B7_CBD_A
from notes_b7_cbd_b import EXTRA as B7_CBD_B
for _extra in (B7_THIRD_A, B7_THIRD_B, B7_GHK_A, B7_GHK_B, B7_SNAP_A, B7_SNAP_B, B7_NAD_A, B7_NAD_B, B7_CBD_A, B7_CBD_B):
    for _slug, _sections in _extra.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)

# B8 extensions
from notes_b8_stability_extra import EXTRA as B8_STABILITY_EXTRA
from notes_b8_solubility_extra import EXTRA as B8_SOLUBILITY_EXTRA
from notes_b8_packaging_extra import EXTRA as B8_PACKAGING_EXTRA
from notes_b8_sequence_extra import EXTRA as B8_SEQUENCE_EXTRA
for _extra in (B8_STABILITY_EXTRA, B8_SOLUBILITY_EXTRA, B8_PACKAGING_EXTRA, B8_SEQUENCE_EXTRA):
    for _slug, _sections in _extra.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
