# -*- coding: utf-8 -*-
"""B3: paired and single-product research notes."""

B3 = {}

B3["epithalon-pinealon-reference"] = {
    "slug": "epithalon-pinealon-reference",
    "kicker": "Paired peptide reference",
    "title": "Epithalon and Pinealon: Identity, Analytical Control and Evidence Boundaries",
    "h1": "Epithalon and Pinealon: a paired technical reference",
    "description": "A technical comparison of Epithalon (AEDG) and Pinealon (EDR): sequences, CAS, molecular weights, analytical control, evidence limits and sourcing.",
    "summary": "Epithalon and Pinealon are short peptides with different sequences and research contexts. This paired reference separates their identity, analysis and evidence from the broader bioregulator narrative.",
    "rich": True,
    "intro": [
        "Epithalon and Pinealon are often listed together because both are short peptides associated with the bioregulator research tradition. They are not the same molecule. Epithalon is the tetrapeptide AEDG; Pinealon is the tripeptide EDR. Their masses, charges and analytical behaviour differ, and a certificate written for one cannot release the other.",
        "This paired reference focuses on the two molecules rather than the whole family. It covers identity, analytical control, evidence boundaries, storage and sourcing. It does not provide dosing or a clinical claim.",
    ],
    "sections": [
        ("Identity: AEDG versus EDR", [
            "Epithalon is listed as Ala-Glu-Asp-Gly (AEDG), CAS 307297-39-8, formula C14H22N4O9 and a molecular weight of 390.35 Da. It contains an acidic AED core with a C-terminal glycine. The sequence is short enough to define completely, but the terminal residues matter for mass and retention.",
            "Pinealon is listed as Glu-Asp-Arg (EDR), CAS 175175-23-2, formula C15H26N6O8 and a molecular weight of 418.40 Da. It contains an arginine residue, which adds a basic side chain and changes the charge profile relative to the acidic AEDG peptide. The two molecules should not be described as interchangeable.",
            "The catalogue names and casings vary: Epithalon is also written Epitalon; Pinealon may appear as EDR. The buyer should record the sequence alongside the trade name. A name-only certificate is weak evidence when the market uses several spellings.",
        ], """<table class="data-table">
<thead><tr><th>Identifier</th><th>Epithalon</th><th>Pinealon</th><th>Buyer implication</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>AEDG</td><td>EDR</td><td>Different identity</td></tr>
<tr><td>CAS</td><td>307297-39-8</td><td>175175-23-2</td><td>Registry reference</td></tr>
<tr><td>Formula</td><td>C14H22N4O9</td><td>C15H26N6O8</td><td>Different mass</td></tr>
<tr><td>MW</td><td>390.35 Da</td><td>418.40 Da</td><td>Different MS assignment</td></tr>
</tbody></table>"""),
        ("Sequence motifs and charge", [
            "AEDG contains three acidic residues and a C-terminal glycine. At neutral pH, the acidic side chains dominate the charge, but the sequence is short enough that the terminal groups also matter. The glycine terminus is small and flexible; it does not add a large hydrophobic group.",
            "EDR contains glutamic acid, aspartic acid and arginine. The arginine side chain is basic and can form ionic interactions, which changes the peptide's retention on ion-exchange or mixed-mode media and can affect its solubility in different buffers. A method developed for AEDG may not resolve EDR.",
            "The two peptides are both polar and may elute early on a generic reverse-phase method. A method should be developed for the specific sequence, with a suitable column and mobile phase. A retention time from one peptide is not a method for the other.",
        ], """<table class="data-table">
<thead><tr><th>Peptide</th><th>Motif</th><th>Charge tendency</th><th>Analytical note</th></tr></thead>
<tbody>
<tr><td>Epithalon</td><td>AEDG</td><td>Acidic</td><td>Polar; low RP retention possible</td></tr>
<tr><td>Pinealon</td><td>EDR</td><td>Mixed (Arg basic)</td><td>Ionic interactions; different retention</td></tr>
</tbody></table>"""),
        ("Analytical control and identity", [
            "For each peptide, identity should be established by the sequence and the mass. HPLC is a separation method; a single peak does not prove the sequence. ESI-MS should show the expected molecular ion and the charge states used for assignment. For a short peptide, the mass alone may not distinguish sequence isomers if the composition is the same, so the sequence record matters.",
            "Purity by HPLC area is a relative measure. It does not include water, counter-ion or non-UV-absorbing material. A 99% area result can correspond to a lower net peptide content. The COA should state the water result and the assay basis if the buyer needs a molar amount.",
            "The counter-ion should be stated. An acetate salt and a trifluoroacetate salt have different masses and different chromatographic behaviour. A certificate that reports a molecular weight without the form may be ambiguous.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>Epithalon</th><th>Pinealon</th><th>What it proves</th></tr></thead>
<tbody>
<tr><td>HPLC</td><td>Area purity</td><td>Area purity</td><td>Relative purity</td></tr>
<tr><td>ESI-MS</td><td>390.35 Da expected</td><td>418.40 Da expected</td><td>Mass identity</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Karl Fischer</td><td>Moisture</td></tr>
<tr><td>Counter-ion</td><td>Acetate/other</td><td>Acetate/other</td><td>Salt form</td></tr>
</tbody></table>"""),
        ("Evidence boundaries", [
            "Epithalon has been studied in preclinical and some small clinical research contexts, often with telomere-related or aging endpoints. The literature is not a regulatory approval, and the studies differ in preparation, dose and endpoint. A catalogue should not present a telomerase or lifespan claim as established.",
            "Pinealon has a smaller literature, mostly preclinical, with research themes in neuroprotection and cellular aging. The evidence base is not interchangeable with Epithalon's. A buyer should not assume that a study of one peptide applies to the other.",
            "For both, the correct description is model-specific and endpoint-specific. A cell or animal result is not a human outcome. The product page can state the research area; it should not promise a clinical benefit.",
        ], """<table class="data-table">
<thead><tr><th>Level</th><th>Epithalon</th><th>Pinealon</th><th>Boundary</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Reported</td><td>Reported</td><td>Cell model only</td></tr>
<tr><td>Animal</td><td>Reported</td><td>Limited</td><td>Model-specific</td></tr>
<tr><td>Human</td><td>Limited/small</td><td>Limited</td><td>Not approval</td></tr>
<tr><td>Clinical claim</td><td>Not established</td><td>Not established</td><td>Do not claim</td></tr>
</tbody></table>"""),
        ("Storage, handling and pack", [
            "Both are supplied as lyophilized powders in small vial kits. The general storage recommendation is -20 °C, desiccated and protected from light. The buyer should confirm the product-specific storage statement and the shelf life rather than relying on a generic family table.",
            "For solution work, record the solvent, pH, concentration and filtration. A clear solution at t=0 is not evidence of stability. The short peptide may adsorb to surfaces at low concentration; a recovery check in the actual container is useful.",
            "The pack comparison should use the fill and the number of vials. A 10 mg kit and a 20 mg kit are different units. A low kit price with a smaller fill is not a better price per milligram.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Epithalon</th><th>Pinealon</th></tr></thead>
<tbody>
<tr><td>Form</td><td>Lyophilized powder</td><td>Lyophilized powder</td></tr>
<tr><td>Storage</td><td>-20 °C, dry, dark</td><td>-20 °C, dry, dark</td></tr>
<tr><td>Pack</td><td>Vial kit; confirm fill</td><td>Vial kit; confirm fill</td></tr>
<tr><td>Use</td><td>Research only</td><td>Research only</td></tr>
</tbody></table>"""),
        ("A buyer review", [
            "Start with the sequence and the CAS. Confirm that the certificate names AEDG for Epithalon and EDR for Pinealon. Check the mass and the observed MS. Check the water and counter-ion. Check the fill and the label.",
            "If the certificate uses only the trade name, ask for the sequence-specific record. If the mass is missing, the identity is not auditable. If the pack does not match the quotation, hold the material.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence/CAS</td><td>Matches product</td></tr>
<tr><td>Mass</td><td>MS assignment</td><td>Expected mass observed</td></tr>
<tr><td>Purity</td><td>HPLC/chromatogram</td><td>Method and area</td></tr>
<tr><td>Pack</td><td>Fill/label</td><td>Matches quote</td></tr>
</tbody></table>"""),
    ],
    "products": ["epithalon", "pinealon"],
    "faqs": [
        ("Are Epithalon and Pinealon the same peptide?", "No. Epithalon is AEDG; Pinealon is EDR. They have different sequences, CAS records and masses."),
        ("What is the Epithalon sequence?", "Ala-Glu-Asp-Gly (AEDG), CAS 307297-39-8, MW 390.35 Da."),
        ("What is the Pinealon sequence?", "Glu-Asp-Arg (EDR), CAS 175175-23-2, MW 418.40 Da."),
        ("Does HPLC purity prove identity?", "No. HPLC is a separation method; MS or another identity method is required."),
        ("Are these approved medicines?", "No. They are research materials, not approved drugs."),
        ("How should they be stored?", "The catalogue uses lyophilized powder with a -20 °C, desiccated, dark storage recommendation; confirm the product-specific statement."),
        ("Can one method analyse both?", "No. The sequences and charges differ; method suitability should be checked for each."),
        ("What documents should I request?", "A lot COA, sequence, MS record, HPLC method/chromatogram, SDS and a matching label."),
    ],
    "related": ["bioregulator-peptide-reference", "peptide-sequence-nomenclature", "read-esi-ms-peptide-spectrum", "peptide-coa-hplc-ms-reference"],
}

B3["ll-37-liquid-vs-powder"] = {
    "slug": "ll-37-liquid-vs-powder",
    "kicker": "Format selection",
    "title": "LL-37 Liquid vs Powder: Format, Aggregation, Analysis and Documentation",
    "h1": "LL-37 liquid vs powder: format and handling",
    "description": "A technical comparison of LL-37 liquid and lyophilized powder formats: identity, aggregation, adsorption, analysis, storage, shipping and buyer documents.",
    "summary": "LL-37 is a 37-residue cathelicidin peptide. The liquid and powder formats are not interchangeable: they differ in stability, handling, concentration and documentation. This note explains how to choose and verify each format.",
    "rich": True,
    "intro": [
        "LL-37 is a 37-residue cathelicidin peptide with a sequence that includes multiple basic residues and a hydrophobic region. That combination is central to its solution behaviour: it can adsorb to surfaces, aggregate or adopt different structures depending on pH, salt and concentration. The format—liquid or lyophilized powder—changes those risks.",
        "This note compares the two formats for laboratory buyers. It covers identity, concentration, aggregation, analytical control, evidence boundaries and the documents that should accompany each format. It does not provide dosing or a clinical claim.",
    ],
    "sections": [
        ("Identity and the sequence", [
            "The catalogue lists LL-37 as LLGDFFRKSKEKIGKEFKRIVQRIKDFLRNLVPRTES, CAS 154947-66-7, formula C205H340N60O53 and a molecular weight of 4493.30 Da. The sequence contains a hydrophobic N-terminal region and a cationic C-terminal region. The balance is important for solubility and for the peptide's interaction with membranes.",
            "The name LL-37 refers to the 37-residue cathelicidin peptide. The catalogue product may be the free peptide or a salt; the exact form should be stated. A certificate that reports a molecular weight without the counter-ion may be ambiguous.",
            "The sequence is long enough that a single HPLC retention time is weak identity evidence. MS with charge states or deconvolution is more useful. The buyer should request the observed mass and the expected mass.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Value</th><th>Analytical relevance</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>LLGDFFRKSKEKIGKEFKRIVQRIKDFLRNLVPRTES</td><td>37 aa</td></tr>
<tr><td>CAS</td><td>154947-66-7</td><td>Registry identity</td></tr>
<tr><td>Formula</td><td>C205H340N60O53</td><td>Mass</td></tr>
<tr><td>MW</td><td>4493.30 Da</td><td>MS assignment</td></tr>
</tbody></table>"""),
        ("Liquid format: convenience with a stability cost", [
            "A liquid format avoids reconstitution and reduces the risk of weighing errors, but it introduces water. Water enables hydrolysis, aggregation and microbial growth, and it makes the product sensitive to freezing and thawing. A liquid LL-37 product should state the concentration, the buffer, the pH and the storage condition.",
            "The concentration matters because LL-37 can aggregate or adsorb at different concentrations. A 1 mg/mL solution and a 0.1 mg/mL solution may behave differently at the same container surface. The buyer should ask for the concentration and the recommended handling, not only the total mass.",
            "A liquid format also has a shorter practical handling window. The label should state the expiry and the storage condition; the buyer should not assume that a lyophilized shelf life applies to the solution.",
        ], """<table class="data-table">
<thead><tr><th>Liquid question</th><th>Why it matters</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Concentration</td><td>Aggregation/adsorption</td><td>Label/COA</td></tr>
<tr><td>Buffer and pH</td><td>Stability and charge</td><td>Specification</td></tr>
<tr><td>Storage</td><td>Hydrolysis/microbial growth</td><td>Label</td></tr>
<tr><td>Expiry</td><td>Handling window</td><td>Label</td></tr>
</tbody></table>"""),
        ("Powder format: stability with a reconstitution step", [
            "A lyophilized powder has a lower water content and usually a longer storage window, but it requires reconstitution. The reconstitution solvent, pH and concentration determine whether the peptide dissolves completely and whether it aggregates. A powder that dissolves slowly may be forming aggregates rather than a true solution.",
            "The powder format also requires a weighing or volume-transfer step. For a small vial, static and moisture can affect the transfer. The buyer should follow the supplier's reconstitution instruction and record the actual concentration.",
            "The powder certificate should state the water content and the appearance. A cake that is collapsed or sticky may have absorbed moisture; that is a visual finding, not a proof of degradation, but it should be investigated.",
        ], """<table class="data-table">
<thead><tr><th>Powder question</th><th>Why it matters</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Water content</td><td>Stability/caking</td><td>Karl Fischer</td></tr>
<tr><td>Appearance</td><td>Cake integrity</td><td>COA</td></tr>
<tr><td>Reconstitution</td><td>Solubility/aggregation</td><td>Instruction</td></tr>
<tr><td>Fill</td><td>Concentration accuracy</td><td>Label</td></tr>
</tbody></table>"""),
        ("Aggregation, adsorption and surface effects", [
            "LL-37 is amphipathic and cationic. It can interact with anionic surfaces, including some plastics and glass, and it can self-associate. A low recovery in an assay may reflect adsorption rather than degradation. A low-binding container and a recovery experiment are more useful than a generic “stable in solution” claim.",
            "The pH and salt concentration change the charge and the aggregation tendency. A buffer that works at one pH may not work at another. The buyer should record the buffer, pH and concentration used in the laboratory, especially when comparing two formats.",
            "Filtration can remove aggregates but may also remove peptide if the filter binds it. A filter compatibility check is part of the method, not an afterthought.",
        ], """<table class="data-table">
<thead><tr><th>Risk</th><th>Format</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Adsorption</td><td>Liquid/powder solution</td><td>Low-binding container, recovery test</td></tr>
<tr><td>Aggregation</td><td>Liquid</td><td>pH, concentration, filtration</td></tr>
<tr><td>Hydrolysis</td><td>Liquid</td><td>Storage time/temperature</td></tr>
<tr><td>Moisture</td><td>Powder</td><td>Desiccant, brief opening</td></tr>
</tbody></table>"""),
        ("Analytical control for both formats", [
            "The powder should be analysed for identity, purity, water, appearance and fill. The liquid should be analysed for identity, purity, concentration, pH, appearance and, where relevant, aggregation. A liquid certificate that reports only “HPLC 99%” does not state the concentration or the buffer.",
            "For identity, MS with observed mass and charge states is stronger than a retention time. For purity, the chromatogram should resolve the main peak from the nearest impurity. For concentration, the method and the standard should be stated.",
            "A liquid product may contain a preservative or a stabiliser; the certificate should list the excipients. A powder product may contain a buffer salt or a cryoprotectant; the certificate should state it. The buyer should not assume that “LL-37” means the peptide alone.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>Powder</th><th>Liquid</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>MS</td><td>MS</td></tr>
<tr><td>Purity</td><td>HPLC</td><td>HPLC</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Not applicable/water content</td></tr>
<tr><td>Concentration</td><td>Fill</td><td>Assay</td></tr>
<tr><td>Excipients</td><td>Buffer/cryoprotectant</td><td>Buffer/preservative</td></tr>
</tbody></table>"""),
        ("Evidence boundaries", [
            "LL-37 has been studied for antimicrobial and immunomodulatory activity in vitro and in animal models. The literature is not a clinical approval, and the peptide can be cytotoxic at some concentrations. A catalogue should not present it as a treatment for an infection or a disease.",
            "The format can affect the interpretation of a study: a liquid formulation with a preservative is not the same as the powder reconstituted in buffer. The buyer should record the format, concentration and buffer when comparing results.",
            "The research-use boundary is important. LL-37 is a research material, not a medicine, and no dosing or clinical guidance is provided.",
        ], """<table class="data-table">
<thead><tr><th>Statement</th><th>Evidence</th><th>Boundary</th></tr></thead>
<tbody>
<tr><td>Antimicrobial in vitro</td><td>Published studies</td><td>Not a clinical claim</td></tr>
<tr><td>Immunomodulatory</td><td>Cell/animal models</td><td>Model-specific</td></tr>
<tr><td>Human treatment</td><td>Not established</td><td>Do not claim</td></tr>
</tbody></table>"""),
        ("Buyer checklist", [
            "For a liquid: confirm concentration, buffer, pH, storage, expiry and excipients. For a powder: confirm fill, water, appearance, reconstitution instruction and storage. For both: confirm sequence, mass, HPLC method, lot and label.",
            "Compare the price per milligram of peptide, not the volume or the vial price. A liquid may contain water and excipients; a powder may contain a cryoprotectant. The peptide content is the basis for comparison.",
            "If the supplier cannot state the concentration or the buffer, the liquid format is not fully specified. If the powder certificate lacks water or appearance, the powder is not fully specified.",
        ], """<table class="data-table">
<thead><tr><th>Format</th><th>Required fields</th><th>Comparison basis</th></tr></thead>
<tbody>
<tr><td>Liquid</td><td>Concentration, buffer, pH, expiry</td><td>mg peptide</td></tr>
<tr><td>Powder</td><td>Fill, water, appearance, reconstitution</td><td>mg peptide</td></tr>
</tbody></table>"""),
    ],
    "products": ["ll-37"],
    "faqs": [
        ("Is LL-37 a peptide?", "Yes. It is a 37-residue cathelicidin peptide."),
        ("What is the LL-37 sequence?", "The catalogue lists LLGDFFRKSKEKIGKEFKRIVQRIKDFLRNLVPRTES."),
        ("Which format is more stable?", "Lyophilized powder generally has a lower water content and a longer storage window, but the exact stability depends on the product and the container."),
        ("Why does LL-37 adsorb to surfaces?", "It is amphipathic and cationic, so it can interact with anionic surfaces. Low-binding containers and recovery checks are useful."),
        ("Can a liquid format be frozen?", "The supplier's instruction should be followed. Freezing and thawing can change aggregation and should not be assumed safe."),
        ("Does HPLC purity prove identity?", "No. HPLC is a separation method; MS is needed for mass identity."),
        ("Is LL-37 an approved medicine?", "No. It is a research material, not an approved drug."),
        ("What documents should I request?", "A lot COA, sequence, MS record, HPLC method/chromatogram, SDS and a label stating the format, concentration and storage."),
    ],
    "related": ["bioregulator-peptide-reference", "peptide-solubility-reconstitution", "peptide-coa-hplc-ms-reference", "lyophilized-peptide-storage-shipping"],
}

B3["mots-c-ss-31-mitochondrial"] = {
    "slug": "mots-c-ss-31-mitochondrial",
    "kicker": "Mitochondrial pair",
    "title": "MOTS-c and SS-31: A Mitochondrial Research Pair Compared",
    "h1": "MOTS-c and SS-31: a mitochondrial pair compared",
    "description": "A technical comparison of MOTS-c and SS-31: sequences, modifications, mitochondrial research context, analytical control, evidence limits and sourcing.",
    "summary": "MOTS-c and SS-31 are both studied in mitochondrial research, but they are different molecules with different sizes, modifications and evidence bases. This pair note focuses on the comparison rather than repeating the four-molecule family overview.",
    "rich": True,
    "intro": [
        "MOTS-c and SS-31 are often grouped as mitochondrial peptides. The grouping is useful for navigation but not for specification. MOTS-c is a 16-residue mitochondrial-derived peptide; SS-31 is a synthetic tetrapeptide with D-amino acids and a C-terminal amide. Their masses differ by more than threefold, and their analytical methods are not interchangeable.",
        "This note compares the two molecules directly. It covers identity, the research questions, analytical control, evidence boundaries and the buyer checks that differ between them. It does not claim a shared mechanism or a clinical effect.",
    ],
    "sections": [
        ("Identity side by side", [
            "SS-31 is listed as D-Arg-Dmt-Lys-Phe-NH2, CAS 736992-21-5, formula C32H49N9O5 and a molecular weight of 639.80 Da. The D-arginine, dimethyltyrosine and C-terminal amide are part of the identity. A sequence written without the stereochemistry or the amide is incomplete.",
            "MOTS-c is listed as MRWQEMGYIFYPRKLR, CAS 1627580-64-6 and an approximate molecular weight of 2174 Da. The catalogue does not provide a formula. The peptide contains methionine and tryptophan, both oxidation-sensitive, and several hydrophobic residues that affect solubility and retention.",
            "The size difference is practical. SS-31 is a small peptide that can be analysed with a straightforward RP-HPLC method and a simple MS spectrum. MOTS-c is larger and more hydrophobic; its method needs a different gradient and its MS produces a charge envelope. A method transferred from SS-31 should be checked for MOTS-c.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>SS-31</th><th>MOTS-c</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>D-Arg-Dmt-Lys-Phe-NH2</td><td>MRWQEMGYIFYPRKLR</td></tr>
<tr><td>CAS</td><td>736992-21-5</td><td>1627580-64-6</td></tr>
<tr><td>Formula</td><td>C32H49N9O5</td><td>Not disclosed</td></tr>
<tr><td>MW</td><td>639.80 Da</td><td>≈2174 Da</td></tr>
</tbody></table>"""),
        ("What the mitochondrial label means for each", [
            "SS-31 is studied as a mitochondria-targeted peptide that associates with cardiolipin. The D-amino acids and the Dmt residue are design features that affect stability and membrane interaction. The label is a research description, not a delivery guarantee.",
            "MOTS-c is a mitochondrial-derived peptide, meaning its sequence is encoded in a mitochondrial open reading frame. That origin is a biological fact; it does not prove that an externally supplied peptide is taken up by mitochondria or that it has a clinical effect.",
            "The two molecules may appear in the same catalogue category, but their research questions are different. A study of SS-31 membrane association is not a study of MOTS-c metabolic signalling. The buyer should keep the labels separate.",
        ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Research theme</th><th>Label limitation</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>Cardiolipin/membrane association</td><td>Not a delivery guarantee</td></tr>
<tr><td>MOTS-c</td><td>Mitochondrial-derived metabolic signalling</td><td>Not proof of exogenous uptake</td></tr>
</tbody></table>"""),
        ("Analytical control", [
            "For SS-31, the key identity checks are the sequence, the D-form and the amide. The MS should confirm the expected mass. HPLC should resolve the main peak from the nearest impurity; a single retention time is not enough.",
            "For MOTS-c, the key checks are the sequence and the observed mass. The absence of a formula in the catalogue means the buyer should request the calculated mass and the MS assignment. The method should resolve oxidation products, because methionine and tryptophan are sensitive.",
            "Both certificates should state the water content and the counter-ion. A molecular weight without the form is ambiguous. A 99% HPLC area is not a content result.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>SS-31</th><th>MOTS-c</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence, D-form, amide, MS</td><td>Sequence, calculated mass, MS</td></tr>
<tr><td>Purity</td><td>RP-HPLC</td><td>RP-HPLC with oxidation check</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Karl Fischer</td></tr>
<tr><td>Counter-ion</td><td>Specification</td><td>Specification</td></tr>
</tbody></table>"""),
        ("Evidence boundaries", [
            "SS-31 has been studied in mitochondrial, cardiac and other models, including early clinical work. The existence of a trial does not make the catalogue material an approved drug or establish a dose for a buyer.",
            "MOTS-c has a growing preclinical literature in metabolic and exercise-related models. Human data are limited. A rodent metabolic finding is not a human longevity claim.",
            "The pair note should not merge the evidence. A statement about SS-31 is not a statement about MOTS-c, and a mitochondrial label is not a clinical result.",
        ], """<table class="data-table">
<thead><tr><th>Evidence</th><th>SS-31</th><th>MOTS-c</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Animal</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Human</td><td>Early/limited</td><td>Limited</td></tr>
</tbody></table>"""),
        ("Sourcing comparison", [
            "For SS-31, ask for the D-form and the amide explicitly. A supplier that provides only the one-letter sequence may be omitting the stereochemistry. For MOTS-c, ask for the calculated mass because the catalogue formula is not disclosed.",
            "Compare the fill and the number of vials. The per-milligram price is the useful basis. A small kit with a narrower document set is not a better offer if the identity or method is missing.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>SS-31</th><th>MOTS-c</th></tr></thead>
<tbody>
<tr><td>Stereochemistry</td><td>D-Arg</td><td>Not applicable</td></tr>
<tr><td>Modification</td><td>C-terminal amide</td><td>None stated</td></tr>
<tr><td>Mass</td><td>Calculated</td><td>Request calculated</td></tr>
<tr><td>Oxidation</td><td>Lower Met/Trp risk</td><td>Met/Trp sensitive</td></tr>
</tbody></table>"""),
        ("A buyer review", [
            "Check the sequence and the modification. Check the mass and the observed MS. Check the HPLC method and the chromatogram. Check the water and counter-ion. Check the fill and label. If any field is missing, record it as an open item.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Pass</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence/modification</td><td>Explicit</td></tr>
<tr><td>Mass</td><td>Expected/observed</td><td>Matched</td></tr>
<tr><td>Purity</td><td>HPLC</td><td>Method + chromatogram</td></tr>
<tr><td>Pack</td><td>Fill/label</td><td>Matches quote</td></tr>
</tbody></table>"""),
    ],
    "products": ["mots-c", "ss-31"],
    "faqs": [
        ("Are MOTS-c and SS-31 the same type of peptide?", "No. MOTS-c is a 16-residue mitochondrial-derived peptide; SS-31 is a synthetic D-amino-acid tetrapeptide with an amide."),
        ("What is the SS-31 sequence?", "D-Arg-Dmt-Lys-Phe-NH2, CAS 736992-21-5, MW 639.80 Da."),
        ("What is the MOTS-c sequence?", "MRWQEMGYIFYPRKLR, CAS 1627580-64-6, approximate MW 2174 Da."),
        ("Does MOTS-c have a formula in the catalogue?", "No. The buyer should request the calculated mass and the MS record."),
        ("Why is SS-31 stereochemistry important?", "The D-arginine is part of the identity; a sequence without stereochemistry is incomplete."),
        ("Are these approved medicines?", "No. They are research materials, not approved drugs."),
        ("Can one HPLC method analyse both?", "No. Their size and hydrophobicity differ; method suitability should be checked."),
        ("What documents should I request?", "A lot COA, sequence, MS record, HPLC method/chromatogram, SDS and label."),
    ],
    "related": ["mitochondrial-longevity-peptides", "peptide-sequence-nomenclature", "read-esi-ms-peptide-spectrum", "peptide-coa-hplc-ms-reference"],
}

B3["kpv-thymosin-alpha-1-ara-290"] = {
    "slug": "kpv-thymosin-alpha-1-ara-290",
    "kicker": "Three-peptide reference",
    "title": "KPV, Thymosin Alpha-1 and ARA-290: Identity, Scale and Evidence",
    "h1": "KPV, Thymosin Alpha-1 and ARA-290: a three-peptide reference",
    "description": "A technical comparison of KPV, Thymosin Alpha-1 and ARA-290: sequences, size, analytical control, evidence limits and sourcing.",
    "summary": "KPV, Thymosin Alpha-1 and ARA-290 are often grouped by immune or repair research themes, but they differ enormously in size and analytical behaviour. This note compares identity, methods and evidence without merging the claims.",
    "rich": True,
    "intro": [
        "KPV, Thymosin Alpha-1 and ARA-290 are three different peptides. KPV is a tripeptide; Thymosin Alpha-1 is a 28-residue peptide; ARA-290 is an 11-mer. Their masses range from 342 Da to 3,108 Da. A method or specification for one cannot be transferred unchanged to another.",
        "This reference compares the three molecules for laboratory buyers. It explains how the size difference changes identity testing, purity analysis, storage and sourcing, and it keeps the evidence for each molecule separate.",
    ],
    "sections": [
        ("Identity and scale", [
            "KPV is Lys-Pro-Val, CAS 67727-97-3, formula C16H30N4O4 and MW 342.43 Da. It is a small, polar tripeptide. Thymosin Alpha-1 is a 28-residue acetylated peptide, CAS 62304-98-7, formula C129H215N33O55 and MW 3108.30 Da. ARA-290 is an 11-mer, CAS 1208243-50-8, with an approximate MW of 1257 Da and no formula in the catalogue.",
            "The size difference matters analytically. KPV can be characterised with a simple RP-HPLC method and a singly charged MS ion. Thymosin Alpha-1 is much larger and produces a charge envelope; its method needs a different gradient and its MS needs deconvolution. ARA-290 sits between the two.",
            "The three are not interchangeable. A study of KPV is not a study of Thymosin Alpha-1, and a certificate for one cannot release another. The buyer should record the exact sequence and mass.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Sequence/identity</th><th>CAS</th><th>MW</th></tr></thead>
<tbody>
<tr><td>KPV</td><td>Lys-Pro-Val</td><td>67727-97-3</td><td>342.43 Da</td></tr>
<tr><td>Thymosin Alpha-1</td><td>28 aa, acetylated</td><td>62304-98-7</td><td>3108.30 Da</td></tr>
<tr><td>ARA-290</td><td>11-mer</td><td>1208243-50-8</td><td>≈1257 Da</td></tr>
</tbody></table>"""),
        ("Analytical control", [
            "KPV should be analysed by a method that resolves the tripeptide from its nearest impurity. A single retention time is not enough; MS should confirm the mass. The small size means that a generic gradient may elute KPV near the solvent front, where salts can interfere.",
            "Thymosin Alpha-1 requires a method for a larger, charged peptide. The N-terminal acetyl group is part of the identity and should be stated. The MS should show the observed mass and the charge states. A method developed for a small peptide may not retain or resolve it.",
            "ARA-290 has no formula in the catalogue. The buyer should request the calculated mass and the observed MS. The method should be checked for the specific 11-mer, because a generic method may not resolve it from related sequences.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Identity</th><th>Purity</th><th>What to request</th></tr></thead>
<tbody>
<tr><td>KPV</td><td>MS mass</td><td>RP-HPLC</td><td>Sequence and chromatogram</td></tr>
<tr><td>Thymosin Alpha-1</td><td>MS/deconvolution</td><td>RP-HPLC</td><td>Acetyl status and mass</td></tr>
<tr><td>ARA-290</td><td>MS mass</td><td>RP-HPLC</td><td>Calculated mass and method</td></tr>
</tbody></table>"""),
        ("Evidence boundaries", [
            "KPV has been studied in small-peptide immunomodulatory and barrier research, often in cell and animal models. Thymosin Alpha-1 has a larger clinical literature in immune contexts, but the catalogue product is not an approved medicine and the evidence is product- and indication-specific. ARA-290 has been studied in preclinical and early clinical contexts, but the data are not a general approval.",
            "The three should not be merged into a single “immune peptide” claim. Each has a different sequence, dose, formulation and evidence base. The buyer should ask for the specific study and model, not a family statement.",
        ], """<table class="data-table">
<thead><tr><th>Evidence</th><th>KPV</th><th>Thymosin Alpha-1</th><th>ARA-290</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Animal</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Human</td><td>Limited</td><td>Study-specific</td><td>Early/limited</td></tr>
</tbody></table>"""),
        ("Sourcing and pack", [
            "Compare the fill and the number of vials. KPV is a small peptide with a low mass per vial; Thymosin Alpha-1 is a large peptide with a higher mass per vial. The price per milligram is the useful basis, but the analytical scope also differs.",
            "Ask for the sequence, mass, HPLC method and water result. For Thymosin Alpha-1, ask for the acetyl status. For ARA-290, ask for the calculated mass. A name-only certificate is not enough.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>KPV</th><th>Thymosin Alpha-1</th><th>ARA-290</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>KPV</td><td>28 aa</td><td>11-mer</td></tr>
<tr><td>Modification</td><td>None stated</td><td>N-acetyl</td><td>None stated</td></tr>
<tr><td>Mass</td><td>342.43</td><td>3108.30</td><td>≈1257</td></tr>
<tr><td>Pack</td><td>Confirm fill</td><td>Confirm fill</td><td>Confirm fill</td></tr>
</tbody></table>"""),
        ("A buyer review", [
            "Check the sequence and the mass. Check the chromatogram and the integration. Check the water and the counter-ion. Check the label and the fill. If the certificate reports only a trade name, ask for the sequence-specific record.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Pass</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence/mass</td><td>Explicit</td></tr>
<tr><td>Purity</td><td>HPLC</td><td>Method + chromatogram</td></tr>
<tr><td>Content</td><td>Water/counter-ion</td><td>Stated</td></tr>
<tr><td>Pack</td><td>Fill/label</td><td>Matches quote</td></tr>
</tbody></table>"""),
    ],
    "products": ["kpv", "thymosin-alpha-1", "ara-290"],
    "faqs": [
        ("Are KPV, Thymosin Alpha-1 and ARA-290 the same type of peptide?", "No. KPV is a tripeptide, Thymosin Alpha-1 is a 28-residue peptide and ARA-290 is an 11-mer."),
        ("What is the KPV sequence?", "Lys-Pro-Val, CAS 67727-97-3, MW 342.43 Da."),
        ("Is Thymosin Alpha-1 acetylated?", "The catalogue describes an N-acetylated 28-residue peptide; the acetyl status should be on the COA."),
        ("Does ARA-290 have a formula?", "The catalogue does not provide a formula; request the calculated mass and MS record."),
        ("Are these approved medicines?", "No. They are research materials, not approved drugs."),
        ("Can one method analyse all three?", "No. Their sizes and charges differ; method suitability should be checked."),
        ("What documents should I request?", "A lot COA, sequence, MS, HPLC method/chromatogram, SDS and label."),
        ("How do I compare prices?", "Normalise to price per milligram of peptide and include the analytical scope."),
    ],
    "related": ["bioregulator-peptide-reference", "peptide-coa-hplc-ms-reference", "read-peptide-hplc-chromatogram", "peptide-sequence-nomenclature"],
}

B3["glutathione-aicar-5-amino-1mq"] = {
    "slug": "glutathione-aicar-5-amino-1mq",
    "kicker": "Triad reference",
    "title": "Glutathione, AICAR and 5-Amino-1MQ: Three Different Chemistries",
    "h1": "Glutathione, AICAR and 5-Amino-1MQ: a technical triad",
    "description": "A technical comparison of glutathione, AICAR and 5-Amino-1MQ: chemical classes, assays, solubility, stability, evidence and sourcing.",
    "summary": "Glutathione, AICAR and 5-Amino-1MQ are often grouped in metabolic or longevity catalogues, but they are a tripeptide, a nucleoside analogue and a quinolinium small molecule. This note compares their chemistry, analysis and evidence.",
    "rich": True,
    "intro": [
        "Glutathione, AICAR and 5-Amino-1MQ appear together in some metabolic and longevity catalogues. They are not a chemical family. Glutathione is a tripeptide; AICAR is a nucleoside analogue; 5-Amino-1MQ is a quinolinium small molecule with an iodide counter-ion. Their assays, solubility and stability differ.",
        "This note compares the three for laboratory buyers. It explains the identity fields, the analytical options, the formulation issues and the evidence boundaries. It does not provide dosing or a clinical claim.",
    ],
    "sections": [
        ("Three chemical identities", [
            "Glutathione is γ-L-glutamyl-L-cysteinylglycine, CAS 70-18-8, formula C10H17N3O6S and MW 307.32 Da. The cysteine thiol is central to its redox chemistry. AICAR is a nucleoside analogue, CAS 2627-69-2, formula C9H14N4O5 and MW 258.23 Da. 5-Amino-1MQ is a quinolinium small molecule, CAS 42464-96-0, formula C10H11IN2 and MW 286.11 Da; the iodide is part of the formula.",
            "Only glutathione is a peptide. AICAR and 5-Amino-1MQ should not be described as peptides. The chemical class determines the assay, the solubility and the stability questions.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Class</th><th>CAS</th><th>Formula</th><th>MW</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Tripeptide</td><td>70-18-8</td><td>C10H17N3O6S</td><td>307.32 Da</td></tr>
<tr><td>AICAR</td><td>Nucleoside analogue</td><td>2627-69-2</td><td>C9H14N4O5</td><td>258.23 Da</td></tr>
<tr><td>5-Amino-1MQ</td><td>Quinolinium salt</td><td>42464-96-0</td><td>C10H11IN2</td><td>286.11 Da</td></tr>
</tbody></table>"""),
        ("Assay and identity", [
            "Glutathione exists as reduced GSH and oxidised GSSG. The catalogue product is the reduced form. The method should distinguish GSH from GSSG and from thiol adducts. A total glutathione assay may not report the reduced form specifically.",
            "AICAR is the parent nucleoside. Identity should be confirmed by mass and UV; purity by HPLC. The intracellular metabolite ZMP is a different molecule and should not be confused with the raw material.",
            "5-Amino-1MQ is a charged aromatic salt. The iodide counter-ion is part of the mass. A certificate that reports only the cation may not account for the full formula. The method should be suitable for an ion-pair or charged aromatic compound.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Identity issue</th><th>Assay issue</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>GSH vs GSSG</td><td>Reduced-form specificity</td></tr>
<tr><td>AICAR</td><td>Parent nucleoside</td><td>HPLC/UV or MS</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide salt</td><td>Cation/counter-ion</td></tr>
</tbody></table>"""),
        ("Solubility and stability", [
            "Glutathione is relatively polar and water-soluble, but it oxidises. AICAR is polar and can hydrolyse; 5-Amino-1MQ is a charged salt with its own solubility. A single vehicle cannot be assumed to suit all three.",
            "Oxidation is the main risk for glutathione; light and oxygen can shift GSH to GSSG. AICAR and 5-Amino-1MQ are more affected by moisture and pH. The container and the storage condition should match the chemistry.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Main risk</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Oxidation</td><td>Inert atmosphere, light protection</td></tr>
<tr><td>AICAR</td><td>Hydrolysis/moisture</td><td>Dry, controlled pH</td></tr>
<tr><td>5-Amino-1MQ</td><td>Moisture/light</td><td>Sealed, dark container</td></tr>
</tbody></table>"""),
        ("Evidence boundaries", [
            "Glutathione is studied in redox biology; AICAR in metabolic signalling; 5-Amino-1MQ in NNMT inhibition. These are different research fields. A finding for one does not apply to another.",
            "The catalogue products are research materials, not approved medicines. A buyer should not present a cell or animal result as a human clinical outcome.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Research theme</th><th>Claim boundary</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Redox biology</td><td>Not a cure</td></tr>
<tr><td>AICAR</td><td>Metabolic signalling</td><td>Not an approved drug</td></tr>
<tr><td>5-Amino-1MQ</td><td>NNMT inhibition</td><td>Preclinical</td></tr>
</tbody></table>"""),
        ("Sourcing checklist", [
            "For glutathione, confirm the reduced form and the oxidation control. For AICAR, confirm the parent nucleoside and the residual solvents. For 5-Amino-1MQ, confirm the iodide content and the salt form. Ask for a lot COA, a chromatogram and an MS record where relevant.",
            "Compare the price per gram of active, not the pack price. Record the missing documents before deciding.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Specific check</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Reduced form</td><td>COA/assay</td></tr>
<tr><td>AICAR</td><td>Parent/solvents</td><td>COA/GC</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide</td><td>Formula/COA</td></tr>
</tbody></table>"""),
        ("A buyer review", [
            "Check the chemical class, the CAS, the formula and the form. Check the method and the lot. Check the pack and the label. If the certificate is generic, ask for the lot-specific record.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Pass</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Class/CAS/formula</td><td>Explicit</td></tr>
<tr><td>Assay</td><td>Method/basis</td><td>Stated</td></tr>
<tr><td>Pack</td><td>Fill/label</td><td>Matches quote</td></tr>
</tbody></table>"""),
    ],
    "products": ["glutathione", "aicar", "5-amino-1mq"],
    "faqs": [
        ("Are glutathione, AICAR and 5-Amino-1MQ all peptides?", "No. Only glutathione is a peptide; AICAR is a nucleoside analogue and 5-Amino-1MQ is a quinolinium small molecule."),
        ("What is glutathione chemically?", "A tripeptide, γ-L-glutamyl-L-cysteinylglycine, CAS 70-18-8."),
        ("Does AICAR contain a peptide bond?", "No. It is a nucleoside analogue."),
        ("What is the 5-Amino-1MQ counter-ion?", "The catalogue formula includes iodide; the salt form should be stated on the COA."),
        ("Does HPLC purity equal content?", "No. Water and counter-ion are outside the area result."),
        ("Are these approved medicines?", "No. They are research materials."),
        ("How should glutathione be stored?", "The main risk is oxidation; a dry, dark, oxygen-limited condition is appropriate, with product-specific confirmation."),
        ("What documents should I request?", "A lot COA, identity/assay method, chromatogram or MS, SDS and label."),
    ],
    "related": ["specialty-actives-small-molecules", "cbd-isolate-jurisdiction", "peptide-appearance-color", "peptide-solubility-reconstitution"],
}

for _slug, _terms in {
    "epithalon-pinealon-reference": "epithalon+pinealon",
    "ll-37-liquid-vs-powder": "LL-37+cathelicidin",
    "mots-c-ss-31-mitochondrial": "MOTS-c+SS-31",
    "kpv-thymosin-alpha-1-ara-290": "KPV+thymosin+alpha-1+ARA-290",
    "glutathione-aicar-5-amino-1mq": "glutathione+AICAR+5-amino-1MQ",
}.items():
    B3[_slug]["sections"].append(("Selected literature and search routes", ["These PubMed search routes are starting points for primary and review literature; they do not establish a clinical claim for the catalogue material."], '<ul class="source-list"><li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=%s" target="_blank" rel="noopener">PubMed search: %s</a></li><li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=%s+review" target="_blank" rel="noopener">PubMed search: %s review</a></li></ul>' % (_terms, _terms.replace("+", " "), _terms, _terms.replace("+", " "))))
