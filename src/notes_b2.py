# -*- coding: utf-8 -*-
"""B2: rewrites of mitochondrial, specialty-active, COA, storage and BPC-157 notes."""

B2 = {}

B2["mitochondrial-longevity-peptides"] = {
    "slug": "mitochondrial-longevity-peptides",
    "kicker": "Mitochondrial peptide reference",
    "title": "SS-31, MOTS-c, FOXO4-DRI and Humanin: Identity, Evidence and Sourcing",
    "h1": "SS-31, MOTS-c, FOXO4-DRI and Humanin: a technical reference",
    "description": "A technical comparison of SS-31, MOTS-c, FOXO4-DRI and Humanin: sequences, CAS records, mitochondrial research context, analytical control and evidence limits.",
    "summary": "These four molecules are grouped by a mitochondrial or longevity research theme, not by a shared chemical class. Their sequences, modifications, analytical behaviour and evidence bases differ substantially.",
    "rich": True,
    "intro": [
        "SS-31, MOTS-c, FOXO4-DRI and Humanin appear together in many longevity catalogues, but they are not a family in the chemical sense. SS-31 is a synthetic tetrapeptide, MOTS-c is a 16-residue mitochondrial-derived peptide, FOXO4-DRI is a D-retro-inverso peptide, and Humanin is a 24-residue peptide. Their sequences, charges and modifications are different, and a method or specification written for one cannot be transferred unchanged to another.",
        "This reference separates identity from the longevity narrative. It explains what each molecule is, how it is analysed, what the preclinical literature can and cannot support, and what a buyer should request before comparing prices. It does not provide dosing, medical advice or a claim that any product extends human lifespan.",
    ],
    "sections": [
        ("Four molecules, four identities", [
            "SS-31, also called elamipretide, is listed as D-Arg-Dmt-Lys-Phe-NH2, CAS 736992-21-5, formula C32H49N9O5 and a molecular weight of 639.80 Da. The D-arginine and dimethyltyrosine are part of the identity; a sequence written without the stereochemistry is incomplete. The C-terminal amide is also part of the molecule.",
            "MOTS-c is listed as a 16-residue peptide with the sequence MRWQEMGYIFYPRKLR, CAS 1627580-64-6 and an approximate molecular weight of 2174 Da. The catalogue does not provide a formula. The peptide is derived from a mitochondrial open reading frame and is studied in metabolic and mitochondrial signalling research.",
            "FOXO4-DRI is a D-retro-inverso peptide based on a FOXO4 p53-binding domain. The catalogue lists CAS 2460055-10-9 and an approximate molecular weight of 5.0 kDa, but no formula. The D-amino-acid and retro-inverso design is central to the identity; a natural-sequence analogue is a different molecule.",
            "Humanin is listed as a 24-residue peptide with the sequence MAPRGFSCLLLLTSEIDLPVKRRA, CAS 330936-69-1 and an approximate molecular weight of 2687 Da. The catalogue does not provide a formula. The presence of cysteine is analytically important because it can oxidise or form disulfides.",
        ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence/identity</th><th>CAS</th><th>MW</th><th>Key analytical issue</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>D-Arg-Dmt-Lys-Phe-NH2</td><td>736992-21-5</td><td>639.80 Da</td><td>D-amino acids and amide</td></tr>
<tr><td>MOTS-c</td><td>MRWQEMGYIFYPRKLR</td><td>1627580-64-6</td><td>≈2174 Da</td><td>Formula not disclosed</td></tr>
<tr><td>FOXO4-DRI</td><td>D-retro-inverso FOXO4 domain</td><td>2460055-10-9</td><td>≈5.0 kDa</td><td>Retro-inverso sequence</td></tr>
<tr><td>Humanin</td><td>24 aa, cysteine-containing</td><td>330936-69-1</td><td>≈2687 Da</td><td>Oxidation/disulfide</td></tr>
</tbody></table>"""),
        ("The mitochondrial label is a research theme, not a mechanism", [
            "SS-31 is studied as a mitochondria-targeted peptide that associates with cardiolipin. MOTS-c is studied as a mitochondrial-derived peptide with metabolic signalling roles. FOXO4-DRI is studied in the context of senescent-cell biology and p53 interaction. Humanin is studied in mitochondrial and cell-survival signalling. These are different research programmes.",
            "A catalogue that places all four under “mitochondrial longevity” is organising products for a buyer, not establishing a shared pathway. The buyer should not assume that a result obtained with one peptide applies to another, and a supplier should not use the family label as a substitute for the specific sequence.",
            "The term “longevity” is also broader than the evidence. A cellular or animal finding related to mitochondrial function is not a human lifespan result. The article should describe the model and the endpoint, not convert a mechanism into a clinical promise.",
        ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Research theme</th><th>What the label does not prove</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>Mitochondrial membrane/cardiolipin</td><td>Human efficacy</td></tr>
<tr><td>MOTS-c</td><td>Metabolic/mitochondrial signalling</td><td>A shared mechanism with SS-31</td></tr>
<tr><td>FOXO4-DRI</td><td>Senescence/p53 interaction</td><td>An anti-aging drug effect</td></tr>
<tr><td>Humanin</td><td>Cell-survival/metabolic signalling</td><td>A clinical outcome</td></tr>
</tbody></table>"""),
        ("Analytical control: identity before activity", [
            "SS-31 is small enough for a straightforward RP-HPLC method, but the D-amino acids and the C-terminal amide must be part of the identity. A method that reports only the retention time cannot distinguish the correct stereoisomer from a sequence with the same mass. The MS should confirm the expected mass, and the specification should state the stereochemistry.",
            "MOTS-c is a 16-residue peptide with several hydrophobic residues. Its retention and solubility differ from SS-31. A generic gradient may retain it, but the method should be checked for truncations and oxidation. The absence of a formula in the catalogue means the buyer should ask for the calculated mass and the observed MS ions.",
            "FOXO4-DRI is a retro-inverso peptide; the mass alone may not distinguish it from a natural-sequence analogue if the composition is similar. The buyer should request the full sequence, the directionality and the MS data. A certificate that says “FOXO4-DRI” without the sequence is not a specification.",
            "Humanin contains cysteine. Oxidation, disulfide formation and alkylation can change the mass and the chromatogram. A method that does not resolve the reduced and oxidised forms may report a single peak while the material is heterogeneous. The COA should state the oxidation state or the handling that preserves it.",
        ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Identity evidence</th><th>Purity evidence</th><th>What to request</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>MS plus stereochemistry</td><td>RP-HPLC area</td><td>Sequence, amide, D-form</td></tr>
<tr><td>MOTS-c</td><td>MS and calculated mass</td><td>RP-HPLC area</td><td>Formula/mass and method</td></tr>
<tr><td>FOXO4-DRI</td><td>Sequence and MS</td><td>RP-HPLC area</td><td>Retro-inverso sequence</td></tr>
<tr><td>Humanin</td><td>MS and oxidation state</td><td>RP-HPLC area</td><td>Reduced/oxidised profile</td></tr>
</tbody></table>"""),
        ("Evidence levels and claim boundaries", [
            "SS-31 has been studied in mitochondrial and cardiac models, including early clinical work. The existence of a trial does not mean that the catalogue material is approved or that a buyer can infer a human dose. The evidence should be described by study population, endpoint and formulation.",
            "MOTS-c has a growing preclinical literature in metabolic and exercise-related models. Much of the work is in cells or animals; human data are limited. A buyer should not present a rodent metabolic finding as a human longevity claim.",
            "FOXO4-DRI has been studied in senescence models. The retro-inverso design is intended to resist degradation, but that does not establish clinical benefit. The literature is early and should be described as preclinical.",
            "Humanin has been studied in cell and animal models of metabolism, stress and survival. The human evidence is limited and product-specific. A catalogue should not turn a mechanistic study into a general anti-aging claim.",
        ], """<table class="data-table">
<thead><tr><th>Evidence level</th><th>What can be said</th><th>What cannot be said</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Studied in cell models</td><td>Treats a human disease</td></tr>
<tr><td>Animal</td><td>Model-specific findings</td><td>Human efficacy</td></tr>
<tr><td>Early human</td><td>Study-specific results</td><td>Approval or general use</td></tr>
<tr><td>Mechanism</td><td>Proposed pathway</td><td>Proven clinical benefit</td></tr>
</tbody></table>"""),
        ("Stability and handling differences", [
            "SS-31 is a small synthetic peptide and is generally handled as a lyophilized powder. The D-amino acids may improve proteolytic stability, but they do not remove the risk of hydrolysis, oxidation or moisture uptake. The storage statement should be product-specific.",
            "MOTS-c is larger and contains methionine and tryptophan, both of which can oxidise. Light protection and oxygen control are more important than for a simple tetrapeptide. The chromatogram should be checked for earlier or later oxidation products.",
            "FOXO4-DRI is a retro-inverso peptide; its stability advantage is a design hypothesis, not a universal guarantee. The formulation, pH and container still matter. A buyer should ask for the storage condition and the recommended solution handling.",
            "Humanin's cysteine is the main chemical liability. A lyophilized powder can still oxidise at the surface, and a solution can form disulfides. The COA should state whether the material is reduced, and the handling instruction should explain how to avoid oxidation.",
        ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Main liability</th><th>Handling focus</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>Hydrolysis, moisture</td><td>Dry, cold storage</td></tr>
<tr><td>MOTS-c</td><td>Oxidation (Met/Trp)</td><td>Light and oxygen protection</td></tr>
<tr><td>FOXO4-DRI</td><td>Formulation-dependent</td><td>pH and container review</td></tr>
<tr><td>Humanin</td><td>Cysteine oxidation</td><td>Reduced state and inert handling</td></tr>
</tbody></table>"""),
        ("Sourcing and pack comparison", [
            "The catalogue lists these products as small kits, usually with a ten-vial minimum. The price per milligram is more useful than the kit price, but it should be calculated from the actual fill and the number of vials. A 5 mg kit and a 10 mg kit are not comparable without that correction.",
            "For MOTS-c, FOXO4-DRI and Humanin, the catalogue does not provide a formula for all entries. The buyer should request the calculated mass and the MS record, and should not accept a name-only certificate. For SS-31, the stereochemistry and amide should be explicit.",
            "Custom fill and salt forms are separate projects. A change in counter-ion can change the mass and the analytical method. The buyer should not assume that a custom configuration inherits the catalogue release data.",
        ], """<table class="data-table">
<thead><tr><th>Comparison field</th><th>Why it matters</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>Defines the molecule</td><td>COA/MS</td></tr>
<tr><td>Modification</td><td>Amide, D-form or retro-inverso</td><td>Specification</td></tr>
<tr><td>Fill</td><td>Normalises price</td><td>Label/quote</td></tr>
<tr><td>Oxidation state</td><td>Humanin stability</td><td>COA/method</td></tr>
<tr><td>Use boundary</td><td>Research only</td><td>Label/terms</td></tr>
</tbody></table>"""),
        ("A buyer review sequence", [
            "Start with the sequence and the modification. For SS-31, confirm the D-arginine and the C-terminal amide. For FOXO4-DRI, confirm the retro-inverso direction. For Humanin, confirm the cysteine status. For MOTS-c, confirm the calculated mass.",
            "Then request the lot COA, the chromatogram and the MS. Check that the observed mass matches the expected value and that the method resolves the likely degradation products. If the COA reports only a retention time, ask for the mass.",
            "Finally, compare the pack and the documents. A low kit price with a smaller fill or a narrower document set is not a better offer. The buyer should record what was provided and what was missing.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence and modification</td><td>Explicit and mass-matched</td></tr>
<tr><td>Purity</td><td>HPLC method and area</td><td>Method and chromatogram provided</td></tr>
<tr><td>Stability</td><td>Oxidation/handling</td><td>Product-specific statement</td></tr>
<tr><td>Pack</td><td>Fill and vials</td><td>Matches quote and label</td></tr>
</tbody></table>"""),
    ],
    "products": ["ss-31", "mots-c", "foxo4-dri", "humanin"],
    "faqs": [
        ("Are SS-31, MOTS-c, FOXO4-DRI and Humanin the same class of peptide?", "No. They differ in length, sequence, modifications and research context. The mitochondrial label is a catalogue grouping, not a chemical class."),
        ("What is the SS-31 sequence?", "The catalogue lists D-Arg-Dmt-Lys-Phe-NH2, CAS 736992-21-5, with a molecular weight of 639.80 Da."),
        ("Does MOTS-c have a disclosed formula?", "The catalogue does not provide a formula for MOTS-c. Identity should be controlled by the sequence, calculated mass and MS record."),
        ("What makes FOXO4-DRI different?", "It is a D-retro-inverso peptide based on a FOXO4 domain. The directionality and D-amino acids are part of the identity."),
        ("Why is Humanin sensitive to oxidation?", "The sequence contains cysteine, which can oxidise or form disulfides. The COA and handling should address the reduced/oxidised state."),
        ("Are these products approved medicines?", "No. They are research materials, not approved drugs, and no human dosing or medical claim is provided."),
        ("What documents should accompany a lot?", "A lot COA, HPLC method and chromatogram, MS identity record, SDS and a label matching the quoted SKU."),
        ("Can one HPLC method analyse all four?", "No. Their sizes, charges and modifications differ; methods should be developed and checked for each molecule."),
    ],
    "related": ["mots-c-ss-31-mitochondrial", "peptide-sequence-nomenclature", "read-esi-ms-peptide-spectrum", "peptide-coa-hplc-ms-reference"],
}

B2["mitochondrial-longevity-peptides"]["sections"] += [
    ("What mitochondrial targeting means chemically", [
        "SS-31 is often described as a mitochondria-targeted peptide because its sequence includes a dimethyltyrosine and a D-arginine that give it a combination of lipophilicity and positive charge. That combination is a design hypothesis for membrane association, not a guarantee that the molecule reaches a particular compartment in every cell type. The buyer should not treat the label as a delivery specification.",
        "MOTS-c is a mitochondrial-derived peptide, meaning that its sequence is encoded within a mitochondrial open reading frame. That origin is a biological fact about the peptide, not evidence that an externally supplied peptide is taken up by mitochondria. The literature on mitochondrial-derived peptides and the literature on mitochondrial targeting are related but not identical.",
        "FOXO4-DRI is designed as a D-retro-inverso peptide to resist proteolysis and to present a binding surface. The retro-inverso strategy changes the backbone direction and the side-chain presentation; it is not simply a mirror image with the same activity. A buyer should ask for the exact sequence and the intended target, not only the acronym.",
        "Humanin is a 24-residue peptide with a cysteine that can form a disulfide or oxidise. Its mitochondrial association is a research question, not a formulation claim. The presence of cysteine also means that a supplier should state whether the lot is reduced and how the oxidation state was controlled.",
    ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Design feature</th><th>What it suggests</th><th>What it does not guarantee</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>D-Arg, Dmt, amide</td><td>Membrane association hypothesis</td><td>Delivery to every cell</td></tr>
<tr><td>MOTS-c</td><td>Mitochondrial ORF sequence</td><td>Endogenous mitochondrial origin</td><td>Exogenous uptake</td></tr>
<tr><td>FOXO4-DRI</td><td>D-retro-inverso</td><td>Proteolytic stability hypothesis</td><td>A specific clinical effect</td></tr>
<tr><td>Humanin</td><td>Cysteine-containing 24-mer</td><td>Redox-sensitive structure</td><td>A stable solution form</td></tr>
</tbody></table>"""),
    ("Formulation and solution behaviour", [
        "The four molecules do not share a solubility profile. SS-31 is relatively small and can be dissolved in aqueous buffers, but the D-arginine and Dmt residues affect partitioning. MOTS-c contains hydrophobic residues and may require a co-solvent or a specific buffer. FOXO4-DRI is a larger retro-inverso peptide with its own solubility. Humanin contains cysteine and can aggregate or oxidise in solution.",
        "A laboratory that prepares a stock solution should record the solvent, pH, concentration and filtration. A clear solution at t=0 does not mean the peptide is stable at day seven. For Humanin, the oxidation state should be checked; for MOTS-c, the methionine and tryptophan residues are oxidation-sensitive; for SS-31, the D-amino acids may reduce proteolysis but not hydrolysis.",
        "The container also matters. Peptides can adsorb to glass or plastic, especially at low concentration. A recovery experiment in the actual container is more useful than a generic “low binding” claim. If the assay shows a low recovery, the first question should be whether the peptide adsorbed rather than whether it degraded.",
    ], """<table class="data-table">
<thead><tr><th>Molecule</th><th>Solubility consideration</th><th>Stability consideration</th></tr></thead>
<tbody>
<tr><td>SS-31</td><td>Aqueous buffer; charge/lipophilicity balance</td><td>Hydrolysis, moisture</td></tr>
<tr><td>MOTS-c</td><td>Hydrophobic residues; possible co-solvent</td><td>Met/Trp oxidation</td></tr>
<tr><td>FOXO4-DRI</td><td>Sequence-dependent</td><td>Formulation and pH</td></tr>
<tr><td>Humanin</td><td>Aqueous; cysteine effects</td><td>Oxidation/disulfide</td></tr>
</tbody></table>"""),
    ("Pack, lot and supplier review", [
        "A lot review should start with the exact sequence and modification. For SS-31, confirm the D-arginine, the Dmt residue and the C-terminal amide. For FOXO4-DRI, confirm the retro-inverso direction. For Humanin, confirm the cysteine status. For MOTS-c, confirm the calculated mass because the catalogue does not provide a formula.",
        "The certificate should include the lot, the method, the chromatogram and the MS record. A certificate that reports only a retention time is not enough for a peptide with a sequence-specific modification. The buyer should also check the fill and the number of vials, because the price per milligram depends on both.",
        "If the supplier cannot provide the sequence or the mass, the buyer should not rely on the family name. A mitochondrial label does not identify a molecule, and a low price does not compensate for an unverified identity.",
    ], """<table class="data-table">
<thead><tr><th>Review step</th><th>SS-31</th><th>MOTS-c</th><th>FOXO4-DRI</th><th>Humanin</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>D-form and amide</td><td>16 aa</td><td>Retro-inverso</td><td>24 aa/Cys</td></tr>
<tr><td>Mass</td><td>639.80 Da</td><td>≈2174 Da</td><td>≈5 kDa</td><td>≈2687 Da</td></tr>
<tr><td>Purity</td><td>HPLC</td><td>HPLC</td><td>HPLC</td><td>HPLC + oxidation</td></tr>
<tr><td>Pack</td><td>Fill/vials</td><td>Fill/vials</td><td>Fill/vials</td><td>Fill/vials</td></tr>
</tbody></table>"""),
]

B2["mitochondrial-longevity-peptides"]["sections"] += [
    ("Common analytical mistakes with these four peptides", [
        "The first mistake is to use a generic peptide method without checking the retention of the specific sequence. SS-31, MOTS-c, FOXO4-DRI and Humanin differ in size and hydrophobicity; a method that works for one may not resolve the others. The second mistake is to treat a single MS peak as identity without assigning the charge state. The third is to ignore the cysteine oxidation state in Humanin.",
        "A fourth mistake is to compare a certificate from one lot with a quotation for another. A COA is lot-specific. A fifth is to assume that a catalogue formula or mass is exact when the catalogue itself marks the value as approximate. The buyer should use the lot-specific calculated mass and the observed MS.",
        "The practical response is a short method review: sequence, expected mass, observed mass, chromatographic resolution and oxidation state. If any of those cannot be answered, the certificate is incomplete for the intended use.",
    ], """<table class="data-table">
<thead><tr><th>Mistake</th><th>Consequence</th><th>Correction</th></tr></thead>
<tbody>
<tr><td>Generic method</td><td>Poor resolution</td><td>Develop for the sequence</td></tr>
<tr><td>Unassigned MS</td><td>Weak identity</td><td>Charge states/deconvolution</td></tr>
<tr><td>Ignoring Cys</td><td>Oxidation missed</td><td>State reduced/oxidised form</td></tr>
<tr><td>Lot mismatch</td><td>Wrong record</td><td>Match COA to lot</td></tr>
</tbody></table>"""),
]

B2["mitochondrial-longevity-peptides"]["sections"] += [
    ("What to ask before ordering a mitochondrial peptide", [
        "Ask for the exact sequence and modification, the calculated mass, the observed mass and the lot number. For SS-31, confirm the D-forms and the amide. For Humanin, confirm the cysteine state. For MOTS-c and FOXO4-DRI, confirm the mass because the catalogue formula is not disclosed. If the supplier cannot answer these questions, the family label is not a specification.",
        "Ask whether the certificate is lot-specific and whether the chromatogram and MS are available. Ask how the product is stored and whether the shipping condition is supported by data. A mitochondrial research label does not replace these basic checks.",
    ], """<table class="data-table">
<thead><tr><th>Question</th><th>Why</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Sequence/modification?</td><td>Identity</td><td>COA</td></tr>
<tr><td>Mass?</td><td>MS assignment</td><td>MS</td></tr>
<tr><td>Cysteine state?</td><td>Humanin stability</td><td>COA</td></tr>
<tr><td>Lot-specific?</td><td>Traceability</td><td>COA/label</td></tr>
</tbody></table>"""),
]

B2["mitochondrial-longevity-peptides"]["sections"] += [
    ("A note on evidence language", [
        "When a study is described, the model and endpoint should be stated: cell type, animal species, intervention duration and measured outcome. A sentence such as “SS-31 improves mitochondrial function” is too broad; a sentence such as “SS-31 was studied in a specific cell or animal model with a defined mitochondrial endpoint” is more accurate. The same discipline applies to MOTS-c, FOXO4-DRI and Humanin.",
        "This is not a limitation unique to these peptides, but the longevity framing makes it especially important. A catalogue should preserve the distinction between a mechanism, a model result and a clinical outcome.",
    ], """<table class="data-table">
<thead><tr><th>Weak wording</th><th>Better wording</th></tr></thead>
<tbody>
<tr><td>“Improves mitochondria”</td><td>“Studied in a defined mitochondrial model”</td></tr>
<tr><td>“Anti-aging”</td><td>“Preclinical aging research”</td></tr>
<tr><td>“Proven”</td><td>“Reported in a specific study”</td></tr>
</tbody></table>"""),
]

B2["mitochondrial-longevity-peptides"]["sections"].append(("Selected literature and search routes", ["These are starting points for primary and review literature, not proof that a study applies to the catalogue material."], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=SS-31+elamipretide" target="_blank" rel="noopener">PubMed search: SS-31/elamipretide</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=MOTS-c" target="_blank" rel="noopener">PubMed search: MOTS-c</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=humanin+peptide" target="_blank" rel="noopener">PubMed search: humanin</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=FOXO4-DRI" target="_blank" rel="noopener">PubMed search: FOXO4-DRI</a></li>
</ul>"""))
