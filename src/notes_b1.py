# -*- coding: utf-8 -*-
"""B1: full rewrites of the first five product-family Research Notes."""

B1 = {}

B1["bpc-157-tb-500-repair-peptides"] = {
    "slug": "bpc-157-tb-500-repair-peptides",
    "kicker": "Repair peptide reference",
    "title": "BPC-157 and TB-500: A Technical Reference for Repair Peptide Buyers",
    "h1": "BPC-157 and TB-500: identity, analysis and sourcing",
    "description": "A technical comparison of BPC-157 and TB-500: sequences, CAS records, HPLC/MS release, evidence limits, blend control and buyer documents.",
    "summary": "BPC-157 and TB-500 are different peptides with different lengths, sequences and analytical risks. This reference separates molecular identity from preclinical claims and shows how to specify, analyse and document each material.",
    "rich": True,
    "intro": [
        "BPC-157 and TB-500 are often marketed together as “repair peptides”, but that phrase is a catalogue convenience, not a chemical classification. BPC-157 is a synthetic 15-residue peptide; TB-500 is a synthetic, acetylated peptide based on the thymosin β4 sequence. They differ in mass, charge, stability and analytical behaviour, and a certificate written for one cannot be used to release the other.",
        "This reference is written for laboratory buyers, formulation scientists and QA reviewers who need to compare the two molecules without collapsing them into a single product category. It covers identity, analytical control, evidence boundaries, blend design and the documents that should accompany a lot. It does not provide dosing, medical advice or a claim that either peptide treats a disease.",
    ],
    "sections": [
        ("What the two molecules actually are", [
            "BPC-157 is listed in the catalogue as a 15-amino-acid peptide with the sequence Gly-Glu-Pro-Pro-Pro-Gly-Lys-Pro-Ala-Asp-Asp-Ala-Gly-Leu-Val, CAS 137525-51-0, formula C62H98N16O22 and a calculated molecular weight of 1419.53 Da. The sequence is short enough to be defined completely, but it contains multiple proline residues, which affect both conformation and chromatographic behaviour. A buyer should treat the full sequence, not the three-letter name, as the primary identity.",
            "TB-500 is listed as an acetylated 43-residue peptide with the sequence Ac-SDKPDMAEIEKFDKSKLKKTETQEKNPLPSKETIEQEKQAGES, CAS 77591-33-4, formula C212H350N56O78S and a calculated molecular weight of 4963.44 Da. It is commonly described as a thymosin β4 fragment, but the catalogue sequence is the reference for the exact product being sold. The N-terminal acetyl group is part of the identity, not a decorative modification, and should be stated on the COA.",
            "The size difference matters operationally. BPC-157 is a small peptide that can be characterised with a straightforward reverse-phase method and a low-charge-state MS spectrum. TB-500 is a much larger, highly charged peptide; its MS spectrum is more complex and its chromatographic retention is more sensitive to ion pairing, column choice and gradient. A laboratory that transfers a BPC-157 method directly to TB-500 should expect to redevelop it.",
        ], """<table class="data-table">
<thead><tr><th>Identifier</th><th>BPC-157</th><th>TB-500</th><th>Buyer implication</th></tr></thead>
<tbody>
<tr><td>Chemical class</td><td>Synthetic pentadecapeptide</td><td>Acetylated 43-residue peptide</td><td>Different methods and release criteria</td></tr>
<tr><td>Sequence</td><td>GEPPPGKPADDAGLV</td><td>Ac-SDKPDMAEIEKFDKSKLKKTETQEKNPLPSKETIEQEKQAGES</td><td>Sequence must appear on the COA</td></tr>
<tr><td>CAS</td><td>137525-51-0</td><td>77591-33-4</td><td>Registry identity is not a purity result</td></tr>
<tr><td>Formula</td><td>C62H98N16O22</td><td>C212H350N56O78S</td><td>Mass balance and salt form matter</td></tr>
<tr><td>Calculated MW</td><td>1419.53 Da</td><td>4963.44 Da</td><td>MS charge states differ</td></tr>
</tbody></table>"""),
        ("Why the name is not the specification", [
            "Both names travel through a market with many synonyms. BPC-157 may appear as body protection compound, pentadecapeptide BPC 157 or BPC 157; TB-500 may appear as thymosin beta-4 fragment, TB4 or TB-500. A buyer should ask for the sequence, the N- and C-terminal modifications, the counter-ion and the calculated mass, not only the trade name. Two products with the same name can differ by a truncation, an acetyl group or a salt and still look similar on a certificate.",
            "The catalogue identity can be checked against the sequence and the MS result. A single HPLC peak at the expected retention time is not proof of sequence. A mass spectrum that contains the expected molecular ion is stronger identity evidence, but it still does not prove that every residue is in the right order; tandem MS orEdman sequencing may be needed for a disputed sequence. For routine release, HPLC plus a matched MS result is a practical identity package; for a novel or disputed material, the buyer should ask for more.",
            "The salt form is another identity variable. The catalogue describes lyophilized acetate salts for many products, but the actual counter-ion should be stated for the lot. Acetate, trifluoroacetate and sodium forms have different masses and different behaviour in solution. If a method or a biological assay is sensitive to the counter-ion, the COA should report it rather than leaving the buyer to assume.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Weak answer</th><th>Strong answer</th></tr></thead>
<tbody>
<tr><td>What is it?</td><td>“BPC-157, 99%”</td><td>Full sequence, modifications, CAS, formula and calculated mass</td></tr>
<tr><td>What is the salt?</td><td>“Lyophilized powder”</td><td>Acetate or other counter-ion, with the lot result</td></tr>
<tr><td>How was identity confirmed?</td><td>“HPLC”</td><td>HPLC plus ESI-MS with observed charge states, or additional sequencing</td></tr>
<tr><td>Is the document lot-specific?</td><td>“COA available”</td><td>Lot number, release date and result tied to the quoted pack</td></tr>
</tbody></table>"""),
        ("HPLC and MS: what each method can establish", [
            "Reverse-phase HPLC answers a separation question: how much of the UV-absorbing material elutes in the target peak under the stated method. It can detect truncated sequences, oxidation products and other impurities only if the method resolves them. A purity figure of 99% by area does not mean that 99% of the powder is the target peptide. Water, counter-ion, residual solvent and non-UV-absorbing material are outside the area percentage.",
            "ESI-MS answers an identity question: does the observed mass match the expected mass? For BPC-157, the expected singly or multiply charged ions can be calculated from the sequence. For TB-500, the larger molecule produces a charge envelope; the deconvoluted mass is more useful than a single m/z peak. The MS should state the expected and observed mass and the adducts or charge states used for the assignment.",
            "The two methods should be read together. A 99% HPLC peak with the wrong mass is an identity failure. A correct mass with a broad or split peak is a purity or stability question. A COA that reports only “HPLC 99%” and “MS confirmed” without the chromatogram, method or observed mass gives the buyer little to audit.",
            "For TB-500, acetylation and oxidation are practical risks. The N-terminal acetyl group changes the mass and should be included in the expected value. Methionine and other oxidisable residues can produce later-eluting or earlier-eluting peaks depending on the method. For BPC-157, the multiple prolines can produce closely related conformational or truncated peaks; a method that resolves the main peak from the nearest impurity is more informative than a generic gradient.",
        ], """<table class="data-table">
<thead><tr><th>Method</th><th>Establishes</th><th>Does not establish</th><th>What to request</th></tr></thead>
<tbody>
<tr><td>RP-HPLC</td><td>Relative area of the target peak and visible impurities</td><td>Net peptide content, water, counter-ion or invisible impurities</td><td>Column, gradient, wavelength, integration and system suitability</td></tr>
<tr><td>ESI-MS</td><td>Mass identity and some modifications</td><td>Purity, sequence order or biological activity</td><td>Expected mass, observed mass, charge states and deconvolution</td></tr>
<tr><td>Water content</td><td>Moisture in the lot</td><td>Peptide purity</td><td>Method, sample size and result</td></tr>
<tr><td>Counter-ion</td><td>Salt form</td><td>Sequence identity</td><td>Method and result for the lot</td></tr>
</tbody></table>"""),
        ("Evidence map: preclinical work is not a human claim", [
            "BPC-157 has a substantial preclinical literature, including rodent models of gastrointestinal, musculoskeletal and vascular injury. Reviews collate these findings, but the existence of a rodent study does not establish a human therapeutic effect, a dose or a safety margin. The correct way to describe the evidence is by model and endpoint, not by repeating “repair” as if it were a clinical result.",
            "TB-500 has a separate literature derived from thymosin β4 biology. Thymosin β4 is an actin-binding protein with roles in cell migration and tissue repair, and the peptide fragment has been studied in preclinical wound and musculoskeletal models. The fragment is not the whole protein, and the catalogue product is not an approved drug. Human data for the exact TB-500 sequence are limited; a buyer should not treat a preclinical study of a related protein as proof of the fragment's clinical effect.",
            "This evidence distinction is not a marketing detail. It determines what a technical article, label or sales page may say. A page can state that a peptide has been studied in a model; it should not state that the product treats a condition. For a B2B buyer, the useful question is whether the specification and the lot records support the intended laboratory use, not whether a paper title contains the molecule name.",
        ], """<table class="data-table">
<thead><tr><th>Evidence level</th><th>BPC-157</th><th>TB-500</th><th>Allowed wording</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Cell and tissue studies</td><td>Cell migration and repair studies</td><td>“Studied in vitro”</td></tr>
<tr><td>Animal</td><td>Rodent injury models</td><td>Preclinical wound and musculoskeletal models</td><td>“Preclinical findings”</td></tr>
<tr><td>Human</td><td>Limited; not an approved drug</td><td>Limited for the exact fragment</td><td>“Human evidence is limited”</td></tr>
<tr><td>Regulatory</td><td>Not approved as a medicine</td><td>Not approved as a medicine</td><td>Research-use only</td></tr>
</tbody></table>"""),
        ("The BPC-157/TB-500 blend is a third product", [
            "A blend is not the sum of two certificates. The catalogue lists a 1:1 BPC-157/TB-500 blend with no single CAS and no single molecular weight. Its identity is the component set, the ratio and the fill. A blend COA should identify each component, state the ratio and the fill weight, and provide component-level analytical records or a validated blend method.",
            "Homogeneity is the central manufacturing question. Two lyophilized peptides can differ in particle size, density and hygroscopicity; mixing them does not guarantee that every vial contains the same ratio. A buyer should ask how homogeneity was assessed, how the fill was controlled and whether the release method samples the blend or only the individual components.",
            "Analytically, the blend is harder than either single peptide. A single RP-HPLC method may not resolve all components; MS can confirm each mass but not the ratio; copper-containing components add another detection problem. The practical release package combines a component-specific identity record, a ratio or content method, a fill check and a documented mixing process.",
        ], """<table class="data-table">
<thead><tr><th>Blend question</th><th>Evidence to request</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Components</td><td>Identity of each peptide and its mass</td><td>Confirms what is in the blend</td></tr>
<tr><td>Ratio</td><td>Mass or content ratio with method</td><td>Defines the product, not just the label</td></tr>
<tr><td>Homogeneity</td><td>Mixing and sampling procedure</td><td>Supports uniformity across vials</td></tr>
<tr><td>Fill</td><td>Fill weight and tolerance</td><td>Connects the label to the vial</td></tr>
<tr><td>Release</td><td>Component or blend-specific results</td><td>Supports the lot decision</td></tr>
</tbody></table>"""),
        ("Buyer specification and documentation checklist", [
            "For either single peptide, the purchase specification should state the sequence, modifications, CAS where available, formula, calculated mass, salt form, purity method, water-content limit and pack configuration. For TB-500, the acetyl group and the 43-residue sequence should be explicit. For BPC-157, the 15-residue sequence and the absence of a disulfide should be explicit. A specification that only says “BPC-157 99%” is underspecified.",
            "The lot package should include a lot-specific COA, the HPLC chromatogram with method and integration, the MS spectrum with observed and expected mass, the SDS and the label. The label should carry the product name, sequence or code, fill, lot, storage condition and research-use statement. The COA, label and quotation should agree on the SKU.",
            "For a first order, compare the documents before using the material. If the COA has no lot number, if the MS has no observed mass, or if the label does not match the quoted pack, pause and ask for a correction. A supplier that can resolve the discrepancy in writing is more useful than one that offers a discount to close the order.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>BPC-157</th><th>TB-500</th><th>Blend</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>15 aa, explicit</td><td>43 aa, acetylated</td><td>Both components</td></tr>
<tr><td>CAS</td><td>137525-51-0</td><td>77591-33-4</td><td>No single CAS</td></tr>
<tr><td>MS</td><td>Observed mass and charge states</td><td>Deconvoluted mass and charge envelope</td><td>Each component</td></tr>
<tr><td>Purity</td><td>HPLC method and area</td><td>HPLC method and area</td><td>Component or blend method</td></tr>
<tr><td>Pack</td><td>Fill, vial count, label</td><td>Fill, vial count, label</td><td>Ratio, fill, homogeneity</td></tr>
</tbody></table>"""),
        ("What to verify before comparing price", [
            "Price comparison is meaningful only after the unit, pack and document set are normalised. A 5 mg vial, a 10 mg vial and a 10-vial kit are different units. A quote that excludes MS, SDS or shipping is not the same scope as one that includes them. For a blend, the total milligram weight is not enough; the component ratio and the fill determine what is actually being bought.",
            "A practical comparison sheet should record the product, sequence, CAS or “not assigned”, formula, mass, salt, purity method, water result, pack, MOQ, documentation, lead time and Incoterm. The sheet should also record what was not provided. Missing fields are findings, not neutral blanks.",
        ], """<table class="data-table">
<thead><tr><th>Comparison field</th><th>Example entry</th><th>Why it changes the comparison</th></tr></thead>
<tbody>
<tr><td>Unit</td><td>mg per vial or mg per kit</td><td>Prevents a false price per milligram</td></tr>
<tr><td>Identity</td><td>Sequence plus CAS or “not assigned”</td><td>Prevents a name-only match</td></tr>
<tr><td>Analytical scope</td><td>HPLC, MS, water, counter-ion</td><td>Different testing scope, different cost</td></tr>
<tr><td>Documentation</td><td>Lot COA, chromatogram, MS, SDS</td><td>Documents are part of the product</td></tr>
<tr><td>Delivery</td><td>Incoterm and lead time</td><td>Changes the landed cost</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "tb-500", "bpc-157-tb-500-blend"],
    "faqs": [
        ("Are BPC-157 and TB-500 the same peptide?", "No. BPC-157 is a 15-residue peptide; TB-500 is an acetylated 43-residue peptide based on thymosin β4. They have different sequences, masses and analytical methods."),
        ("What is the CAS number of BPC-157?", "The catalogue lists CAS 137525-51-0 for BPC-157. The CAS is an identity reference, not a purity or safety result."),
        ("What is the CAS number of TB-500?", "The catalogue lists CAS 77591-33-4 for TB-500. Confirm the acetylated sequence and observed mass on the lot COA."),
        ("Does a 99% HPLC result mean 99% peptide content?", "No. HPLC area percentage is not the same as net peptide content. Water, counter-ion and non-UV-absorbing material are outside the area result."),
        ("Is the BPC-157/TB-500 blend a single substance?", "No. It is a multi-component blend with no single CAS or molecular weight. Its identity is the component set, ratio and fill."),
        ("Can TB-500 be analysed with a BPC-157 HPLC method?", "It should not be assumed. TB-500 is much larger and more charged; the column, gradient and MS method usually need to be redeveloped."),
        ("Are these products approved medicines?", "No. They are research materials supplied for laboratory use, not approved drugs, and no human dosing or medical claim is provided."),
        ("What documents should accompany a lot?", "A lot-specific COA, HPLC chromatogram with method, ESI-MS identity record, SDS and a label matching the quoted SKU and fill."),
    ],
    "related": ["bpc-157-specification", "glow-klow-peptide-blends", "peptide-coa-hplc-ms-reference", "read-esi-ms-peptide-spectrum"],
}

# The remaining four B1 articles are appended in the same module.

B1["nad-plus-nmn-raw-materials"] = {
    "slug": "nad-plus-nmn-raw-materials",
    "kicker": "Raw material reference",
    "title": "NAD+ and NMN Raw Materials: Identity, Assay, Stability and Batch Documentation",
    "h1": "NAD+ and NMN raw materials: identity, assay and stability",
    "description": "A technical reference for NAD+ and NMN raw materials: molecular identity, forms, assay, water content, stability, analytical methods and lot documentation.",
    "summary": "NAD+ and NMN are different nucleotides with different masses, forms and analytical questions. This note covers identity, assay, water, stability and batch documentation; pack procurement is handled separately.",
    "rich": True,
    "intro": [
        "NAD+ and NMN are often sold side by side as “NAD boosters”, but they are not the same raw material. NAD+ is a dinucleotide coenzyme; NMN is a mononucleotide precursor. They differ in mass, charge, stability and the analytical method needed to characterise them. A specification written for one cannot be used to release the other.",
        "This reference is for laboratory buyers, formulation teams and QA reviewers who need to evaluate the raw materials rather than a marketing claim. It covers identity, forms, assay, water content, analytical methods, stability and lot documentation. It does not provide human dosing, medical advice or a claim that either material treats a disease.",
    ],
    "sections": [
        ("Two related nucleotides, not two brands of one molecule", [
            "NAD+ is β-nicotinamide adenine dinucleotide, listed in the catalogue as CAS 53-84-9, formula C21H27N7O14P2 and a molecular weight of 663.43 Da. It contains an adenine nucleotide linked to a nicotinamide nucleotide through a pyrophosphate bridge. The molecule is polar, highly charged at neutral pH and sensitive to hydrolysis and moisture.",
            "NMN is β-nicotinamide mononucleotide, CAS 1094-61-7, formula C11H15N2O8P and a molecular weight of 334.22 Da. It contains a nicotinamide riboside linked to phosphate. It is smaller and less charged than NAD+, but it is still a polar, hygroscopic nucleotide. The two molecules are related biochemically but are not interchangeable as raw materials.",
            "The catalogue packaging reflects the difference in use: NAD+ is listed in milligram vial kits; NMN is listed in gram and kilogram packs. That packaging difference is a procurement fact, not a definition. A buyer should first confirm the molecular identity and the analytical specification, then decide on the pack format.",
        ], """<table class="data-table">
<thead><tr><th>Identifier</th><th>NAD+</th><th>NMN</th><th>Analytical implication</th></tr></thead>
<tbody>
<tr><td>Chemical class</td><td>Dinucleotide coenzyme</td><td>Mononucleotide</td><td>Different mass and charge</td></tr>
<tr><td>CAS</td><td>53-84-9</td><td>1094-61-7</td><td>Registry identity only</td></tr>
<tr><td>Formula</td><td>C21H27N7O14P2</td><td>C11H15N2O8P</td><td>Different UV and MS behaviour</td></tr>
<tr><td>MW</td><td>663.43 Da</td><td>334.22 Da</td><td>Different chromatographic retention</td></tr>
</tbody></table>"""),
        ("Forms, counter-ions and the mass that is actually weighed", [
            "A nucleotide raw material can be supplied as a free acid, a sodium salt, a disodium salt or another form. The form changes the molecular weight, the solubility and the number that should be used for a molar calculation. A buyer who compares “NAD+ 500 mg” with “NMN 500 mg” without knowing the form is comparing two different quantities.",
            "The catalogue should state the form, the counter-ion and the assay basis. If the COA reports a content on an as-is basis, the water and counter-ion are included in the mass. If it reports on a dried basis, the calculation is different. The buyer should ask which basis is used and whether the result is corrected for water.",
            "Hygroscopicity is a practical issue for both materials. A powder that absorbs water during weighing can change the apparent assay and the stability of the remaining stock. Weighing should be done quickly, in a controlled environment, with the container equilibrated and the unused material sealed. A “weigh what you need” instruction is not sufficient for a hygroscopic nucleotide.",
        ], """<table class="data-table">
<thead><tr><th>Form question</th><th>Why it matters</th><th>What to request</th></tr></thead>
<tbody>
<tr><td>Free acid or salt</td><td>Changes MW and charge</td><td>Exact form on the COA</td></tr>
<tr><td>Counter-ion</td><td>Changes mass and solubility</td><td>Identity and result</td></tr>
<tr><td>Assay basis</td><td>As-is versus dried</td><td>Calculation basis and water result</td></tr>
<tr><td>Hygroscopicity</td><td>Weighing and storage</td><td>Handling instruction and packaging</td></tr>
</tbody></table>"""),
        ("Assay, purity and water are three different results", [
            "HPLC purity is a separation result. It tells the buyer how much of the UV-absorbing material sits in the target peak under the method. It does not tell the buyer the net content of NAD+ or NMN in the powder. Water, counter-ion, residual solvent and non-UV-absorbing material are outside the area percentage.",
            "Assay or content is a quantitative result. It can be determined by HPLC against a reference standard, by UV absorbance, by enzymatic assay or by another validated method. The COA should state the method, the standard, the sample preparation and the calculation basis. An assay without a method is a number without a definition.",
            "Water content is especially important for lyophilized or spray-dried nucleotides. Karl Fischer titration is the usual method; the result should be reported with the sample size and the oven or direct-injection conditions. A water result above the specification can reduce the net content and affect stability, even if the HPLC purity remains high.",
            "A buyer should not accept a single “99%” number as a complete specification. The useful release package contains at least identity, assay, water and appearance, with the methods and the lot number. For a nucleotide, the identity result should include mass confirmation; a retention time alone is weak evidence for a small polar molecule.",
        ], """<table class="data-table">
<thead><tr><th>Result</th><th>Answers</th><th>Does not answer</th><th>Typical method</th></tr></thead>
<tbody>
<tr><td>HPLC purity</td><td>Relative peak area</td><td>Net content or water</td><td>RP-HPLC or ion-pair HPLC</td></tr>
<tr><td>Assay</td><td>Content against a standard</td><td>Identity by itself</td><td>HPLC, UV or enzymatic</td></tr>
<tr><td>Water</td><td>Moisture in the lot</td><td>Purity</td><td>Karl Fischer</td></tr>
<tr><td>Identity</td><td>Mass and structure</td><td>Content or purity</td><td>LC-MS, MS/MS, NMR where needed</td></tr>
</tbody></table>"""),
        ("Analytical methods for NAD+ and NMN", [
            "Both molecules are polar and ionisable, so conventional reverse-phase HPLC may give poor retention without ion pairing. A method may use an ion-pair reagent, a polar embedded column, HILIC or another approach. The COA should state the column, mobile phase, gradient, detection wavelength and injection volume so the result can be interpreted.",
            "NAD+ absorbs strongly in the UV region because of the adenine and nicotinamide chromophores. NMN also absorbs UV, but its spectrum and retention differ. A method developed for NAD+ should not be assumed to separate NMN and its related impurities. The buyer should ask whether the method has been checked for the specific molecule and for the expected degradation products.",
            "Mass spectrometry is useful for identity and for detecting modifications. For NAD+, the multiply charged ions and the pyrophosphate linkage can produce a complex spectrum; deconvolution is helpful. For NMN, the mass is smaller and the interpretation is simpler, but adducts and in-source fragmentation can still confuse a naive reading. A reported “MS confirmed” should include the observed mass and the adducts considered.",
            "Reference standards are the weak point in many nucleotide assays. A method calibrated with an impure standard will produce a precise but biased result. The buyer should ask for the standard's identity, purity and expiry, or for a certificate that states the standard source. If the supplier cannot describe the calibration, the assay is difficult to audit.",
        ], """<table class="data-table">
<thead><tr><th>Method</th><th>Strength</th><th>Limitation</th><th>Question for supplier</th></tr></thead>
<tbody>
<tr><td>Ion-pair HPLC</td><td>Retention of polar nucleotides</td><td>Ion-pair reagent can suppress MS</td><td>Is the method validated for the molecule?</td></tr>
<tr><td>HILIC</td><td>Polar separation</td><td>Mobile-phase sensitivity</td><td>Is the column and gradient stated?</td></tr>
<tr><td>LC-MS</td><td>Identity and impurities</td><td>Matrix and adduct effects</td><td>What masses and adducts were observed?</td></tr>
<tr><td>Karl Fischer</td><td>Water content</td><td>Sample handling</td><td>What sample size and method were used?</td></tr>
</tbody></table>"""),
        ("Stability: hydrolysis, moisture and temperature", [
            "Nucleotides are hydrolytically labile. The pyrophosphate bond in NAD+ and the phosphoribosyl linkage in NMN can be cleaved under inappropriate pH, temperature or moisture. The result may be a loss of the parent peak and the appearance of related compounds that the HPLC method may or may not resolve.",
            "Moisture is a major variable. A hygroscopic powder exposed to humid air can take up water, become sticky and degrade faster. The container, the desiccant and the opening procedure matter. A sealed vial equilibrated to room temperature before opening reduces condensation; a container opened repeatedly in a humid room increases it.",
            "The catalogue storage recommendation should be treated as a general instruction until a lot-specific stability study is available. A buyer should ask for the recommended storage condition, the proposed retest period and the evidence behind it. A statement such as “stable for 24 months” without a study design, time points and analytical results is a claim, not data.",
            "For formulation work, solution stability is a separate question. NAD+ and NMN in aqueous solution can degrade at different rates depending on pH, buffer, temperature and the presence of enzymes or microbes. A laboratory that prepares a stock solution should record the pH, buffer, concentration and storage time, and should not assume that a dry-powder shelf life applies to the solution.",
        ], """<table class="data-table">
<thead><tr><th>Variable</th><th>Risk</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Water</td><td>Hydrolysis, caking</td><td>Desiccant, sealed container, brief opening</td></tr>
<tr><td>pH</td><td>Phosphate or glycosidic cleavage</td><td>Buffer at a validated pH</td></tr>
<tr><td>Temperature</td><td>Faster degradation</td><td>-20 °C storage; avoid cycling</td></tr>
<tr><td>Light</td><td>Photodegradation</td><td>Amber or opaque packaging</td></tr>
<tr><td>Solution</td><td>Hydrolysis and microbial growth</td><td>Fresh preparation, filter, record time</td></tr>
</tbody></table>"""),
        ("Evidence boundaries: NAD+ biology is not a product claim", [
            "NAD+ is a central redox coenzyme and a substrate for enzymes that use it in signalling and protein modification. NMN is a precursor in the NAD+ biosynthetic pathway. These are established biochemical facts. They do not establish that a particular oral or topical product changes a clinical outcome.",
            "Human research on NAD+ precursors has grown, but the studies differ in compound, dose, duration, formulation and endpoint. Some trials measure NAD+ metabolites; others measure physical function or glucose metabolism. A buyer should not convert a biomarker change into a clinical claim, and a supplier should not present a small trial as proof of efficacy for all customers.",
            "For a B2B raw material, the useful evidence is the identity and stability of the material, not a promise about aging. The buyer should ask for the specification, the lot data and the intended-use boundary. If the material is sold for laboratory research, the label and the terms should say so.",
        ], """<table class="data-table">
<thead><tr><th>Statement</th><th>Status</th><th>Wording boundary</th></tr></thead>
<tbody>
<tr><td>NAD+ is a redox coenzyme</td><td>Established biochemistry</td><td>May state</td></tr>
<tr><td>NMN is a NAD+ precursor</td><td>Established pathway</td><td>May state</td></tr>
<tr><td>NMN raises NAD+ in humans</td><td>Studied, variable</td><td>Describe study and endpoint</td></tr>
<tr><td>NMN treats a disease</td><td>Not established by raw-material status</td><td>Do not claim</td></tr>
</tbody></table>"""),
        ("Procurement and lot documentation", [
            "A raw-material purchase should specify the molecule, form, assay basis, water limit, appearance, pack size and documentation. For NAD+, the form may be a free acid or a salt; for NMN, the form and purity should be explicit. The quotation should state whether the price is per vial, per gram or per kilogram and whether testing and shipping are included.",
            "The lot file should contain the COA, the analytical method, the water result, the identity record and the SDS. If a third-party report is provided, it should identify the sample, the method and the laboratory. A report that cannot be tied to the lot is a reference document, not a release record.",
            "Incoming inspection should check the label, the container, the appearance and the documents against the quotation. If the material is hygroscopic, open it in a controlled environment and record the weight and condition. A discrepancy should be resolved before the material is used in a study.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>NAD+</th><th>NMN</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>COA</td><td>Lot, form, assay, water</td><td>Lot, form, assay, water</td><td>Release record</td></tr>
<tr><td>Identity</td><td>Mass and UV</td><td>Mass and UV</td><td>Confirms molecule</td></tr>
<tr><td>Method</td><td>HPLC/LC-MS</td><td>HPLC/LC-MS</td><td>Makes result auditable</td></tr>
<tr><td>SDS</td><td>Handling and hazards</td><td>Handling and hazards</td><td>Laboratory safety</td></tr>
<tr><td>Pack label</td><td>Form, fill, lot, storage</td><td>Form, fill, lot, storage</td><td>Links pack to record</td></tr>
</tbody></table>"""),
    ],
    "products": ["nad-plus", "nmn", "aicar"],
    "faqs": [
        ("Are NAD+ and NMN the same raw material?", "No. NAD+ is a dinucleotide coenzyme; NMN is a mononucleotide precursor. They have different CAS records, masses and analytical methods."),
        ("What is the CAS number of NAD+?", "The catalogue lists CAS 53-84-9 for NAD+. Confirm the form and lot identity on the COA."),
        ("What is the CAS number of NMN?", "The catalogue lists CAS 1094-61-7 for NMN. The free acid and salt forms should be stated explicitly."),
        ("Does HPLC purity equal NAD+ or NMN content?", "No. HPLC area percentage is not the same as assay or net content. Water and counter-ion are outside the area result."),
        ("Why is water content important?", "Both materials are hygroscopic and hydrolytically labile. Water affects net mass, stability and the assay basis."),
        ("Can NAD+ and NMN be stored in solution?", "Solution stability is a separate question from dry-powder storage. pH, buffer, temperature and time should be validated for the intended solution."),
        ("Are NAD+ and NMN approved drugs?", "No. They are research materials in this catalogue, not approved medicines, and no human dosing or medical claim is provided."),
        ("What should a lot COA include?", "Identity, form, assay method and basis, water result, appearance, lot number and storage condition."),
    ],
    "related": ["nad-plus-nmn-bulk-selection", "hplc-purity-vs-peptide-content", "peptide-water-content", "lyophilized-peptide-storage-shipping"],
}

B1["bioregulator-peptide-reference"] = {
    "slug": "bioregulator-peptide-reference",
    "kicker": "Bioregulator reference",
    "title": "Bioregulator Peptides: A Technical Identity and Evidence Reference",
    "h1": "Bioregulator peptides: identity, analysis and evidence",
    "description": "A technical reference to sixteen short bioregulator peptides: sequences, CAS status, molecular weights, analytical control, evidence limits and sourcing.",
    "summary": "The bioregulator catalogue contains sixteen short peptides that share a research tradition but not a single mechanism or specification. This reference separates sequence identity from family claims and gives buyers a comparable record for each molecule.",
    "rich": True,
    "intro": [
        "The term “bioregulator peptide” is used in this catalogue for a group of short synthetic peptides, many of them tri- or tetrapeptides, that have been studied in tissue-specific and aging-related research. The label is a research tradition, not a formal chemical class. The molecules do not share a single receptor, mechanism or regulatory status.",
        "That matters for sourcing. A buyer who treats the group as one ingredient may accept a certificate that names a family but does not identify the sequence. This reference gives each catalogue molecule a separate identity record and explains how to compare them without turning the family into a generic claim.",
    ],
    "sections": [
        ("What the family label does and does not mean", [
            "A bioregulator peptide, as the term is used here, is a short synthetic peptide studied for a proposed tissue- or cell-specific effect. The catalogue includes KED, AED, EDP and related sequences. Some have public CAS numbers; some do not. Some have been studied in rodent models; human evidence is limited for most.",
            "The family label does not establish a shared mechanism. A tripeptide with a KED motif and a tetrapeptide with an AEDP motif are different molecules with different masses and charges. They may be studied in related research areas, but they should be specified, analysed and documented individually.",
            "The label also does not establish a therapeutic claim. These are research materials, not approved medicines. The useful buyer question is whether the sequence, purity, counter-ion and lot record match the intended laboratory use.",
        ], """<table class="data-table">
<thead><tr><th>Term</th><th>What it means here</th><th>What it does not mean</th></tr></thead>
<tbody>
<tr><td>Bioregulator</td><td>A short peptide studied in tissue-specific research</td><td>A single mechanism or drug class</td></tr>
<tr><td>Family</td><td>A catalogue grouping</td><td>Interchangeable specifications</td></tr>
<tr><td>Research peptide</td><td>A material for laboratory study</td><td>An approved medicine</td></tr>
</tbody></table>"""),
        ("Sixteen molecules, sixteen identity records", [
            "The table below uses the catalogue sequences and masses. Where a public CAS is not listed, the identity should be controlled by the sequence, the calculated mass and the lot-specific MS record. A name-only certificate is not sufficient for a peptide with no public registry entry.",
            "The sequences are short, but small differences matter. KED, KEDG, KEDP, KEDA and KEDW are not variants of one product; they differ by the C-terminal residue and therefore by mass, charge and chromatographic behaviour. AED, AEDR and AEDP are likewise distinct. The buyer should record the exact sequence and not accept a family name as a substitute.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Sequence</th><th>CAS</th><th>Formula</th><th>MW</th></tr></thead>
<tbody>
<tr><td>Cortagen</td><td>AEDP</td><td>335591-03-2</td><td>C17H26N4O9</td><td>430.45 Da</td></tr>
<tr><td>Livagen</td><td>KEDA</td><td>433257-50-2</td><td>C18H31N5O9</td><td>461.52 Da</td></tr>
<tr><td>Crystagen</td><td>EDP</td><td>Not publicly assigned</td><td>C14H21N3O8</td><td>359.33 Da</td></tr>
<tr><td>Testagen</td><td>KEDG</td><td>Not publicly assigned</td><td>C17H29N5O9</td><td>447.49 Da</td></tr>
<tr><td>Vesugen</td><td>KED</td><td>Not publicly assigned</td><td>C15H26N4O8</td><td>390.39 Da</td></tr>
<tr><td>Cardiogen</td><td>AEDR</td><td>Not publicly assigned</td><td>C18H31N7O9</td><td>489.51 Da</td></tr>
<tr><td>Cartalax</td><td>AED</td><td>85806-95-7</td><td>C12H19N3O8</td><td>333.30 Da</td></tr>
<tr><td>Pancragen</td><td>KEDW</td><td>Not publicly assigned</td><td>C26H36N6O9</td><td>576.61 Da</td></tr>
<tr><td>Prostamax</td><td>KEDP</td><td>473578-47-1</td><td>C20H33N5O9</td><td>487.55 Da</td></tr>
<tr><td>Epithalon</td><td>AEDG</td><td>307297-39-8</td><td>C14H22N4O9</td><td>390.35 Da</td></tr>
<tr><td>Pinealon</td><td>EDR</td><td>175175-23-2</td><td>C15H26N6O8</td><td>418.40 Da</td></tr>
<tr><td>KPV</td><td>KPV</td><td>67727-97-3</td><td>C16H30N4O4</td><td>342.43 Da</td></tr>
<tr><td>Thymosin Alpha-1</td><td>28 aa</td><td>62304-98-7</td><td>C129H215N33O55</td><td>3108.30 Da</td></tr>
<tr><td>ARA-290</td><td>11-mer</td><td>1208243-50-8</td><td>Not disclosed</td><td>≈1257 Da</td></tr>
<tr><td>LL-37</td><td>37 aa</td><td>154947-66-7</td><td>C205H340N60O53</td><td>4493.30 Da</td></tr>
<tr><td>Thymalin</td><td>Polypeptide complex</td><td>Not publicly assigned</td><td>Variable</td><td>Variable</td></tr>
</tbody></table>"""),
        ("Sequence motifs, charge and chromatographic behaviour", [
            "The KED motif contains lysine (basic), glutamic acid (acidic) and aspartic acid (acidic). The net charge depends on pH; at neutral pH the acidic residues dominate, but the lysine still provides a positive site. Adding a C-terminal residue changes the balance: KEDG adds glycine, KEDP adds proline, KEDA adds alanine and KEDW adds tryptophan. The last change is not conservative; tryptophan adds aromatic character and oxidation sensitivity.",
            "The AED motif is acidic. AED, AEDR and AEDP differ by the C-terminal residue; AEDR adds arginine and a positive charge, while AEDP adds proline and changes conformation. These differences are visible in HPLC retention and in the MS mass, but they may not be visible in a generic appearance check.",
            "Short peptides can be difficult to retain on a generic reversed-phase method. The more polar KED and AED sequences may elute near the solvent front, where impurities and salts can interfere. A method should be developed for the specific sequence, with a suitable column and ion-pairing or polar stationary phase if needed. Transferring a method from a longer peptide is not a validation.",
        ], """<table class="data-table">
<thead><tr><th>Motif</th><th>Residues</th><th>Charge tendency</th><th>Analytical consideration</th></tr></thead>
<tbody>
<tr><td>KED</td><td>Lys-Glu-Asp</td><td>Mixed, acidic at neutral pH</td><td>Polar; may need ion pairing</td></tr>
<tr><td>AED</td><td>Ala-Glu-Asp</td><td>Acidic</td><td>Low retention on generic RP</td></tr>
<tr><td>EDP</td><td>Glu-Asp-Pro</td><td>Acidic</td><td>Proline changes conformation</td></tr>
<tr><td>KEDW</td><td>Lys-Glu-Asp-Trp</td><td>Mixed, aromatic</td><td>Oxidation and 280 nm detection</td></tr>
</tbody></table>"""),
        ("Analytical control: identity first, purity second", [
            "For a short peptide, identity should be established by the sequence and the mass. HPLC retention alone is weak because many short peptides can elute in a similar window. ESI-MS should show the expected molecular ion and the charge states used for the assignment. For a peptide with no public CAS, the sequence and MS record are the primary identity documents.",
            "Purity by HPLC area is a relative measure. It does not include water, counter-ion or non-UV-absorbing material. For a small peptide, the water content can be a significant fraction of the powder, and the counter-ion can change the mass. A COA that reports 99% area and no water result is incomplete for a mass-balance decision.",
            "The counter-ion deserves attention for the acidic peptides. An acetate salt and a trifluoroacetate salt have different masses and different HPLC behaviour. If the method or the biological assay is sensitive to the counter-ion, the lot record should state it. A “peptide content” result without a basis is difficult to compare across suppliers.",
            "System suitability should be part of the method record: a blank, a standard, a check of resolution and a check of peak shape. A chromatogram without suitability data may still be valid, but the buyer cannot tell whether the method was working on the day.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>What it establishes</th><th>Limit</th><th>Request</th></tr></thead>
<tbody>
<tr><td>HPLC</td><td>Relative purity and impurity profile</td><td>Not content or water</td><td>Method, wavelength, integration</td></tr>
<tr><td>ESI-MS</td><td>Mass identity</td><td>Not sequence order or purity</td><td>Observed mass and charge states</td></tr>
<tr><td>Water</td><td>Moisture</td><td>Not peptide purity</td><td>Karl Fischer method and result</td></tr>
<tr><td>Counter-ion</td><td>Salt form</td><td>Not identity by itself</td><td>Method and result</td></tr>
</tbody></table>"""),
        ("Evidence boundaries for the family", [
            "The bioregulator literature is uneven. Some peptides have been studied in animal models and in small human studies; others have very little independent literature. The family label can make the evidence look more uniform than it is. A buyer should ask for the specific molecule and the specific study, not a general statement that “bioregulators have been researched”.",
            "Many of the proposed mechanisms involve gene expression, chromatin or tissue-specific signalling. These are hypotheses supported by selected studies, not a unified mechanism that applies to all sixteen molecules. A review can summarize the field, but it does not convert a hypothesis into a clinical result.",
            "For a B2B buyer, the relevant evidence hierarchy is: chemical identity and specification; in vitro data; animal data; human data; regulatory status. The product page and the lot record support the first level. The later levels should be described with their model and limitations, not as a single claim.",
        ], """<table class="data-table">
<thead><tr><th>Level</th><th>What it can support</th><th>What it cannot support</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>This is the named peptide</td><td>Efficacy or safety</td></tr>
<tr><td>In vitro</td><td>A cellular or biochemical effect</td><td>A human outcome</td></tr>
<tr><td>Animal</td><td>A model-specific finding</td><td>A clinical recommendation</td></tr>
<tr><td>Human</td><td>Study-specific evidence</td><td>Approval or general efficacy</td></tr>
</tbody></table>"""),
        ("Pack sizes, procurement and the CAS gap", [
            "The catalogue packs these peptides in small vial kits, often 10 mg or 20 mg per vial with a ten-vial minimum. The small unit means that the per-milligram price is sensitive to fill, vial count and documentation. A buyer should compare the price per milligram and the included documents, not only the kit price.",
            "For peptides without a public CAS, the quotation should state the sequence and the calculated mass, and the COA should repeat them. A supplier that cannot provide a sequence-specific identity record is not a reliable source for that molecule, even if the family name is familiar.",
            "Custom fill, salt form and labelling are separate projects. A change in fill or counter-ion can change the analytical method and the stability statement. The buyer should not assume that a custom configuration inherits the catalogue release data.",
        ], """<table class="data-table">
<thead><tr><th>Procurement field</th><th>What to record</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>Exact residues</td><td>Defines the molecule</td></tr>
<tr><td>CAS</td><td>Number or “not assigned”</td><td>Prevents a false registry match</td></tr>
<tr><td>Fill</td><td>mg per vial and vials per kit</td><td>Normalises price</td></tr>
<tr><td>Identity</td><td>MS and HPLC records</td><td>Supports release</td></tr>
<tr><td>Use</td><td>Research-only statement</td><td>Defines the boundary</td></tr>
</tbody></table>"""),
        ("A practical buyer review", [
            "Start with the product page and write down the sequence, CAS status and fill. Then request the current lot COA and compare the sequence and mass with the page. If the COA uses a family name only, ask for the sequence-specific record. If the CAS is “not assigned”, check that the MS data are present and that the calculated mass matches the sequence.",
            "Next, ask one method question: how was the peptide resolved from its closest analogue? A supplier who can explain the column, gradient and retention difference is demonstrating control. A supplier who cannot describe the method is relying on a certificate rather than a release process.",
            "Finally, compare the pack and the documents. A 10 mg kit with a ten-vial minimum is a different purchase from a 20 mg kit. The label should match the quotation, and the COA should match the lot. If any of these checks fail, the correct response is to pause, not to negotiate around the gap.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Action</th><th>Pass condition</th></tr></thead>
<tbody>
<tr><td>1</td><td>Read the product page</td><td>Sequence and fill are explicit</td></tr>
<tr><td>2</td><td>Request lot COA</td><td>Lot-specific and sequence-specific</td></tr>
<tr><td>3</td><td>Check MS</td><td>Observed mass matches expected</td></tr>
<tr><td>4</td><td>Ask about method</td><td>Specific and consistent</td></tr>
<tr><td>5</td><td>Compare pack</td><td>Label, COA and quote agree</td></tr>
</tbody></table>"""),
    ],
    "products": ["epithalon", "pinealon", "kpv", "thymosin-alpha-1", "ara-290", "ll-37", "thymalin", "cortagen", "livagen", "crystagen", "testagen", "vesugen", "cardiogen", "cartalax", "pancragen", "prostamax"],
    "faqs": [
        ("Are all bioregulator peptides the same?", "No. They are different short peptides with different sequences, masses and CAS status. The family label is a research grouping, not a specification."),
        ("Why do some bioregulators have no CAS number?", "A public CAS may not be assigned or widely indexed for that sequence. Identity then depends on the sequence, calculated mass and lot-specific MS record."),
        ("What is the difference between KED and AED peptides?", "KED contains lysine, glutamic acid and aspartic acid; AED contains alanine, glutamic acid and aspartic acid. The sequences and charges differ."),
        ("Does a 99% HPLC result prove the peptide identity?", "No. HPLC area is a purity measure, not a sequence identity. ESI-MS or another identity method is required."),
        ("Are bioregulator peptides approved medicines?", "No. They are research materials, not approved drugs, and no human dosing or medical claim is provided."),
        ("Can I substitute one bioregulator for another?", "No. The sequences, masses and research contexts differ. A substitution requires a specification review."),
        ("What pack sizes are available?", "The catalogue uses small vial kits, often 10 mg or 20 mg with a ten-vial minimum. Confirm the exact fill and SKU."),
        ("What documents should I request?", "A lot COA with sequence and mass, HPLC method, ESI-MS record, SDS and a label matching the quoted kit."),
    ],
    "related": ["epithalon-pinealon-reference", "ll-37-liquid-vs-powder", "kpv-thymosin-alpha-1-ara-290", "peptide-sequence-nomenclature"],
}

B1["glow-klow-peptide-blends"] = {
    "slug": "glow-klow-peptide-blends",
    "kicker": "Blend reference",
    "title": "GLOW and KLOW Peptide Blends: Composition, Analytical Control and Sourcing",
    "h1": "GLOW and KLOW peptide blends: composition, control and sourcing",
    "description": "A technical reference for GLOW and KLOW peptide blends: component identity, ratio, homogeneity, HPLC/MS control, stability and buyer documentation.",
    "summary": "GLOW and KLOW are multi-component peptide blends, not single peptides. Their identity is the component set, ratio and fill. This note explains how to specify, analyse and document them.",
    "rich": True,
    "intro": [
        "GLOW and KLOW are catalogue blend kits built from several peptides. They have no single CAS number, no single molecular weight and no single peptide sequence. A certificate that describes only the total milligram weight is not a complete specification for either product.",
        "This reference explains the composition, the analytical problem created by blending, the stability questions that follow from the components and the documentation a buyer should request. It does not claim that the combination has a clinical effect or that the components act synergistically. The blend is a research material, not a medicine.",
    ],
    "sections": [
        ("What is actually in the blend", [
            "The catalogue lists GLOW as a 70 mg blend containing GHK-Cu 50 mg, BPC-157 10 mg and TB-500 10 mg. KLOW is listed as an 80 mg blend containing GHK-Cu 50 mg, BPC-157 10 mg, TB-500 10 mg and KPV 10 mg. Those are the catalogue ratios; a buyer should confirm the exact composition and fill on the quotation and the lot record.",
            "The components belong to different chemical classes. GHK-Cu is a copper tripeptide complex; BPC-157 is a 15-residue peptide; TB-500 is a large acetylated peptide; KPV is a tripeptide. Their masses, charges and chromatographic behaviour differ widely. A single analytical method that resolves all four is not a trivial extension of a single-peptide method.",
            "GLOW and KLOW are not interchangeable. KLOW adds KPV and a different total fill. A buyer who needs the KPV component should not assume that GLOW contains it; a buyer who needs the three-component blend should not assume that KLOW is simply a larger version. The component list is the identity.",
        ], """<table class="data-table">
<thead><tr><th>Component</th><th>Chemical class</th><th>GLOW</th><th>KLOW</th><th>Analytical note</th></tr></thead>
<tbody>
<tr><td>GHK-Cu</td><td>Copper tripeptide</td><td>50 mg</td><td>50 mg</td><td>Peptide plus copper</td></tr>
<tr><td>BPC-157</td><td>15-residue peptide</td><td>10 mg</td><td>10 mg</td><td>RP-HPLC/MS</td></tr>
<tr><td>TB-500</td><td>43-residue acetylated peptide</td><td>10 mg</td><td>10 mg</td><td>Large, charged; separate method</td></tr>
<tr><td>KPV</td><td>Tripeptide</td><td>—</td><td>10 mg</td><td>Small polar peptide</td></tr>
<tr><td>Total fill</td><td>Multi-component blend</td><td>70 mg</td><td>80 mg</td><td>Fill and ratio must be stated</td></tr>
</tbody></table>"""),
        ("The blend is defined by ratio, not by total weight", [
            "A 70 mg vial of GLOW and a 70 mg vial of a different 70 mg blend are not the same product. The identity depends on the ratio of GHK-Cu, BPC-157 and TB-500. If the total fill is correct but the ratio is wrong, the product is out of specification even though the label weight looks right.",
            "The same logic applies to KLOW. The addition of KPV changes the component set and the mass balance. A buyer should ask for the mass of each component, the total fill and the tolerance around each. A quotation that states only “80 mg blend” is not a specification.",
            "Custom ratios are a separate project. A different ratio may require a new mixing procedure, a new analytical method and a new stability assessment. It should not be priced or released as a simple variant of the catalogue blend without a technical review.",
        ], """<table class="data-table">
<thead><tr><th>Specification field</th><th>Why it is required</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Component identity</td><td>Defines what is in the blend</td><td>GHK-Cu, BPC-157, TB-500</td></tr>
<tr><td>Component mass</td><td>Defines the ratio</td><td>50 mg / 10 mg / 10 mg</td></tr>
<tr><td>Total fill</td><td>Defines the vial content</td><td>70 mg</td></tr>
<tr><td>Tolerance</td><td>Defines acceptable variation</td><td>Per component and total</td></tr>
<tr><td>Method</td><td>Defines how ratio is measured</td><td>Component HPLC or validated blend assay</td></tr>
</tbody></table>"""),
        ("Homogeneity: the manufacturing question behind the label", [
            "Mixing two lyophilized peptides does not guarantee a uniform blend. The components can differ in particle size, density, flow and hygroscopicity. A blend that is uniform in the bulk may segregate during filling, especially if the fill is small relative to the particle size.",
            "A supplier should be able to describe the mixing process, the order of addition, the blending time and the sampling plan. The release testing should sample the blend, not only the individual components before mixing. If the method measures only one component, the ratio of the others is not verified.",
            "For a small vial, homogeneity is difficult to prove by end-product testing alone. A process validation approach is more informative: demonstrate that the process produces uniform vials across a batch, then use a combination of component assays and fill checks for routine release.",
        ], """<table class="data-table">
<thead><tr><th>Homogeneity question</th><th>Evidence</th><th>Gap if missing</th></tr></thead>
<tbody>
<tr><td>Mixing procedure</td><td>Process description and parameters</td><td>Uniformity cannot be assessed</td></tr>
<tr><td>Sampling plan</td><td>Number and location of samples</td><td>Result may not represent the batch</td></tr>
<tr><td>Component assays</td><td>Results for each component</td><td>Ratio is unverified</td></tr>
<tr><td>Fill check</td><td>Weight or volume across vials</td><td>Dose per vial may vary</td></tr>
</tbody></table>"""),
        ("Analytical control of a multi-component blend", [
            "The analytical problem is separation. GHK-Cu, BPC-157, TB-500 and KPV have different hydrophobicities and charges. A gradient that resolves BPC-157 may not retain KPV or resolve the large TB-500 peak. A single wavelength may not detect all components equally; copper peptides and aromatic residues absorb differently.",
            "A practical release strategy may use more than one method: a peptide map or RP-HPLC method for the peptide components, a separate copper assay for GHK-Cu, and MS for identity. The COA should state which method applies to which component and how the ratio was calculated.",
            "Mass spectrometry can confirm the presence of each component, but it is not a ratio method by itself unless the response factors are established. A spectrum that shows all four masses proves identity, not homogeneity or content. The buyer should not accept “MS shows all components” as a complete blend release.",
            "The copper component adds a specific interference. Copper can affect column chemistry, ionisation and detection. A method that ignores the copper may misreport GHK-Cu or the other peptides. The sample preparation and the standard should account for the complex.",
        ], """<table class="data-table">
<thead><tr><th>Component</th><th>Analytical challenge</th><th>Possible approach</th><th>What it proves</th></tr></thead>
<tbody>
<tr><td>GHK-Cu</td><td>Copper detection and peptide identity</td><td>RP-HPLC plus copper assay/MS</td><td>Peptide and copper content</td></tr>
<tr><td>BPC-157</td><td>Proline-rich sequence</td><td>RP-HPLC/MS</td><td>Identity and relative area</td></tr>
<tr><td>TB-500</td><td>Large, charged, acetylated</td><td>Separate gradient/LC-MS</td><td>Identity and relative area</td></tr>
<tr><td>KPV</td><td>Small, polar</td><td>Polar or ion-pair method</td><td>Identity and relative area</td></tr>
</tbody></table>"""),
        ("Stability and compatibility inside the blend", [
            "The stability of a blend is not automatically the stability of its most stable component. GHK-Cu is sensitive to copper redox chemistry and pH; BPC-157 and TB-500 have their own hydrolysis and oxidation risks; KPV is a small peptide with its own solution behaviour. A blend can show a new interaction that none of the individual components shows alone.",
            "The lyophilized form is generally more stable than a solution, but moisture, temperature and light still matter. A blend that is hygroscopic can cake or absorb water during repeated opening. The container, desiccant and opening procedure should be specified.",
            "Compatibility testing should include the blend at the intended concentration in the intended vehicle, with appearance, pH, component content and degradation products measured over time. A visual check alone is not enough. For a research kit, the relevant question is whether the components remain identifiable and within the stated ratio over the handling period.",
        ], """<table class="data-table">
<thead><tr><th>Risk</th><th>Component</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Copper redox/colour</td><td>GHK-Cu</td><td>pH, light, chelator review</td></tr>
<tr><td>Hydrolysis</td><td>Peptides</td><td>Dry storage, controlled pH</td></tr>
<tr><td>Oxidation</td><td>BPC-157/TB-500/KPV</td><td>Oxygen and light protection</td></tr>
<tr><td>Moisture</td><td>All</td><td>Desiccant, sealed vial</td></tr>
<tr><td>Ratio drift</td><td>Blend</td><td>Homogeneity and fill control</td></tr>
</tbody></table>"""),
        ("Evidence boundaries: component data is not combination data", [
            "Each component of GLOW and KLOW has its own preclinical literature. That literature does not prove that the combination is synergistic, safe or effective in humans. A blend is a new product with a new composition; the evidence for the components cannot simply be added together.",
            "The correct wording is component-level: GHK-Cu has been studied in copper-peptide research; BPC-157 and TB-500 have their own preclinical literatures; KPV has its own research context. The blend itself should be described as a research material, not as a treatment.",
            "For a buyer, the practical question is whether the blend is suitable for the intended laboratory model, not whether a marketing page claims a combined effect. The specification, the ratio and the documentation are the parts that can be audited.",
        ], """<table class="data-table">
<thead><tr><th>Claim</th><th>Evidence</th><th>Boundary</th></tr></thead>
<tbody>
<tr><td>Component identity</td><td>COA, HPLC, MS</td><td>Product-specific fact</td></tr>
<tr><td>Component preclinical activity</td><td>Separate studies</td><td>Does not prove blend effect</td></tr>
<tr><td>Blend synergy</td><td>Combination study required</td><td>Do not claim without data</td></tr>
<tr><td>Human efficacy</td><td>Clinical evidence required</td><td>Not established by component data</td></tr>
</tbody></table>"""),
        ("Custom ratios, packaging and buyer documents", [
            "A custom blend should start with a written composition: each component, its mass, the total fill, the tolerance and the analytical plan. The supplier should confirm compatibility and homogeneity before quoting. A custom ratio is not a catalogue variant with a different label.",
            "The pack should state the component list, the ratio, the total fill, the lot, the storage condition and the research-use statement. The COA should identify each component and the method used for the ratio. The SDS should cover the blend as supplied.",
            "For a first order, compare the label, the COA and the quotation. If the total fill matches but the component masses do not, the product is not the same blend. If the COA reports only one component, the ratio is unverified. Ask for the missing data before using the material.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>GLOW</th><th>KLOW</th><th>Custom blend</th></tr></thead>
<tbody>
<tr><td>Components</td><td>GHK-Cu/BPC-157/TB-500</td><td>Plus KPV</td><td>Written list</td></tr>
<tr><td>Ratio</td><td>50/10/10 mg</td><td>50/10/10/10 mg</td><td>Specified and tested</td></tr>
<tr><td>Fill</td><td>70 mg</td><td>80 mg</td><td>Specified</td></tr>
<tr><td>Identity</td><td>Component methods</td><td>Component methods</td><td>Component methods</td></tr>
<tr><td>Use</td><td>Research only</td><td>Research only</td><td>Research only</td></tr>
</tbody></table>"""),
    ],
    "products": ["glow", "klow", "bpc-157-tb-500-blend", "kpv"],
    "faqs": [
        ("What is the difference between GLOW and KLOW?", "KLOW adds KPV to the GHK-Cu/BPC-157/TB-500 combination used in GLOW. The total fill and component ratio also differ."),
        ("Do GLOW and KLOW have a CAS number?", "No. They are multi-component blends with no single CAS or molecular weight. Identity is defined by the component set, ratio and fill."),
        ("Is the blend ratio the same as the total weight?", "No. A 70 mg fill does not define the ratio. The mass of each component must be specified."),
        ("How is blend homogeneity assessed?", "The supplier should describe the mixing process, sampling plan and component assays. Testing only the individual components before mixing is not enough."),
        ("Can one HPLC method analyse all components?", "It is unlikely without development. The components differ widely in size, charge and hydrophobicity; more than one method may be needed."),
        ("Does component evidence prove the blend works?", "No. Component-level studies do not establish a combination effect. A blend-specific study would be required for that claim."),
        ("Can I order a custom ratio?", "A custom ratio is a separate project requiring a written composition, compatibility review and analytical plan."),
        ("What documents should accompany a blend lot?", "A lot COA with component identity and ratio, component analytical records, fill check, SDS and a label matching the quoted kit."),
    ],
    "related": ["bpc-157-tb-500-repair-peptides", "bpc-157-specification", "peptide-coa-hplc-ms-reference", "hplc-purity-vs-peptide-content"],
}

B1["cosmetic-peptides-ghk-cu-snap-8-matrixyl"] = {
    "slug": "cosmetic-peptides-ghk-cu-snap-8-matrixyl",
    "kicker": "Cosmetic peptide reference",
    "title": "GHK-Cu, AHK-Cu, Snap-8 and Matrixyl: Chemistry, Formulation and Sourcing",
    "h1": "Cosmetic peptides: chemistry, formulation and sourcing",
    "description": "A technical guide to GHK-Cu, AHK-Cu, Snap-8 and Matrixyl: copper chemistry, carrier peptides, formulation compatibility, analysis and buyer documentation.",
    "summary": "These four cosmetic ingredients are not one chemical family. Two are copper-binding tripeptides, one is an acetylated octapeptide and one is a palmitoylated pentapeptide. Their formulation and analytical requirements follow from those differences.",
    "rich": True,
    "intro": [
        "Cosmetic peptide catalogues often place GHK-Cu, AHK-Cu, Snap-8 and Matrixyl in one “anti-aging peptide” category. That grouping is useful for shopping but misleading for formulation. The first two are copper complexes of tripeptides; Snap-8 is an acetylated octapeptide; Matrixyl is a palmitoylated pentapeptide. Each has a different charge, lipophilicity, stability profile and analytical method.",
        "This reference is written for formulators, sourcing teams and QA reviewers who need to compare the ingredients on chemistry rather than on a generic wrinkle claim. It does not provide a finished cosmetic formula, a regulatory opinion or a clinical efficacy claim. It explains what can be specified, what can be measured and what should be verified before a purchase.",
    ],
    "sections": [
        ("Four ingredients, four chemistries", [
            "GHK-Cu is the copper complex of glycyl-L-histidyl-L-lysine, a tripeptide with a histidine side chain that coordinates copper. The catalogue lists CAS 89030-95-5, formula C14H22N6O4·Cu and a copper-complex molecular weight of 403.94 Da. AHK-Cu is the related alanyl-histidyl-lysine copper complex, CAS 682809-81-0, formula C15H24N6O4·Cu and a molecular weight of 415.94 Da. The two are not interchangeable: the N-terminal residue changes the mass and can change the coordination environment.",
            "Snap-8 is acetyl octapeptide-3, listed as Ac-Glu-Glu-Met-Gln-Arg-Arg-Ala-Asp-NH2, CAS 868844-74-0, formula C41H70N16O16S and a molecular weight of 1075.16 Da. It is a hydrophilic, highly charged peptide with an acetylated N-terminus and an amidated C-terminus. Matrixyl is palmitoyl pentapeptide-4, Pal-Lys-Thr-Thr-Lys-Ser, CAS 214047-00-4, formula C39H75N7O10 and a molecular weight of 802.05 Da. The palmitoyl group makes it lipophilic and changes both its formulation behaviour and its analytical extraction.",
            "The practical consequence is that a single “peptide” assay cannot cover all four. Copper peptides need copper-specific measurement in addition to peptide identity; Snap-8 needs a method that resolves a polar, charged octapeptide; Matrixyl needs a method that handles a lipophilic lipopeptide and its hydrolysis products. A supplier that reports only “HPLC 99%” for all four is not giving the buyer enough information to compare them.",
        ], """<table class="data-table">
<thead><tr><th>Ingredient</th><th>Chemical class</th><th>Key structural feature</th><th>Analytical implication</th></tr></thead>
<tbody>
<tr><td>GHK-Cu</td><td>Copper tripeptide complex</td><td>Gly-His-Lys with Cu(II)</td><td>Peptide identity plus copper content</td></tr>
<tr><td>AHK-Cu</td><td>Copper tripeptide complex</td><td>Ala-His-Lys with Cu(II)</td><td>Different mass and copper environment</td></tr>
<tr><td>Snap-8</td><td>Acetylated octapeptide</td><td>Acetyl N-terminus, amidated C-terminus</td><td>Polar, charged; method must resolve truncations</td></tr>
<tr><td>Matrixyl</td><td>Palmitoylated pentapeptide</td><td>Palmitoyl-Lys-Thr-Thr-Lys-Ser</td><td>Lipophilic; extraction and hydrolysis matter</td></tr>
</tbody></table>"""),
        ("Copper peptides: colour is chemistry, not a grade", [
            "The blue to blue-green colour of a GHK-Cu or AHK-Cu lot is consistent with copper coordination, but colour is not a purity measurement. A dark or uneven colour can reflect oxidation, pH drift, concentration or a different copper-to-peptide ratio. A pale lot can reflect a lower copper load or simply a different dilution and path length. The buyer should ask for the copper content, the peptide identity and the appearance specification rather than judging the material by a photograph.",
            "Copper coordination is pH-dependent. At low pH the histidine imidazole is protonated and copper binding weakens; at alkaline pH, hydrolysis and precipitation become more likely. A formulation that moves the peptide through a wide pH range can change both colour and solubility. The practical formulation window should be established experimentally for the specific system, not copied from a generic “pH 5–7” statement.",
            "Copper also reacts with other formulation ingredients. Chelators such as EDTA can compete for the metal; reducing agents can change the oxidation state; some preservatives and packaging materials can adsorb or discolour the complex. A compatibility test should include the peptide at its intended concentration in the actual base, not only in water. The result should record colour, pH, appearance and peptide/copper content over time.",
            "The catalogue identity should be verified against the sequence and the copper content. A copper-free GHK lot would have a different mass and would not behave like the complex. A copper-loaded lot with the wrong peptide would have the right colour but the wrong identity. The release package therefore needs both a peptide-specific method and a copper assay.",
        ], """<table class="data-table">
<thead><tr><th>Copper-peptide variable</th><th>Why it matters</th><th>What to request</th></tr></thead>
<tbody>
<tr><td>Peptide sequence</td><td>Defines the ligand and the name</td><td>Sequence, MS identity and lot COA</td></tr>
<tr><td>Copper content</td><td>Defines the complex and the colour</td><td>Copper assay with method and result</td></tr>
<tr><td>pH</td><td>Changes coordination and stability</td><td>Formulation target and compatibility data</td></tr>
<tr><td>Counter-ion</td><td>Affects mass and solution behaviour</td><td>Acetate or other salt form</td></tr>
<tr><td>Appearance</td><td>Useful indicator, not a purity grade</td><td>Colour specification and batch photo</td></tr>
</tbody></table>"""),
        ("Snap-8 and Matrixyl: carrier peptides with different physics", [
            "Snap-8 is designed as a hydrophilic octapeptide with charged residues and terminal modifications. Its solubility in water is useful for aqueous gels and serums, but the same charge can make it sensitive to ionic strength, pH and binding to anionic surfaces. A formula that contains anionic surfactants, high salt or a strongly charged polymer may change its partitioning and its perceived performance.",
            "Matrixyl is a lipophilic lipopeptide. The palmitoyl chain improves association with lipid phases and can help partitioning into the stratum corneum, but it also creates practical problems: it is poorly soluble in plain water, can form aggregates or films, and may be difficult to extract quantitatively from an emulsion. A formulation that works for Snap-8 cannot be assumed to work for Matrixyl.",
            "The two ingredients also have different degradation routes. Snap-8 contains methionine, which can oxidise; its peptide backbone can hydrolyse under acidic or alkaline conditions. Matrixyl contains a palmitoyl ester-like linkage and peptide bonds; hydrolysis, pH and heat can change the peptide or the lipophile. A stability programme should measure the intact molecule, not only the appearance of the emulsion.",
            "For a formulation team, the useful comparison is not “which peptide is stronger” but “which peptide survives the intended vehicle and reaches the intended phase”. That requires a compatibility study at the target concentration, in the target base, with a method that can distinguish the intact peptide from its degradation products.",
        ], """<table class="data-table">
<thead><tr><th>Property</th><th>Snap-8</th><th>Matrixyl</th><th>Formulation consequence</th></tr></thead>
<tbody>
<tr><td>Charge</td><td>Highly charged</td><td>Lipophilic, less water-soluble</td><td>Different vehicles and compatibility tests</td></tr>
<tr><td>Terminal groups</td><td>Acetyl and amide</td><td>Palmitoyl</td><td>Different stability and extraction</td></tr>
<tr><td>Likely degradation</td><td>Oxidation, hydrolysis</td><td>Hydrolysis, pH/heat</td><td>Method must measure intact peptide</td></tr>
<tr><td>Typical analysis</td><td>RP-HPLC/LC-MS</td><td>RP-HPLC with lipophilic mobile phase</td><td>One method cannot cover both</td></tr>
</tbody></table>"""),
        ("Formulation compatibility: test the system, not the ingredient", [
            "A peptide can be stable in water and unstable in a finished emulsion. The formulation variables that matter most are pH, ionic strength, surfactants, preservatives, chelators, antioxidants, packaging and temperature. For copper peptides, the metal interactions are central. For Snap-8, charge interactions and oxidation are central. For Matrixyl, the oil–water partition and hydrolysis are central.",
            "A practical compatibility matrix should include the peptide alone, the placebo base, the base plus peptide, and the finished product. Each sample should be tested at t=0 and at accelerated time points for appearance, pH, intact peptide and, where relevant, copper content. If the analytical recovery is poor, the result may reflect extraction rather than degradation; the method should be validated in the matrix before conclusions are drawn.",
            "Preservatives deserve separate attention. Some preservative systems are effective at a pH that is unfavorable for the peptide; others can react with cysteine, methionine or copper. The preservative challenge should be run with the peptide present, because the peptide can be a nutrient or a binding partner. A formulation that passes a preservative test without the peptide may fail after the peptide is added.",
            "Packaging is part of the formulation. Airless pumps, opaque tubes and single-dose formats reduce light and oxygen exposure; jars and clear bottles increase both. A copper peptide in a clear bottle can change colour at the surface while the bulk remains acceptable, which makes sampling and appearance specifications important.",
        ], """<table class="data-table">
<thead><tr><th>Formulation factor</th><th>Copper peptides</th><th>Snap-8</th><th>Matrixyl</th></tr></thead>
<tbody>
<tr><td>pH</td><td>Coordination and colour shift</td><td>Hydrolysis risk</td><td>Hydrolysis risk</td></tr>
<tr><td>Chelators</td><td>Compete for copper</td><td>Usually less critical</td><td>Usually less critical</td></tr>
<tr><td>Oxidation</td><td>Copper redox chemistry</td><td>Methionine oxidation</td><td>Lipid/peptide oxidation</td></tr>
<tr><td>Packaging</td><td>Light and air sensitivity</td><td>Aqueous compatibility</td><td>Adsorption to surfaces</td></tr>
</tbody></table>"""),
        ("Analytical control: what a cosmetic COA should show", [
            "A cosmetic peptide COA should identify the ingredient by its INCI name where applicable, the sequence or composition, the CAS where available and the lot. It should state the assay or purity method, the result and the specification. For copper peptides, it should also state the copper content and the appearance. For Matrixyl, it should state the lipopeptide identity and, where relevant, the palmitic acid content or the ratio of peptide to lipophile.",
            "HPLC area percentage is useful for relative purity but not for content. A cosmetic ingredient can contain water, counter-ion, residual solvent or carriers. The buyer should ask whether the result is on an as-is or dried basis and whether the method measures the peptide, the lipopeptide or a marker. For a formulated product, the method must be validated in the emulsion; a standard curve in water may not recover Matrixyl from an oil phase.",
            "Identity can be confirmed by mass spectrometry. For GHK-Cu and AHK-Cu, the copper isotope pattern and the peptide mass should be consistent with the complex. For Snap-8 and Matrixyl, the observed mass should match the modified sequence, including the acetyl, amide or palmitoyl group. A certificate that reports only a retention time is weaker than one that reports both retention and mass.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>GHK-Cu / AHK-Cu</th><th>Snap-8</th><th>Matrixyl</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Peptide mass plus copper</td><td>Modified octapeptide mass</td><td>Palmitoyl pentapeptide mass</td></tr>
<tr><td>Purity</td><td>RP-HPLC area</td><td>RP-HPLC area</td><td>RP-HPLC area</td></tr>
<tr><td>Content</td><td>Peptide/copper assay</td><td>Assay on dried basis</td><td>Lipopeptide assay</td></tr>
<tr><td>Appearance</td><td>Blue/green, homogeneous</td><td>White/off-white</td><td>White/off-white</td></tr>
</tbody></table>"""),
        ("Evidence boundaries: cosmetic ingredients are not drugs", [
            "Cosmetic peptides are used in formulations for appearance-related benefits. The evidence base for each ingredient varies from in vitro studies to small human studies, and the results depend on concentration, vehicle, duration and endpoint. A supplier should not convert a cell-culture result into a claim that a finished product removes wrinkles or treats a skin disease.",
            "For a B2B buyer, the practical question is whether the ingredient has a documented use level, a compatibility profile and a specification that supports the intended formula. Those are formulation questions, not proof of efficacy. A well-designed study in a finished base is more relevant than a generic claim about the raw peptide.",
            "The regulatory boundary also matters. A cosmetic ingredient is not a medicine, and claims must stay within the cosmetic framework of the destination market. The same peptide can be sold as a research material, a cosmetic ingredient or a drug depending on its labelling, claims and intended use. The buyer should confirm the intended use and the documentation before ordering.",
        ], """<table class="data-table">
<thead><tr><th>Claim type</th><th>What supports it</th><th>What does not</th></tr></thead>
<tbody>
<tr><td>Ingredient identity</td><td>Sequence, CAS, MS, COA</td><td>Marketing name alone</td></tr>
<tr><td>Formulation compatibility</td><td>Matrix-specific stability data</td><td>Stability in water only</td></tr>
<tr><td>Cosmetic appearance benefit</td><td>Controlled human study in a finished base</td><td>In vitro result alone</td></tr>
<tr><td>Medical treatment</td><td>Regulatory approval and clinical evidence</td><td>Cosmetic ingredient status</td></tr>
</tbody></table>"""),
        ("Sourcing checklist for cosmetic peptide buyers", [
            "Before comparing prices, normalise the ingredient name, INCI name, sequence, CAS, counter-ion, purity method, assay basis, pack size and documentation. For copper peptides, add copper content and appearance. For Matrixyl, add the lipopeptide content and the carrier or diluent if the material is supplied as a solution. For Snap-8, confirm the terminal modifications and the salt form.",
            "Ask for a lot-specific COA and a representative chromatogram or mass spectrum. A generic certificate with no lot number is not enough for a cosmetic ingredient that will be used in a finished product. If the supplier offers a formulation grade, ask for the composition of the carrier and the recommended storage condition; a “100% peptide” label may be misleading if the material is actually a diluted solution.",
            "Finally, confirm the research-use or cosmetic-use boundary in writing. A raw material sold for laboratory research may not be suitable for cosmetic manufacturing without the appropriate grade, documentation and regulatory review. The label and the COA should agree with the intended use.",
        ], """<table class="data-table">
<thead><tr><th>Buyer check</th><th>Cosmetic peptide question</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>INCI, sequence, CAS or “not assigned”</td><td>COA and MS</td></tr>
<tr><td>Grade</td><td>Research, cosmetic or formulation grade</td><td>Specification and label</td></tr>
<tr><td>Assay</td><td>Peptide content, copper content or lipopeptide content</td><td>Method and result</td></tr>
<tr><td>Use level</td><td>Supplier-recommended range for the intended base</td><td>Technical data sheet</td></tr>
<tr><td>Boundary</td><td>Cosmetic use versus research use</td><td>Terms and label</td></tr>
</tbody></table>"""),
    ],
    "products": ["ghk-cu", "ahk-cu", "snap-8", "matrixyl"],
    "faqs": [
        ("Are GHK-Cu and AHK-Cu the same ingredient?", "No. They are different copper tripeptide complexes with different sequences and masses. GHK-Cu is Gly-His-Lys; AHK-Cu is Ala-His-Lys."),
        ("Why is a copper peptide blue?", "The colour is consistent with copper coordination. Colour is not a purity grade; copper content, peptide identity and appearance should be specified together."),
        ("Is Snap-8 a botulinum toxin substitute?", "No. Snap-8 is a cosmetic octapeptide, not a botulinum toxin or a drug. It should not be described as a treatment for a medical condition."),
        ("What is Matrixyl chemically?", "The catalogue product is palmitoyl pentapeptide-4, a lipophilic peptide with a palmitoyl group and the KTTKS sequence."),
        ("Can Snap-8 and Matrixyl be used in the same formula?", "They can be considered together, but the compatibility and stability of each must be tested in the actual base. Their solubility and degradation profiles differ."),
        ("Does HPLC purity prove cosmetic efficacy?", "No. HPLC purity is an analytical result. Efficacy depends on the ingredient, concentration, vehicle and study design."),
        ("What should a cosmetic peptide COA include?", "Identity, sequence or composition, CAS where available, assay or purity method, result, water or carrier content where relevant, and lot information."),
        ("Can a research-grade peptide be used in a cosmetic product?", "Not automatically. The grade, documentation and regulatory status must be appropriate for the intended cosmetic use and destination market."),
    ],
    "related": ["ghk-cu-cosmetic-formulation", "snap-8-matrixyl-formulation", "cosmetic-peptide-stability", "peptide-appearance-color"],
}


B1["bpc-157-tb-500-repair-peptides"]["sections"] += [
    ("Stability, degradation and handling", [
        "BPC-157 and TB-500 do not have the same degradation profile. BPC-157 has no cysteine or disulfide in its catalogue sequence, so disulfide scrambling is not the primary risk; hydrolysis, deamidation and aggregation are more relevant. TB-500 is larger, contains methionine and other oxidation-sensitive residues, and carries an N-terminal acetyl group that must remain intact for the stated identity.",
        "For a lyophilized powder, moisture is the first practical variable. A vial opened repeatedly in a humid room can take up water at the surface, producing caking, a change in weighing behaviour and faster degradation. Equilibrating the sealed vial to room temperature before opening reduces condensation. The unused portion should be resealed with a desiccant and returned to storage promptly.",
        "Solution handling adds variables that a dry-powder specification cannot capture. Buffer pH, ionic strength, metal ions, oxygen and the container surface can all change the rate of degradation. A laboratory that prepares a stock solution should record the buffer, pH, concentration, filtration and storage time. A clear solution at t=0 is not evidence of stability at day seven.",
        "For TB-500, the acetyl group is a useful identity marker in MS but not a stability guarantee. Deamidation of asparagine or glutamine residues, oxidation of methionine and hydrolysis at acid-labile bonds can produce mass shifts that a low-resolution method may miss. A method intended for stability should be capable of resolving the main peak from these products, not only measuring the parent peak area.",
        "For BPC-157, the proline-rich sequence can produce conformational heterogeneity and closely eluting species. A stability study that uses a generic gradient may report a stable main peak while a degradation product co-elutes. The method should be checked with stressed samples and with a standard; a purity result without a stress study is a snapshot, not a stability conclusion.",
    ], """<table class="data-table">
<thead><tr><th>Risk</th><th>BPC-157</th><th>TB-500</th><th>Practical control</th></tr></thead>
<tbody>
<tr><td>Hydrolysis</td><td>Peptide bonds; pH dependent</td><td>Peptide bonds; pH dependent</td><td>Controlled pH and dry storage</td></tr>
<tr><td>Oxidation</td><td>Lower risk without Cys/Met</td><td>Methionine and other residues</td><td>Oxygen and light protection</td></tr>
<tr><td>Deamidation</td><td>Asn/Gln if present</td><td>Asn/Gln if present</td><td>Monitor mass and impurity peaks</td></tr>
<tr><td>Aggregation</td><td>Conformational/assembly risk</td><td>Large-peptide assembly risk</td><td>Concentration, buffer, filtration</td></tr>
<tr><td>Moisture</td><td>Hygroscopic powder</td><td>Hygroscopic powder</td><td>Desiccant and brief opening</td></tr>
</tbody></table>"""),
    ("A worked lot review", [
        "Suppose a buyer receives a BPC-157 lot with a COA that reports 99.1% HPLC, a single observed mass and a water content of 4.2%. The first check is whether the mass matches the sequence and the expected charge states. The second is whether the chromatogram shows the main peak resolved from the nearest impurity, not merely a clean-looking baseline. The third is whether the water result is within the specification and whether the assay is reported on the same basis.",
        "For a TB-500 lot, the same review starts with the acetylated sequence and the deconvoluted mass. A spectrum with a strong signal but no deconvolution may still be acceptable if the charge envelope is labelled; a single m/z value without an assignment is weak. The buyer should also check that the method resolves the acetylated parent from a non-acetylated impurity, because the two can have similar retention.",
        "If the documents pass, record the lot, the pack, the date and the analyst. If a document fails, describe the finding in writing and ask for a correction. A discount does not resolve a missing mass assignment, and a replacement certificate without a new lot does not resolve a label mismatch.",
    ], """<table class="data-table">
<thead><tr><th>Review step</th><th>BPC-157 evidence</th><th>TB-500 evidence</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Observed mass and charge states</td><td>Deconvoluted mass and acetyl status</td></tr>
<tr><td>Purity</td><td>Main peak and nearest impurity</td><td>Main peak and acetylated/non-acetylated forms</td></tr>
<tr><td>Content</td><td>Assay basis and water</td><td>Assay basis and water</td></tr>
<tr><td>Pack</td><td>Label, fill and lot</td><td>Label, fill and lot</td></tr>
</tbody></table>"""),
]

B1["cosmetic-peptides-ghk-cu-snap-8-matrixyl"]["sections"] += [
    ("A worked compatibility matrix", [
        "A formulator can screen the four ingredients with a simple matrix before committing to a finished formula. The matrix should include the ingredient alone in water, the placebo base, the base plus the ingredient, and a stressed sample. For each, record appearance, pH, colour, intact peptide and, for copper peptides, copper content.",
        "For GHK-Cu, a gel base at pH 5.5 may be compatible, while an acidic serum at pH 3.5 may weaken copper binding and shift the colour. For AHK-Cu, the same base may behave differently because the N-terminal residue changes the coordination environment. The two copper peptides should be screened separately, not as a single “copper peptide” stock.",
        "For Snap-8, a low-viscosity aqueous serum is a more natural starting point than a rich emulsion. The formulator should check whether the peptide binds to anionic thickeners or partitions into a phase where it cannot be recovered. For Matrixyl, an emulsion or a lipophilic carrier is more appropriate, but the extraction method must be validated in that matrix. A recovery of 60% may mean poor extraction rather than degradation, and the two cannot be distinguished without a spike-and-recovery experiment.",
        "The output of the matrix is not a pass/fail label; it is a set of conditions that can be carried into a formal stability study. A formula that shows no change at t=0 has not been tested; it has only been mixed.",
    ], """<table class="data-table">
<thead><tr><th>Sample</th><th>What it tests</th><th>Measure</th></tr></thead>
<tbody>
<tr><td>Ingredient in water</td><td>Baseline solubility and stability</td><td>Appearance, pH, assay</td></tr>
<tr><td>Placebo base</td><td>Base interference</td><td>Appearance, pH</td></tr>
<tr><td>Base plus ingredient</td><td>Compatibility</td><td>Recovery, colour, pH</td></tr>
<tr><td>Stressed sample</td><td>Method resolution</td><td>Degradation products</td></tr>
</tbody></table>"""),
    ("Sourcing scenario: comparing two cosmetic peptide quotes", [
        "Suppose one quote offers GHK-Cu at 99% HPLC and another offers the same name at 98% with a stated copper content. The second is not automatically inferior. The first may be reporting peptide purity without copper, while the second may be reporting the complex and the metal load. The buyer should compare the identity method, the copper result and the assay basis before comparing the price.",
        "For Matrixyl, one supplier may quote a powder and another a solution. The powder price per gram and the solution price per kilogram are not directly comparable; the solution contains water and possibly a carrier. The buyer should convert both to grams of active lipopeptide and include the analytical scope.",
        "For Snap-8, a supplier may offer a research grade with a single HPLC result and another a cosmetic grade with a mass spectrum, residual solvent data and a microbial limit. The grade and the documentation are part of the product. A lower price with a narrower document set is a different offer, not a better one.",
        "The final comparison sheet should record identity, grade, assay basis, copper or lipopeptide content, pack, documentation, lead time and intended use. That sheet is more useful than a price list because it makes the differences visible.",
    ], """<table class="data-table">
<thead><tr><th>Comparison</th><th>Question</th><th>Normalisation</th></tr></thead>
<tbody>
<tr><td>GHK-Cu vs GHK-Cu</td><td>Is copper included?</td><td>Peptide and copper content</td></tr>
<tr><td>Matrixyl powder vs solution</td><td>Is the active diluted?</td><td>Grams of active lipopeptide</td></tr>
<tr><td>Snap-8 grade</td><td>Research or cosmetic?</td><td>Documentation and grade</td></tr>
<tr><td>Pack</td><td>mg, g or kit?</td><td>Price per active gram</td></tr>
</tbody></table>"""),
]

B1["nad-plus-nmn-raw-materials"]["sections"] += [
    ("A practical identity workflow", [
        "Start with the product name and the catalogue form. Confirm whether the material is NAD+ or NMN, whether it is a free acid or a salt, and whether the pack is a milligram vial kit or a gram/kilogram pack. Then compare the CAS, formula and molecular weight with the lot COA. If the form is not stated, the molecular weight is ambiguous.",
        "Next, check the identity method. A UV spectrum alone is not enough because related nucleotides absorb in the same region. An LC-MS result should show the expected mass and the adducts considered. For NAD+, the charge state and the pyrophosphate linkage can produce a complex spectrum; the report should state the deconvoluted mass and the assignment.",
        "Then check the assay method and the standard. A result against an expired or impure standard is not comparable with a result against a fresh certified standard. Ask for the standard identity, purity and expiry, or for the calibration method. If the supplier cannot state the standard, the assay is not auditable.",
        "Finally, check the water result and the calculation basis. A 98% assay on an as-is basis with 3% water is not the same as a 98% assay on a dried basis. The buyer should record the basis and use it consistently when comparing suppliers.",
    ], """<table class="data-table">
<thead><tr><th>Step</th><th>NAD+</th><th>NMN</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Dinucleotide mass</td><td>Mononucleotide mass</td><td>LC-MS with adducts</td></tr>
<tr><td>Form</td><td>Free acid or salt</td><td>Free acid or salt</td><td>COA and label</td></tr>
<tr><td>Assay</td><td>Standard-based content</td><td>Standard-based content</td><td>Method and standard</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Karl Fischer</td><td>Result and basis</td></tr>
</tbody></table>"""),
    ("A worked supplier comparison", [
        "Supplier A quotes NAD+ 500 mg at 99% HPLC and supplier B quotes NAD+ 500 mg at 98% with a stated assay of 96.5% on a dried basis and 2.1% water. The second offer contains more information and may be the more useful quote, even though the headline purity is lower. The buyer can calculate a comparable content only if the basis and the form are known.",
        "For NMN, supplier A quotes a 10 g pack at 99% and supplier B quotes a 10 g pack at 98% with a mass spectrum and a water result. The price per gram may favour A, but the documentation may favour B. The buyer should normalise the price per gram of active and add the cost of any missing testing.",
        "A third supplier may offer a “NAD+ precursor blend” without identifying the molecule. That is not a comparable raw material. The buyer should decline the comparison until the identity, form and assay are stated.",
        "The comparison sheet should include identity, form, assay basis, water, pack, documentation, lead time and intended use. A single price column is not a comparison.",
    ], """<table class="data-table">
<thead><tr><th>Field</th><th>Supplier A</th><th>Supplier B</th><th>Comparable?</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>NAD+</td><td>NAD+</td><td>Yes</td></tr>
<tr><td>Purity</td><td>99% HPLC</td><td>98% HPLC</td><td>Need method</td></tr>
<tr><td>Assay</td><td>Not stated</td><td>96.5% dried basis</td><td>B more complete</td></tr>
<tr><td>Water</td><td>Not stated</td><td>2.1%</td><td>B more complete</td></tr>
<tr><td>Price</td><td>Per kit</td><td>Per kit</td><td>Normalise to active</td></tr>
</tbody></table>"""),
]

B1["glow-klow-peptide-blends"]["sections"] += [
    ("A worked verification of a 70 mg blend", [
        "Suppose a GLOW lot is labelled 70 mg and the COA reports GHK-Cu 50 mg, BPC-157 10 mg and TB-500 10 mg. The first check is whether the sum and the ratio match the label. The second is whether the methods used for each component are stated. A COA that reports only a total peptide content cannot confirm the ratio.",
        "If the COA reports GHK-Cu by copper assay, BPC-157 by RP-HPLC and TB-500 by a separate LC-MS method, the buyer has three different analytical windows. That is acceptable if each method is identified and the results are tied to the same lot. It is not acceptable if the methods are mixed across lots or if one component is inferred from the total.",
        "The next check is homogeneity. If the supplier provides a fill check across vials and a component assay from a sample of the blend, the buyer can see whether the ratio is controlled. If the supplier provides only a single bulk assay, the uniformity of the filled vials is not demonstrated.",
        "Finally, check the label and the SDS. The label should list the components, the ratio, the total fill, the lot, the storage condition and the research-use statement. The SDS should cover the blend as supplied. A label that says only “GLOW 70 mg” is not a specification.",
    ], """<table class="data-table">
<thead><tr><th>Check</th><th>Evidence</th><th>Failure mode</th></tr></thead>
<tbody>
<tr><td>Ratio</td><td>Component masses or assay</td><td>Total weight correct, ratio wrong</td></tr>
<tr><td>Methods</td><td>Method for each component</td><td>One result used for all</td></tr>
<tr><td>Homogeneity</td><td>Sampling and fill data</td><td>Bulk result only</td></tr>
<tr><td>Label</td><td>Components and fill</td><td>Name-only label</td></tr>
</tbody></table>"""),
    ("Designing a stability protocol for a blend", [
        "A blend stability protocol should start with the intended use and the intended handling. If the product is a lyophilized kit that will be reconstituted for a laboratory study, the protocol should cover the dry powder, the reconstituted solution and the freeze-thaw cycle. If it is shipped ambient, the protocol should include a transit simulation.",
        "The analytical panel should measure each component, not only the total. For GHK-Cu, include copper content and appearance; for BPC-157 and TB-500, include identity and purity; for KPV, include identity and purity. The ratio should be calculated at each time point so that divergence is visible.",
        "Time points should be justified. A common design uses t=0, 1, 3 and 6 months at the long-term condition, with accelerated points at elevated temperature. The exact conditions depend on the product and the intended market. A statement such as “stable for 24 months” should be supported by a study that covers the claimed period and the relevant packaging.",
        "The protocol should also include a negative control and a stressed sample to demonstrate that the method can detect degradation. Without a stress condition, a flat result may simply mean the method is not sensitive enough.",
        "For a custom blend, the stability protocol is part of the development cost. It should not be assumed from the catalogue blend, because a change in ratio or components can change the interaction and the analytical behaviour.",
    ], """<table class="data-table">
<thead><tr><th>Protocol element</th><th>What to define</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Conditions</td><td>Long-term, accelerated, transit</td><td>Supports storage and shipping claims</td></tr>
<tr><td>Time points</td><td>t=0 through claimed period</td><td>Matches the shelf-life statement</td></tr>
<tr><td>Panel</td><td>Each component plus ratio</td><td>Detects divergence</td></tr>
<tr><td>Stress</td><td>Heat, light, moisture, pH</td><td>Shows method sensitivity</td></tr>
<tr><td>Packaging</td><td>Actual vial and closure</td><td>Captures container effects</td></tr>
</tbody></table>"""),
]

B1["bioregulator-peptide-reference"]["sections"] += [
    ("Molecule-by-molecule distinctions that buyers miss", [
        "Cortagen (AEDP), Cartalax (AED) and Epithalon (AEDG) share an AED core but differ at the C-terminus. Cortagen adds proline, Cartalax stops at aspartic acid and Epithalon adds glycine. The masses differ, and a method that resolves one may not resolve the others. A buyer who orders “AED peptide” without the terminal residue can receive the wrong molecule.",
        "Livagen (KEDA), Testagen (KEDG), Prostamax (KEDP) and Pancragen (KEDW) share a KED core but differ at the fourth residue. Livagen adds alanine, Testagen glycine, Prostamax proline and Pancragen tryptophan. The tryptophan in Pancragen adds an aromatic chromophore and oxidation risk; the proline in Prostamax changes conformation; the glycine in Testagen is the smallest change. These are not interchangeable.",
        "Vesugen (KED) is the shortest of the KED group. It is often used as a reference point, but its mass and retention are different from the extended peptides. Crystagen (EDP) and Pinealon (EDR) share an acidic E/D core but differ at the third residue and in their research context.",
        "KPV, Thymosin Alpha-1 and ARA-290 are not short bioregulators in the same sense. KPV is a tripeptide; Thymosin Alpha-1 is a 28-residue peptide; ARA-290 is an 11-mer. LL-37 is a 37-residue cathelicidin peptide, and Thymalin is a polypeptide complex rather than a defined sequence. Grouping them with the short peptides is a catalogue decision, not a chemical equivalence.",
    ], """<table class="data-table">
<thead><tr><th>Group</th><th>Molecules</th><th>Shared feature</th><th>Critical difference</th></tr></thead>
<tbody>
<tr><td>AED core</td><td>Cartalax, Cortagen, Epithalon</td><td>AED</td><td>Terminal residue and mass</td></tr>
<tr><td>KED core</td><td>Vesugen, Testagen, Prostamax, Livagen, Pancragen</td><td>KED</td><td>Fourth residue and chemistry</td></tr>
<tr><td>Acidic E/D</td><td>Crystagen, Pinealon</td><td>E/D</td><td>Third residue and context</td></tr>
<tr><td>Longer peptides</td><td>KPV, Tα1, ARA-290, LL-37</td><td>Peptide backbone</td><td>Length, sequence and class</td></tr>
</tbody></table>"""),
    ("A worked identity review for a no-CAS peptide", [
        "Suppose the buyer requests Testagen and receives a COA that lists “Testagen (KEDG)” but no CAS, no formula and no observed mass. The sequence name is a start, but the document is incomplete. The buyer should ask for the calculated mass, the observed MS ions and the HPLC method.",
        "The calculated mass for KEDG can be compared with the observed mass. If the observed mass matches the calculated value within the method's tolerance, the identity is supported. If the COA reports only a retention time, the identity is not independently supported. A retention time can be copied from a standard without proving the sequence.",
        "The same logic applies to a peptide with a public CAS. The CAS identifies the registry entry, not the lot. The COA should still show the sequence, mass and lot-specific results. A certificate that relies on the CAS alone is weaker than one that ties the registry identity to the analytical record.",
        "If the supplier cannot provide the mass, the buyer has three options: request a new lot with MS, arrange an independent identity test, or decline the purchase. The correct choice depends on the intended use and the risk of a misidentified peptide. A low price does not compensate for an unverified identity.",
    ], """<table class="data-table">
<thead><tr><th>Document</th><th>Weak version</th><th>Strong version</th></tr></thead>
<tbody>
<tr><td>Name</td><td>“Testagen”</td><td>“Testagen (KEDG)”</td></tr>
<tr><td>CAS</td><td>Blank or “N/A”</td><td>“Not publicly assigned” with sequence</td></tr>
<tr><td>Mass</td><td>Not stated</td><td>Calculated and observed mass</td></tr>
<tr><td>Purity</td><td>“99%”</td><td>HPLC method, area and chromatogram</td></tr>
<tr><td>Lot</td><td>No lot</td><td>Lot number and release date</td></tr>
</tbody></table>"""),
]

B1["cosmetic-peptides-ghk-cu-snap-8-matrixyl"]["sections"] += [
    ("Documentation red flags for cosmetic peptides", [
        "A cosmetic peptide COA that does not state the INCI name, the sequence or the lot is difficult to use in a formulation quality system. The buyer should ask for the missing identifier before comparing prices. A certificate that reports only “peptide 99%” cannot distinguish GHK-Cu from AHK-Cu, or Snap-8 from a different octapeptide.",
        "A second red flag is an assay that does not state the basis. A 99% result on an as-is basis and a 99% result on a dried basis are different claims. For a copper peptide, a peptide purity result without a copper result is also incomplete, because the complex is the ingredient.",
        "A third red flag is a grade mismatch. A research-grade material may lack the microbial, residual-solvent or cosmetic-grade documentation required for a finished product. The buyer should confirm the grade and the intended use in writing before the material enters a cosmetic formula.",
    ], """<table class="data-table">
<thead><tr><th>Red flag</th><th>What is missing</th><th>Buyer action</th></tr></thead>
<tbody>
<tr><td>No INCI or sequence</td><td>Ingredient identity</td><td>Request identity before purchase</td></tr>
<tr><td>No assay basis</td><td>Content definition</td><td>Ask for as-is or dried basis</td></tr>
<tr><td>No copper result</td><td>Complex composition</td><td>Request copper assay</td></tr>
<tr><td>Research grade for cosmetic use</td><td>Grade and documentation</td><td>Review intended use</td></tr>
</tbody></table>"""),
]

B1["nad-plus-nmn-raw-materials"]["sections"] += [
    ("Weighing, aliquoting and moisture control", [
        "A hygroscopic nucleotide should not be weighed in an open room without a plan. The container should be equilibrated to room temperature, opened briefly, and the required amount transferred into a pre-weighed, dry vessel. The unused material should be resealed with a desiccant as soon as possible. A laboratory that leaves the container open while it sets up an assay is allowing the material to change during the experiment.",
        "Aliquoting can reduce repeated opening, but it adds a transfer step and a new container. The aliquot containers should be dry, labelled with the lot and date, and sealed. A small aliquot in a large container has a large headspace; the container size should match the aliquot.",
        "The balance and the environment matter. Static, drafts and humidity can affect a small weighing. For a milligram-scale kit, the uncertainty of the balance may be a significant fraction of the sample. The buyer should use a balance appropriate to the quantity and record the actual weight, not only the label weight.",
        "Water content should be measured on a representative sample, not on a surface scoop. A hygroscopic powder can have a drier interior and a wetter surface. The sample should be taken after mixing or according to a defined sampling plan, and the result should be reported with the method and the sample size.",
    ], """<table class="data-table">
<thead><tr><th>Step</th><th>Control</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Equilibration</td><td>Sealed container to room temperature</td><td>Date and time</td></tr>
<tr><td>Opening</td><td>Brief, dry environment</td><td>Lot and operator</td></tr>
<tr><td>Weighing</td><td>Appropriate balance, anti-static</td><td>Actual weight</td></tr>
<tr><td>Resealing</td><td>Desiccant and tight closure</td><td>Remaining amount</td></tr>
<tr><td>Water</td><td>Representative sample</td><td>Method and result</td></tr>
</tbody></table>"""),
]

B1["glow-klow-peptide-blends"]["sections"] += [
    ("Packaging, transport and the customer's receiving check", [
        "A blend kit should be packed so that the vial, the desiccant and the label are protected during transit. The label should be readable without opening the pouch, and the lot should be visible. If the kit contains multiple vials, the outer label should state the number of vials and the fill per vial, not only the total kit weight.",
        "On receipt, the buyer should inspect the outer packaging, the vial closure, the desiccant and the label. A broken seal, a loose closure or a missing desiccant is a finding even if the powder looks unchanged. The receiving record should include the lot, the condition and a photograph of the label.",
        "For a blend, the receiving check should also confirm that the component list on the label matches the quotation. A kit labelled “GLOW” but containing a different component set is not the ordered product. The buyer should quarantine the kit until the supplier resolves the discrepancy.",
        "Transport temperature should be recorded if the shipment includes a logger. A ambient shipment that experiences a high-temperature excursion may still be acceptable for a lyophilized powder, but the decision should be based on the product's stability data, not on the appearance of the powder.",
    ], """<table class="data-table">
<thead><tr><th>Receiving check</th><th>Accept</th><th>Hold</th></tr></thead>
<tbody>
<tr><td>Outer packaging</td><td>Intact, dry</td><td>Crushed or wet</td></tr>
<tr><td>Vial closure</td><td>Sealed</td><td>Loose or damaged</td></tr>
<tr><td>Desiccant</td><td>Present and intact</td><td>Missing or saturated</td></tr>
<tr><td>Label</td><td>Components, ratio, lot, fill</td><td>Name-only or mismatch</td></tr>
<tr><td>Temperature logger</td><td>Within defined range</td><td>Excursion without assessment</td></tr>
</tbody></table>"""),
]

B1["bioregulator-peptide-reference"]["sections"] += [
    ("Procurement red flags for short peptides", [
        "A short peptide is easy to mislabel because the name may be a family name rather than a sequence. A quotation that says “KED peptide” without the fourth residue is not a specification. The buyer should require the exact sequence and the calculated mass before accepting the quote.",
        "A second red flag is a COA that reports a single HPLC retention time with no mass. For a peptide with no public CAS, the mass is the primary identity evidence. A retention time can be reproduced with the wrong peptide if the method is not selective.",
        "A third red flag is an inconsistent fill. A 10 mg kit and a 20 mg kit may use the same label template; the buyer should check the fill, the vial count and the price per milligram. A low kit price can hide a smaller fill.",
        "A fourth red flag is a storage statement that is copied across the family without product-specific support. The general -20 °C recommendation is reasonable for many lyophilized peptides, but the claimed shelf life and the solution handling should be product-specific.",
    ], """<table class="data-table">
<thead><tr><th>Red flag</th><th>Risk</th><th>Action</th></tr></thead>
<tbody>
<tr><td>Family name only</td><td>Wrong sequence</td><td>Require exact sequence</td></tr>
<tr><td>No mass</td><td>Unverified identity</td><td>Request MS record</td></tr>
<tr><td>Unclear fill</td><td>Wrong quantity</td><td>Check mg per vial</td></tr>
<tr><td>Generic storage claim</td><td>Unsupported shelf life</td><td>Request product data</td></tr>
</tbody></table>"""),
]

B1["nad-plus-nmn-raw-materials"]["sections"] += [
    ("Common comparison mistakes", [
        "The most common mistake is comparing a milligram vial kit with a gram pack without normalising the unit. The second is comparing an HPLC area percentage with an assay result. The third is ignoring the form: a free acid and a sodium salt have different masses and different solubility. A useful comparison corrects for all three before it looks at price.",
        "Another mistake is treating a certificate from a previous lot as evidence for the current lot. A COA is lot-specific; a specification is product-specific. The buyer should keep both documents and check that the lot number on the certificate matches the label.",
    ], """<table class="data-table">
<thead><tr><th>Mistake</th><th>Correction</th></tr></thead>
<tbody>
<tr><td>Kit vs bulk price</td><td>Normalise to mg or g of active</td></tr>
<tr><td>Purity vs assay</td><td>Ask for method and basis</td></tr>
<tr><td>Form ignored</td><td>Confirm free acid or salt</td></tr>
<tr><td>Old COA</td><td>Require the current lot record</td></tr>
</tbody></table>"""),
]

B1["glow-klow-peptide-blends"]["sections"] += [
    ("What the buyer can do when the blend data are incomplete", [
        "If the supplier cannot provide component-level data, the buyer can still reduce risk by requesting a small sample, arranging an independent identity test and holding the bulk shipment until the results are reviewed. The sample should be taken from the same lot and handled under the same conditions as the bulk.",
        "The independent test should be designed for the blend, not for a single peptide. It may include a component identity check, a copper assay and a fill check. A general “peptide purity” test is not enough to verify a four-component blend.",
        "If the supplier cannot explain the ratio or the homogeneity, the correct decision may be to decline the product rather than to accept a generic certificate. A blend is only as good as its weakest component record.",
    ], """<table class="data-table">
<thead><tr><th>Gap</th><th>Interim action</th><th>Decision point</th></tr></thead>
<tbody>
<tr><td>No component data</td><td>Sample and independent identity test</td><td>Before bulk release</td></tr>
<tr><td>No ratio method</td><td>Request method or develop one</td><td>Before comparing lots</td></tr>
<tr><td>No homogeneity data</td><td>Fill and component check</td><td>Before routine use</td></tr>
</tbody></table>"""),
]

B1["bioregulator-peptide-reference"]["sections"] += [
    ("A final note on family claims", [
        "The family label is useful for navigation but dangerous for specifications. A buyer should never accept “bioregulator peptide” as the product identity when the sequence is available. The sequence, mass and lot record are the parts that can be checked; the family narrative is not.",
        "The same discipline applies to evidence. A study of one short peptide does not support a claim for all sixteen. The article should be read as an identity and sourcing reference, not as a claim that the family has a shared clinical effect.",
    ], """<table class="data-table">
<thead><tr><th>Acceptable</th><th>Not acceptable</th></tr></thead>
<tbody>
<tr><td>Sequence and mass for the named molecule</td><td>Family name only</td></tr>
<tr><td>Model-specific evidence statement</td><td>Family-wide efficacy claim</td></tr>
<tr><td>Lot-specific COA</td><td>Generic certificate</td></tr>
</tbody></table>"""),
]

B1["bpc-157-tb-500-repair-peptides"]["sections"] += [
    ("Selected literature and search routes", [
        "The links below are starting points for primary and review literature. They are not a claim that every study applies to the catalogue material, and they do not replace the lot-specific COA or MS record.",
    ], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/38675421/" target="_blank" rel="noopener">PubMed 38675421</a> — review of BPC-157 preclinical pharmacology.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=thymosin+beta-4+TB-500" target="_blank" rel="noopener">PubMed search: thymosin beta-4 / TB-500</a> — primary and review literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=BPC-157+review" target="_blank" rel="noopener">PubMed search: BPC-157 review</a> — broader literature map.</li>
</ul>"""),
]

B1["cosmetic-peptides-ghk-cu-snap-8-matrixyl"]["sections"] += [
    ("Selected literature and search routes", [
        "The links below are search routes, not proof of a cosmetic claim. Formulation decisions should be based on the actual base, the use level and the stability data for the finished product.",
    ], """<ul class="source-list">
<li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC13604022/" target="_blank" rel="noopener">GHK-Cu systematic review</a> — copper-peptide preclinical and clinical literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=palmitoyl+pentapeptide+4" target="_blank" rel="noopener">PubMed search: palmitoyl pentapeptide-4</a> — Matrixyl literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=acetyl+octapeptide-3" target="_blank" rel="noopener">PubMed search: acetyl octapeptide-3</a> — Snap-8 literature.</li>
</ul>"""),
]

B1["nad-plus-nmn-raw-materials"]["sections"] += [
    ("Selected literature and search routes", [
        "The links below are starting points for NAD+ and NMN biology and human research. A biochemical or biomarker finding is not a clinical claim for a raw material.",
    ], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=nicotinamide+mononucleotide+review" target="_blank" rel="noopener">PubMed search: NMN review</a> — NAD+ precursor literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=NAD%2B+human+trial" target="_blank" rel="noopener">PubMed search: NAD+ human trial</a> — clinical studies and endpoints.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=nicotinamide+adenine+dinucleotide+assay" target="_blank" rel="noopener">PubMed search: NAD+ assay</a> — analytical methods.</li>
</ul>"""),
]

B1["glow-klow-peptide-blends"]["sections"] += [
    ("Selected literature and search routes", [
        "The component literature is not a combination study. The links below are starting points for the individual components; a blend-specific claim would require a blend-specific study.",
    ], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/38675421/" target="_blank" rel="noopener">PubMed 38675421</a> — BPC-157 review.</li>
<li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC13604022/" target="_blank" rel="noopener">GHK-Cu systematic review</a> — copper-peptide literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=KPV+peptide" target="_blank" rel="noopener">PubMed search: KPV peptide</a> — KPV literature.</li>
</ul>"""),
]

B1["bioregulator-peptide-reference"]["sections"] += [
    ("Selected literature and search routes", [
        "The bioregulator literature is heterogeneous. The links below are search routes for the field, not proof that a study applies to every molecule in the catalogue.",
    ], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=peptides+khavinson" target="_blank" rel="noopener">PubMed search: Khavinson peptides</a> — bioregulator literature.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=epithalon" target="_blank" rel="noopener">PubMed search: Epithalon</a> — Epithalon studies.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=bioregulator+peptide" target="_blank" rel="noopener">PubMed search: bioregulator peptide</a> — broader field.</li>
</ul>"""),
]

B1["glow-klow-peptide-blends"]["sections"][-1][1][0] += " A blend-specific study should identify the exact composition and ratio before any combination claim is made."
