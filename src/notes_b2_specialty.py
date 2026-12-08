# -*- coding: utf-8 -*-
"""B2 specialty actives rewrite."""

B2_SPECIALTY = {
    "specialty-actives-small-molecules": {
        "slug": "specialty-actives-small-molecules",
        "kicker": "Specialty actives",
        "title": "Specialty Actives and Small Molecules: Chemistry, Assay and Handling",
        "h1": "Specialty actives and small molecules: a technical reference",
        "description": "A technical reference to glutathione, AICAR, 5-Amino-1MQ, TMG, ergothioneine, R-lipoic acid, curcumin, CoQ10 and CBD: chemistry, assay and handling.",
        "summary": "Nine catalogue actives are grouped here for sourcing convenience, but they belong to different chemical classes. This note explains classification, analytical options, solubility and evidence boundaries.",
        "rich": True,
        "intro": [
            "A catalogue may place glutathione, AICAR, 5-Amino-1MQ, TMG, ergothioneine, R-lipoic acid, curcumin, CoQ10 and CBD in one “specialty actives” category. That is merchandising, not chemistry. Only glutathione is a peptide; the others include a betaine, an amino-acid derivative, a disulfide fatty acid, a polyphenol, a quinone, a nucleoside analogue, a small-molecule inhibitor and a cannabinoid.",
            "This reference explains why classification matters for identity, assay, solubility and handling. It is written for buyers comparing specifications, not for consumers seeking a health claim. These are research materials, not medicines or retail supplements.",
        ],
        "sections": [
            ("Chemical classification first", [
                "Glutathione is a tripeptide, γ-L-glutamyl-L-cysteinylglycine, CAS 70-18-8, formula C10H17N3O6S and MW 307.32 Da. Its cysteine thiol is central to redox chemistry and analysis. AICAR is a nucleoside analogue, CAS 2627-69-2, formula C9H14N4O5, MW 258.23 Da. 5-Amino-1MQ is a quinolinium small molecule, CAS 42464-96-0, formula C10H11IN2, MW 286.11 Da; the iodide is part of the identity.",
                "TMG is trimethylglycine, a betaine, CAS 107-43-7, formula C5H11NO2, MW 117.15 Da. Ergothioneine is a thiohistidine amino-acid derivative, CAS 497-30-3, formula C9H15N3O2S, MW 229.30 Da. R-Lipoic acid is a disulfide-containing fatty acid, CAS 1200-22-2, formula C8H14O2S2, MW 206.33 Da.",
                "Curcumin is a polyphenol, CAS 458-37-7, formula C21H20O6, MW 368.38 Da. CoQ10 is a benzoquinone, CAS 303-98-0, formula C59H90O4, MW 863.34 Da. CBD is a cannabinoid, CAS 13956-29-1, formula C21H30O2, MW 314.46 Da. None of these should be described as a peptide.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Chemical class</th><th>CAS</th><th>Formula</th><th>MW</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Tripeptide</td><td>70-18-8</td><td>C10H17N3O6S</td><td>307.32 Da</td></tr>
<tr><td>AICAR</td><td>Nucleoside analogue</td><td>2627-69-2</td><td>C9H14N4O5</td><td>258.23 Da</td></tr>
<tr><td>5-Amino-1MQ</td><td>Quinolinium small molecule</td><td>42464-96-0</td><td>C10H11IN2</td><td>286.11 Da</td></tr>
<tr><td>TMG</td><td>Betaine</td><td>107-43-7</td><td>C5H11NO2</td><td>117.15 Da</td></tr>
<tr><td>Ergothioneine</td><td>Thiohistidine derivative</td><td>497-30-3</td><td>C9H15N3O2S</td><td>229.30 Da</td></tr>
<tr><td>R-Lipoic acid</td><td>Disulfide fatty acid</td><td>1200-22-2</td><td>C8H14O2S2</td><td>206.33 Da</td></tr>
<tr><td>Curcumin</td><td>Polyphenol</td><td>458-37-7</td><td>C21H20O6</td><td>368.38 Da</td></tr>
<tr><td>CoQ10</td><td>Quinone</td><td>303-98-0</td><td>C59H90O4</td><td>863.34 Da</td></tr>
<tr><td>CBD</td><td>Cannabinoid</td><td>13956-29-1</td><td>C21H30O2</td><td>314.46 Da</td></tr>
</tbody></table>"""),
            ("Glutathione, AICAR and 5-Amino-1MQ", [
                "Glutathione exists as reduced GSH and oxidised GSSG. The catalogue product is the reduced form. The thiol oxidises readily, so the method should distinguish GSH from GSSG and thiol adducts. A total glutathione assay may not report the reduced form specifically.",
                "AICAR is a nucleoside analogue that is phosphorylated intracellularly to ZMP. The catalogue material is the parent nucleoside. Identity should be confirmed by mass and UV, and purity by HPLC. The biological literature does not make the raw material an approved drug.",
                "5-Amino-1MQ is a quinolinium salt with an iodide counter-ion. The counter-ion is part of the mass and should be stated. A certificate reporting only the cation may not account for the full formula. Its method should suit a charged aromatic salt.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Identity issue</th><th>Assay issue</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>GSH vs GSSG</td><td>Reduced-form specificity</td></tr>
<tr><td>AICAR</td><td>Parent nucleoside</td><td>HPLC/UV or MS</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide salt</td><td>Cation/counter-ion</td></tr>
</tbody></table>"""),
            ("TMG, ergothioneine and R-lipoic acid", [
                "TMG is a small, water-soluble betaine with no peptide sequence. Its form may be anhydrous or a hydrate, and the water content affects the mass calculation. Ergothioneine is a sulfur-containing amino-acid derivative with thione/thiol tautomerism; its redox behaviour matters analytically. R-Lipoic acid is a disulfide fatty acid, and the R isomer is not the same as the racemic mixture.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Form question</th><th>Analytical focus</th></tr></thead>
<tbody>
<tr><td>TMG</td><td>Anhydrous/hydrate</td><td>Assay and water</td></tr>
<tr><td>Ergothioneine</td><td>Thione/thiol form</td><td>Identity and oxidation</td></tr>
<tr><td>R-Lipoic acid</td><td>R vs racemic</td><td>Chiral purity</td></tr>
</tbody></table>"""),
            ("Curcumin, CoQ10 and CBD", [
                "Curcumin is a poorly soluble polyphenol. A “95% curcumin” product may contain several curcuminoids; the assay should state whether it measures curcumin or total curcuminoids. CoQ10 is a lipophilic quinone, and sample preparation is critical because it is light- and oxidation-sensitive. CBD is a cannabinoid with jurisdiction-specific restrictions; identity and the cannabinoid profile should be stated.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Solubility</th><th>Assay challenge</th><th>Regulatory note</th></tr></thead>
<tbody>
<tr><td>Curcumin</td><td>Poor aqueous</td><td>Curcumin vs curcuminoids</td><td>Use-specific</td></tr>
<tr><td>CoQ10</td><td>Lipophilic</td><td>Extraction/oxidation</td><td>Ingredient grade</td></tr>
<tr><td>CBD</td><td>Lipophilic</td><td>Cannabinoid profile</td><td>Jurisdiction-specific</td></tr>
</tbody></table>"""),
            ("Purity, content and assay", [
                "For all nine, HPLC area is not content. Water, counter-ion, residual solvent and non-UV-absorbing material are outside the area result. A 99% area can correspond to a lower net content if water or salt is present.",
                "The method should match the chemistry. Glutathione can be measured by HPLC or enzymatic assay; AICAR by HPLC/UV; 5-Amino-1MQ by ion-pair HPLC; TMG by HPLC or titration; ergothioneine by HPLC; R-lipoic acid by chiral HPLC; curcumin by HPLC; CoQ10 by HPLC with UV or electrochemical detection; CBD by HPLC or GC. The certificate should state the method, standard, sample preparation and basis.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Possible assay</th><th>Key question</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>HPLC/enzymatic</td><td>Reduced vs total</td></tr>
<tr><td>AICAR</td><td>HPLC/UV</td><td>Parent vs metabolite</td></tr>
<tr><td>5-Amino-1MQ</td><td>Ion-pair HPLC</td><td>Counter-ion included?</td></tr>
<tr><td>TMG</td><td>HPLC/titration</td><td>Hydrate form</td></tr>
<tr><td>R-Lipoic acid</td><td>Chiral HPLC</td><td>R vs racemic</td></tr>
<tr><td>Curcumin</td><td>HPLC</td><td>Curcumin vs total</td></tr>
<tr><td>CoQ10</td><td>HPLC/UV/EC</td><td>Extraction recovery</td></tr>
<tr><td>CBD</td><td>HPLC/GC</td><td>Other cannabinoids</td></tr>
</tbody></table>"""),
            ("Formulation and handling", [
                "The solubility profiles differ. Glutathione, AICAR, 5-Amino-1MQ and TMG are relatively polar; curcumin, CoQ10 and CBD are lipophilic; R-lipoic acid and ergothioneine have their own behaviour. A single vehicle cannot dissolve all nine.",
                "Oxidation is a recurring risk for glutathione, ergothioneine, R-lipoic acid and CoQ10. Light, oxygen and trace metals can change the material. A compatibility matrix should test the active alone, the placebo base, the base plus active and a stressed sample, with a matrix-validated assay.",
            ], """<table class="data-table">
<thead><tr><th>Risk</th><th>Products</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Oxidation</td><td>GSH, ergothioneine, lipoic acid, CoQ10</td><td>Light and oxygen protection</td></tr>
<tr><td>Poor solubility</td><td>Curcumin, CoQ10, CBD</td><td>Vehicle/particle size</td></tr>
<tr><td>Hydrolysis</td><td>AICAR, 5-Amino-1MQ</td><td>pH and moisture</td></tr>
<tr><td>Isomerisation</td><td>R-Lipoic acid</td><td>Chiral specification</td></tr>
</tbody></table>"""),
            ("Evidence boundaries", [
                "Each active has its own literature, from in vitro to human studies. A catalogue should not convert a mechanism or a small trial into a general health claim. Glutathione is studied in redox biology, AICAR in metabolic signalling, 5-Amino-1MQ in NNMT inhibition, TMG in methyl donation, ergothioneine in antioxidant transport, R-lipoic acid in redox chemistry, curcumin in polyphenol biology, CoQ10 in mitochondrial electron transport and CBD in cannabinoid signalling.",
                "These are different fields. The buyer should ask for the specific study and model, not a generic “anti-aging” statement. Regulatory status also differs; CBD is restricted in many jurisdictions, and curcumin/CoQ10 have different food, cosmetic and drug boundaries.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Research theme</th><th>Claim boundary</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Redox biology</td><td>Not a cure</td></tr>
<tr><td>AICAR</td><td>Metabolic signalling</td><td>Not approved drug</td></tr>
<tr><td>5-Amino-1MQ</td><td>NNMT inhibition</td><td>Preclinical</td></tr>
<tr><td>TMG</td><td>Methyl donation</td><td>Not a medicine</td></tr>
<tr><td>Ergothioneine</td><td>Antioxidant transport</td><td>Not a clinical claim</td></tr>
<tr><td>R-Lipoic acid</td><td>Redox chemistry</td><td>Not a drug</td></tr>
<tr><td>Curcumin</td><td>Polyphenol biology</td><td>Bioavailability limits</td></tr>
<tr><td>CoQ10</td><td>Mitochondrial redox</td><td>Not a cure</td></tr>
<tr><td>CBD</td><td>Cannabinoid signalling</td><td>Jurisdiction-specific</td></tr>
</tbody></table>"""),
            ("Sourcing checklist", [
                "Record the chemical name, CAS, formula, molecular weight, form, assay method, basis, water or solvent content, pack and intended use. For glutathione, confirm reduced form; for 5-Amino-1MQ, iodide; for R-lipoic acid, R isomer; for curcumin, curcuminoid profile; for CoQ10, assay method; for CBD, cannabinoid profile and jurisdiction.",
                "Ask for a lot-specific COA and a representative chromatogram. A generic certificate with no lot is not enough. Compare price per gram of active, not pack price, and record missing data before deciding.",
            ], """<table class="data-table">
<thead><tr><th>Product</th><th>Specific check</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Reduced form</td><td>COA/assay</td></tr>
<tr><td>AICAR</td><td>Parent nucleoside</td><td>MS/HPLC</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide salt</td><td>Formula/COA</td></tr>
<tr><td>TMG</td><td>Hydrate form</td><td>Water/assay</td></tr>
<tr><td>R-Lipoic acid</td><td>R isomer</td><td>Chiral HPLC</td></tr>
<tr><td>Curcumin</td><td>Curcuminoid profile</td><td>HPLC</td></tr>
<tr><td>CoQ10</td><td>Assay/extraction</td><td>COA/method</td></tr>
<tr><td>CBD</td><td>Cannabinoid profile</td><td>COA/jurisdiction</td></tr>
</tbody></table>"""),
        ],
        "products": ["glutathione", "aicar", "5-amino-1mq", "tmg", "ergothioneine", "r-lipoic-acid", "curcumin", "coq10", "cbd"],
        "faqs": [
            ("Are these products all peptides?", "No. Only glutathione is a peptide. The others include a betaine, an amino-acid derivative, a disulfide fatty acid, a polyphenol, a quinone, a nucleoside analogue, a small molecule and a cannabinoid."),
            ("Is glutathione a tripeptide?", "Yes. It is γ-L-glutamyl-L-cysteinylglycine, with a cysteine thiol central to its redox chemistry."),
            ("What is the difference between AICAR and 5-Amino-1MQ?", "AICAR is a nucleoside analogue; 5-Amino-1MQ is a quinolinium small molecule with an iodide counter-ion."),
            ("Why does the R-lipoic acid form matter?", "The R isomer is the natural configuration; the racemic mixture is a different material."),
            ("Does 99% HPLC mean 99% active content?", "No. Water, counter-ion and non-UV-absorbing material are outside the area result."),
            ("Are these products approved medicines?", "No. They are research materials, not approved drugs."),
            ("Is CBD regulated differently?", "Yes. CBD is controlled or restricted in many jurisdictions; confirm the destination rules."),
            ("What documents should accompany a lot?", "A lot COA, identity and assay method, chromatogram or MS, SDS and a matching label."),
        ],
        "related": ["glutathione-aicar-5-amino-1mq", "cbd-isolate-jurisdiction", "peptide-appearance-color", "peptide-solubility-reconstitution"],
    },
}

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"] += [
    ("Assay validation and sample preparation", [
        "A certificate can report a precise number from a method that was never validated in the sample matrix. For the specialty actives, the matrix matters: glutathione in a reduced/oxidised mixture, curcumin in an oil, CoQ10 in an emulsion, CBD in a cannabis extract, or 5-Amino-1MQ in a salt solution. A method transferred from a pure standard may not recover the active quantitatively.",
        "A basic validation should establish specificity, linearity, accuracy, precision and recovery in the intended matrix. For a raw material, the matrix may be simple, but the extraction still needs to be described. For a formulated product, the matrix is part of the method.",
        "The standard is another weak point. A glutathione standard that has oxidised, a curcumin standard that is not the same curcuminoid, or a CBD standard with a different purity will bias the result. The buyer should ask for the standard identity, purity and expiry, or for the certificate that traces it.",
    ], """<table class="data-table">
<thead><tr><th>Validation element</th><th>Question</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Specificity</td><td>Does the method separate related forms?</td><td>GSH vs GSSG, curcuminoids, cannabinoids</td></tr>
<tr><td>Recovery</td><td>Is the active extracted from the matrix?</td><td>Oils and emulsions can retain analyte</td></tr>
<tr><td>Linearity</td><td>Is the calibration range appropriate?</td><td>Assay accuracy</td></tr>
<tr><td>Standard</td><td>Identity, purity and expiry?</td><td>Bias</td></tr>
</tbody></table>"""),
    ("Solubility and vehicle selection", [
        "The nine actives fall into different solubility classes. Glutathione, AICAR, 5-Amino-1MQ and TMG are relatively polar; curcumin, CoQ10 and CBD are lipophilic; R-lipoic acid and ergothioneine have their own behaviour. A formulator should not start with a single vehicle and assume all nine will dissolve.",
        "For the polar actives, pH and ionic strength can change solubility and stability. For the lipophilic actives, the vehicle, particle size and emulsifier determine whether the material is dissolved, dispersed or suspended. A clear solution is not necessarily a stable solution; a uniform suspension is not necessarily a bioavailable one.",
        "A practical screening matrix should test the active at the intended concentration in water, in a co-solvent, in the placebo base and in the finished emulsion. The result should record appearance, particle size where relevant, assay and recovery. The matrix should be repeated after storage because solubility can change.",
    ], """<table class="data-table">
<thead><tr><th>Class</th><th>Examples</th><th>Vehicle question</th></tr></thead>
<tbody>
<tr><td>Polar</td><td>GSH, AICAR, 5-Amino-1MQ, TMG</td><td>pH, ionic strength</td></tr>
<tr><td>Lipophilic</td><td>Curcumin, CoQ10, CBD</td><td>Oil, emulsifier, particle size</td></tr>
<tr><td>Intermediate</td><td>Ergothioneine, R-lipoic acid</td><td>Co-solvent and pH</td></tr>
</tbody></table>"""),
    ("Supplier qualification for non-peptide actives", [
        "A supplier that is excellent for peptides may not be the best source for a botanical extract, a cannabinoid or a quinone. The documentation and the analytical methods are different. The buyer should ask whether the supplier manufactures or trades the material, and which laboratory performed the assay.",
        "For glutathione, ask about the reduced form and the oxidation control. For AICAR, ask about the parent nucleoside and the residual solvents. For 5-Amino-1MQ, ask about the iodide content. For curcumin, ask about the curcuminoid profile and the extraction solvent. For CoQ10, ask about the assay and the carrier. For CBD, ask about the cannabinoid profile and the jurisdiction.",
        "A generic COA with a single purity number is not enough. The buyer should compare the method, the standard and the lot. A lower price with a narrower document set is a different offer, not a better one.",
    ], """<table class="data-table">
<thead><tr><th>Product</th><th>Supplier question</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Reduced form and oxidation</td><td>COA/assay</td></tr>
<tr><td>AICAR</td><td>Parent and solvents</td><td>COA/GC</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide content</td><td>Formula/COA</td></tr>
<tr><td>Curcumin</td><td>Curcuminoid profile</td><td>HPLC</td></tr>
<tr><td>CoQ10</td><td>Assay and carrier</td><td>COA/method</td></tr>
<tr><td>CBD</td><td>Profile and jurisdiction</td><td>COA/legal review</td></tr>
</tbody></table>"""),
    ("Stability and packaging", [
        "The stability risks differ by chemistry. Glutathione, ergothioneine, R-lipoic acid and CoQ10 are oxidation-sensitive; AICAR and 5-Amino-1MQ are hydrolysis-sensitive; curcumin is light-sensitive; CBD can degrade under light and heat. A single storage statement for all nine would be misleading.",
        "Packaging should match the risk. Amber glass or opaque plastic for light-sensitive materials, an inert atmosphere or a desiccant for oxidation/moisture-sensitive materials, and a container that limits headspace for hygroscopic powders. The label should state the lot, the form and the storage condition.",
        "A stability protocol should include the active in the intended package, not only in a generic vial. The analytical panel should measure the specific form; a total assay may miss a shift from reduced to oxidised glutathione or from one curcuminoid to another.",
    ], """<table class="data-table">
<thead><tr><th>Risk</th><th>Products</th><th>Packaging control</th></tr></thead>
<tbody>
<tr><td>Oxidation</td><td>GSH, ergothioneine, lipoic acid, CoQ10</td><td>Inert gas, amber, low oxygen</td></tr>
<tr><td>Hydrolysis</td><td>AICAR, 5-Amino-1MQ</td><td>Dry, sealed, controlled temperature</td></tr>
<tr><td>Light</td><td>Curcumin, CBD</td><td>Opaque packaging</td></tr>
<tr><td>Moisture</td><td>Polar actives</td><td>Desiccant, tight closure</td></tr>
</tbody></table>"""),
]

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"] += [
    ("Lot release and documentation for non-peptide actives", [
        "A non-peptide active should not be released on a peptide template. The certificate should identify the chemical name, CAS, formula, form and assay method, and should state the basis. For glutathione, the reduced/oxidised status is part of the identity. For 5-Amino-1MQ, the iodide is part of the formula. For R-lipoic acid, the isomeric form is part of the specification.",
        "The lot record should include the chromatogram or spectrum, the standard used and the calculation. A certificate that reports a result without a method is not auditable, even if the number looks acceptable. The buyer should also check the pack and the label against the quotation.",
        "If the material is a botanical extract or a cannabinoid, the profile is part of the identity. A single marker compound may not describe the material. The buyer should ask for the full profile and the jurisdiction review.",
    ], """<table class="data-table">
<thead><tr><th>Product</th><th>Release-specific field</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Reduced/oxidised</td><td>Assay/chromatogram</td></tr>
<tr><td>AICAR</td><td>Parent nucleoside</td><td>MS/HPLC</td></tr>
<tr><td>5-Amino-1MQ</td><td>Iodide</td><td>Formula/COA</td></tr>
<tr><td>R-Lipoic acid</td><td>R isomer</td><td>Chiral HPLC</td></tr>
<tr><td>Curcumin</td><td>Curcuminoid profile</td><td>HPLC</td></tr>
<tr><td>CBD</td><td>Cannabinoid profile</td><td>COA/legal</td></tr>
</tbody></table>"""),
]

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"] += [
    ("Common mistakes when comparing these nine actives", [
        "The first mistake is to call all nine peptides. The second is to compare a 99% HPLC result from one product with a 99% assay from another. The third is to ignore the form: a hydrate, a salt or an isomer changes the mass and the specification.",
        "A fourth mistake is to assume a single vehicle will dissolve all nine. A fifth is to ignore the regulatory status of CBD or the grade of a cosmetic active. The buyer should compare identity, form, assay basis, pack and intended use, not only the headline purity.",
        "A useful comparison sheet has one row per product and columns for chemical class, CAS, form, assay, water/solvent, pack and use boundary. That sheet makes the differences visible and prevents a false like-for-like comparison.",
    ], """<table class="data-table">
<thead><tr><th>Mistake</th><th>Correction</th></tr></thead>
<tbody>
<tr><td>All are peptides</td><td>Classify each chemically</td></tr>
<tr><td>Purity = assay</td><td>Ask for method and basis</td></tr>
<tr><td>Form ignored</td><td>Record salt/hydrate/isomer</td></tr>
<tr><td>One vehicle</td><td>Screen solubility</td></tr>
<tr><td>CBD like any powder</td><td>Jurisdiction review</td></tr>
</tbody></table>"""),
]

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"] += [
    ("A short buyer checklist", [
        "For each active, confirm the chemical name and class, the CAS, the formula, the form, the assay method and basis, the water or solvent result, the pack and the intended use. For glutathione, confirm the reduced form. For 5-Amino-1MQ, confirm the iodide. For R-lipoic acid, confirm the R isomer. For curcumin, confirm the curcuminoid profile. For CoQ10, confirm the assay method. For CBD, confirm the cannabinoid profile and the jurisdiction.",
        "Ask for a lot-specific COA and a representative chromatogram. A generic certificate is not enough. Compare the price per gram of active and record the missing documents. A product with a lower headline purity but a more complete identity and assay package may be the better technical choice.",
    ], """<table class="data-table">
<thead><tr><th>Check</th><th>Question</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Class</td><td>Peptide or non-peptide?</td><td>Chemical class</td></tr>
<tr><td>Form</td><td>Salt/hydrate/isomer?</td><td>COA</td></tr>
<tr><td>Assay</td><td>Method and basis?</td><td>COA</td></tr>
<tr><td>Pack</td><td>Price per active gram?</td><td>Quote</td></tr>
<tr><td>Use</td><td>Research/cosmetic/food?</td><td>Label/terms</td></tr>
</tbody></table>"""),
]

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"].append(("A final comparison rule", ["Do not compare a peptide purity result with a non-peptide assay result as if they were the same measurement. Compare the identity, the form, the method and the basis first. A lower number from a more specific method can be more useful than a higher number from a generic one."]))

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"][-1][1][0] += " The same rule applies to pack size: a larger pack with a lower price per gram is not automatically better if the material cannot be used within its stability window or if the documentation does not cover the intended use."

B2_SPECIALTY["specialty-actives-small-molecules"]["sections"].append(("Selected literature and search routes", ["These links are search routes for the individual actives; they do not establish a clinical claim for any catalogue product."], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=glutathione+review" target="_blank" rel="noopener">PubMed search: glutathione review</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=AICAR+metabolic" target="_blank" rel="noopener">PubMed search: AICAR metabolic</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=5-amino-1MQ" target="_blank" rel="noopener">PubMed search: 5-Amino-1MQ</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=cannabidiol+review" target="_blank" rel="noopener">PubMed search: cannabidiol review</a></li>
</ul>"""))
