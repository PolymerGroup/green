# -*- coding: utf-8 -*-
"""B2 COA, storage and BPC-157 specification rewrites."""

B2_REST = {}

B2_REST["peptide-coa-hplc-ms-reference"] = {
    "slug": "peptide-coa-hplc-ms-reference",
    "kicker": "Analytical reference",
    "title": "Peptide COA, HPLC and MS: A Technical Buyer's Reference",
    "h1": "Peptide COA, HPLC and MS: what the documents can prove",
    "description": "A technical guide to peptide certificates of analysis, HPLC purity, ESI-MS identity, method limits and the documents a buyer should audit.",
    "summary": "A COA is a chain of evidence, not a single purity number. This reference explains what HPLC and MS establish, what they do not, and how to audit a lot-specific certificate.",
    "rich": True,
    "intro": [
        "A peptide COA is often treated as a certificate of quality because it contains a table of results. In practice, it is a chain of evidence: product identity, lot identity, method, result and release decision. A certificate can be internally consistent and still be useless if it is not tied to the lot or if the method cannot detect the relevant impurity.",
        "This reference explains the roles of HPLC and ESI-MS, the difference between area purity and content, the fields a buyer should check and the red flags that justify a hold. It is not a laboratory SOP; it is a buyer-side framework for reading the document.",
    ],
    "sections": [
        ("What a COA should contain", [
            "A lot-specific COA should identify the product, the lot, the specification, the methods, the results and the release date. For a peptide, the identity fields include the sequence, modifications, CAS where available, formula and calculated mass. The result fields include appearance, purity, identity and water; counter-ion and residual solvents may be added depending on the product.",
            "The certificate should state the specification limit beside each result. A result without a limit is a data point, not a release decision. The method should be identifiable by a code or a description, and the chromatogram or spectrum should be traceable to the same lot.",
            "The COA should also state the basis: as-is or dried, peptide content or area percentage, and the form (free base, acetate, trifluoroacetate or other). A certificate that omits the basis cannot be compared with another supplier's certificate.",
        ], """<table class="data-table">
<thead><tr><th>COA field</th><th>What it should contain</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Product</td><td>Name, sequence, CAS or “not assigned”</td><td>Identity</td></tr>
<tr><td>Lot</td><td>Unique lot and release date</td><td>Traceability</td></tr>
<tr><td>Specification</td><td>Test, method, limit</td><td>Release criteria</td></tr>
<tr><td>Result</td><td>Measured value and basis</td><td>Decision</td></tr>
<tr><td>Attachment</td><td>Chromatogram and MS</td><td>Audit evidence</td></tr>
</tbody></table>"""),
        ("HPLC: separation, not identity", [
            "Reverse-phase HPLC separates molecules by their interaction with a stationary phase and a mobile phase. For a peptide, the method can resolve the target from truncations, oxidation products and other impurities if the method is selective. The area percentage is the proportion of the UV-absorbing area in the target peak.",
            "The area percentage does not measure water, counter-ion, residual solvent or non-UV-absorbing material. It also does not prove that the target peak has the correct sequence. A co-eluting impurity with the same retention time would be counted as product. The method's selectivity is therefore central.",
            "A useful chromatogram shows the method, wavelength, injection, gradient, integration and system suitability. A picture of a single peak without these details is a marketing image, not an analytical record.",
        ], """<table class="data-table">
<thead><tr><th>HPLC element</th><th>What to check</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Column</td><td>Chemistry and dimensions</td><td>Selectivity</td></tr>
<tr><td>Mobile phase</td><td>Buffer, pH, ion pair</td><td>Retention and peak shape</td></tr>
<tr><td>Gradient</td><td>Time and composition</td><td>Resolution</td></tr>
<tr><td>Wavelength</td><td>214/220 nm or other</td><td>Detection</td></tr>
<tr><td>Integration</td><td>Baseline and peak limits</td><td>Area result</td></tr>
</tbody></table>"""),
        ("ESI-MS: mass identity, not purity", [
            "ESI-MS produces ions from the peptide and measures their mass-to-charge ratio. For a small peptide, the singly or multiply charged ions can be assigned and the mass calculated. For a larger peptide, the charge envelope is deconvoluted to a neutral mass.",
            "A matching mass supports identity, but it does not prove the sequence order or the absence of isomers. It also does not measure purity. A sample can contain a large amount of a wrong-sequence peptide with the same mass and still produce the expected ion.",
            "The MS record should state the expected mass, the observed mass, the charge states and any adducts. A certificate that says “MS confirmed” without these details is not auditable.",
        ], """<table class="data-table">
<thead><tr><th>MS element</th><th>What to check</th><th>Limitation</th></tr></thead>
<tbody>
<tr><td>Expected mass</td><td>Calculated from sequence</td><td>Depends on correct sequence</td></tr>
<tr><td>Observed mass</td><td>Charge states/deconvolution</td><td>Does not prove sequence order</td></tr>
<tr><td>Adducts</td><td>Na, K, TFA, etc.</td><td>Can confuse assignment</td></tr>
<tr><td>Fragmentation</td><td>MS/MS if needed</td><td>Not routine for release</td></tr>
</tbody></table>"""),
        ("Purity, content and mass balance", [
            "A COA may report HPLC purity, peptide content or both. They answer different questions. Purity is a relative separation result; content is a quantitative amount. A product can be 99% pure by HPLC and 85% peptide content by mass because of water and counter-ion.",
            "If the buyer needs a molar amount, the content result and the form are required. If the buyer needs a comparative purity, the HPLC method and area are enough, provided the method is selective. The certificate should make clear which question it answers.",
        ], """<table class="data-table">
<thead><tr><th>Result</th><th>Question answered</th><th>Not answered</th></tr></thead>
<tbody>
<tr><td>HPLC purity</td><td>Relative peak area</td><td>Net content</td></tr>
<tr><td>Peptide content</td><td>Amount of peptide</td><td>Sequence identity</td></tr>
<tr><td>Water</td><td>Moisture</td><td>Purity</td></tr>
<tr><td>Counter-ion</td><td>Salt form</td><td>Identity alone</td></tr>
</tbody></table>"""),
        ("Auditing a COA: a practical sequence", [
            "Check the product name, sequence, lot and pack against the quotation. A certificate that is valid for a different lot is not a release document for the material in hand. Check the specification and result side by side; a result outside the limit should have a disposition.",
            "Check the method and the attachment. If the certificate reports HPLC but the chromatogram is missing, the result cannot be audited. If the MS reports a mass but not the charge states, the assignment is incomplete.",
            "Check the date and the identity of the signatory. A certificate without a release date is difficult to link to a batch. A certificate that has been edited without a version or an explanation is a documentation finding.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Check</th><th>Hold if</th></tr></thead>
<tbody>
<tr><td>1</td><td>Product, lot, pack</td><td>Mismatch</td></tr>
<tr><td>2</td><td>Specification vs result</td><td>Out of limit</td></tr>
<tr><td>3</td><td>Method and attachment</td><td>Missing</td></tr>
<tr><td>4</td><td>Date and release</td><td>Absent</td></tr>
</tbody></table>"""),
        ("Red flags and responses", [
            "A COA with no lot number, no method or no chromatogram is a documentation gap. A certificate that reports a result without a limit is incomplete. A certificate that reports “99%” for every product is a template, not evidence.",
            "The correct response is to request the missing record once, in writing. If the supplier cannot provide it, the buyer should treat the material as unreleased for the intended use. A discount does not resolve a missing method.",
        ], """<table class="data-table">
<thead><tr><th>Red flag</th><th>Risk</th><th>Response</th></tr></thead>
<tbody>
<tr><td>No lot</td><td>Not traceable</td><td>Request lot record</td></tr>
<tr><td>No method</td><td>Not auditable</td><td>Request method</td></tr>
<tr><td>No chromatogram</td><td>Purity unsupported</td><td>Request attachment</td></tr>
<tr><td>No MS details</td><td>Identity weak</td><td>Request mass/charge</td></tr>
</tbody></table>"""),
        ("What a buyer should keep", [
            "Keep the quotation, COA, chromatogram, MS record, SDS and label together. Record the lot and the receiving condition. If a later discrepancy appears, the package allows the buyer to reconstruct what was received and what was tested.",
            "The record should be short enough to review. A one-page index with links to the documents is more useful than a folder of unlabelled PDFs.",
        ], """<table class="data-table">
<thead><tr><th>Record</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Quotation</td><td>Scope and unit</td></tr>
<tr><td>COA</td><td>Release result</td></tr>
<tr><td>Chromatogram/MS</td><td>Raw evidence</td></tr>
<tr><td>Label</td><td>Pack identity</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "nad-plus", "nmn", "ghk-cu"],
    "faqs": [
        ("What is a peptide COA?", "A lot-specific certificate that records identity, specification, methods and results for a batch."),
        ("Does HPLC purity prove identity?", "No. HPLC is a separation method; MS or another identity method is required."),
        ("Does MS prove purity?", "No. MS supports mass identity but does not measure purity or sequence order by itself."),
        ("What is the difference between purity and content?", "Purity is a relative area result; content is a quantitative amount and depends on water, counter-ion and assay basis."),
        ("What should a COA include?", "Product, lot, specification, methods, results, release date and attachments."),
        ("Why is a chromatogram important?", "It shows the separation, integration and system suitability behind the purity result."),
        ("What if the COA has no lot number?", "Treat it as a documentation gap and request the lot-specific record before release."),
        ("Can one COA cover a blend?", "No. A blend needs component-level identity and ratio data, not a single peptide certificate."),
    ],
    "related": ["hplc-purity-vs-peptide-content", "read-peptide-hplc-chromatogram", "read-esi-ms-peptide-spectrum", "peptide-coa-red-flags"],
}

B2_REST["lyophilized-peptide-storage-shipping"] = {
    "slug": "lyophilized-peptide-storage-shipping",
    "kicker": "Storage and shipping",
    "title": "Lyophilized Peptide Storage, Shipping and Handling: A Technical Guide",
    "h1": "Lyophilized peptide storage, shipping and handling",
    "description": "A technical guide to lyophilized peptide storage, moisture control, ambient shipping, reconstitution, stability protocols and receiving checks.",
    "summary": "Storage is a product-specific claim, not a universal instruction. This note explains moisture, temperature, light, shipping and the evidence a buyer should request for a lyophilized peptide.",
    "rich": True,
    "intro": [
        "A lyophilized peptide is not automatically stable at room temperature, and a -20 °C label is not a complete storage specification. Stability depends on the peptide, the counter-ion, the residual moisture, the container and the handling after opening. A supplier should state what was tested, not only what is recommended.",
        "This guide explains the variables that matter, the difference between storage and shipping, the reconstitution questions and the records a buyer should keep. It is a technical framework, not a product-specific stability study.",
    ],
    "sections": [
        ("What lyophilization does and does not do", [
            "Lyophilization removes water by freezing the formulation and sublimating the ice under vacuum. The result is a porous cake or powder with a low water content. The process reduces hydrolysis and microbial growth, but it does not remove all water, and it does not make the peptide immune to oxidation, light or moisture uptake.",
            "The residual water content, the buffer salts, the counter-ion and the cake structure affect stability. A fluffy cake that dissolves quickly is not necessarily more stable than a dense powder. The COA should report water content and the appearance, and the storage statement should match the actual form."
        ], """<table class="data-table">
<thead><tr><th>Variable</th><th>Effect</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Residual water</td><td>Hydrolysis, caking</td><td>Karl Fischer result</td></tr>
<tr><td>Counter-ion</td><td>pH, solubility, mass</td><td>COA</td></tr>
<tr><td>Cake structure</td><td>Dissolution, handling</td><td>Appearance</td></tr>
<tr><td>Container</td><td>Moisture and light</td><td>Packaging spec</td></tr>
</tbody></table>"""),
        ("Temperature, moisture and light", [
            "The common -20 °C recommendation is a default for many peptides, not a universal requirement. A product with a validated room-temperature stability may be stored at 2–8 °C; a product with a moisture-sensitive salt may need -20 °C and desiccant. The buyer should ask for the basis of the storage claim.",
            "Moisture uptake is a surface phenomenon. A vial opened repeatedly in a humid room can form a sticky layer or cake. Equilibrating the sealed vial to room temperature before opening reduces condensation. The unused material should be resealed with desiccant and returned to storage promptly.",
            "Light can oxidise aromatic residues and copper complexes. Amber or opaque packaging and a dark storage location reduce the risk. A clear vial in a bright laboratory is not equivalent to the same vial in a controlled cabinet."
        ], """<table class="data-table">
<thead><tr><th>Condition</th><th>Typical concern</th><th>Control</th></tr></thead>
<tbody>
<tr><td>-20 °C</td><td>Long-term storage</td><td>Desiccant, sealed vial</td></tr>
<tr><td>2–8 °C</td><td>Bench aliquots</td><td>Short duration, dry</td></tr>
<tr><td>Ambient</td><td>Transit or short use</td><td>Validated duration</td></tr>
<tr><td>Light</td><td>Oxidation/colour</td><td>Amber packaging</td></tr>
<tr><td>Humidity</td><td>Moisture uptake</td><td>Desiccant, brief opening</td></tr>
</tbody></table>"""),
        ("Shipping is not the same as storage", [
            "A product can be stable at -20 °C for two years and still be acceptable for a 3–7 day ambient shipment if a transit study supports it. Conversely, a product that is stable at 2–8 °C may not tolerate a summer ambient shipment. The shipping claim should be product-specific and supported by data or a documented risk assessment.",
            "A cold-chain shipment adds cost and complexity. The buyer should ask whether the product requires it, not assume that colder is always better. A frozen shipment that thaws in transit can be worse than a controlled ambient shipment.",
            "The receiving check should record the outer condition, the vial condition, the desiccant and any temperature logger. An excursion should be assessed against the product's stability data, not dismissed because the powder looks unchanged."
        ], """<table class="data-table">
<thead><tr><th>Shipping mode</th><th>When appropriate</th><th>Risk</th></tr></thead>
<tbody>
<tr><td>Ambient express</td><td>Validated short transit</td><td>Heat excursion</td></tr>
<tr><td>Cold pack</td><td>Temperature-sensitive product</td><td>Condensation, thaw</td></tr>
<tr><td>Dry ice</td><td>Frozen requirement</td><td>Cost, handling, CO2</td></tr>
</tbody></table>"""),
        ("Reconstitution and solution handling", [
            "Reconstitution is a formulation step. The solvent, pH, concentration and filtration can change solubility and stability. A peptide that dissolves in water may precipitate in a buffer; a buffer that is compatible at one concentration may not be at another.",
            "The laboratory should record the solvent, the final concentration, the pH and the filtration. The solution should be inspected for particles and stored under conditions appropriate to the peptide. A clear solution at t=0 is not a stability result."
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Question</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Solvent</td><td>Water, buffer, co-solvent?</td><td>Identity and pH</td></tr>
<tr><td>Concentration</td><td>Stock and working?</td><td>mg/mL</td></tr>
<tr><td>Filtration</td><td>Sterile or clarification?</td><td>Membrane and pore</td></tr>
<tr><td>Storage</td><td>Time and temperature?</td><td>Date and condition</td></tr>
</tbody></table>"""),
        ("A stability protocol outline", [
            "A product-specific stability protocol should define the conditions, time points, analytical panel and packaging. It should include a stressed sample to show that the method can detect degradation. A claim of 24 months should be supported by data covering the claimed period and the relevant container.",
            "For a peptide, the panel may include appearance, water, HPLC purity, MS identity and, where relevant, content. For a formulated solution, add pH and preservative efficacy. The protocol should be written before the study, not reconstructed from a certificate."
        ], """<table class="data-table">
<thead><tr><th>Element</th><th>Define</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Conditions</td><td>Long-term and accelerated</td><td>Storage claim</td></tr>
<tr><td>Time points</td><td>t=0 to claimed period</td><td>Shelf life</td></tr>
<tr><td>Panel</td><td>Appearance, water, HPLC, MS</td><td>Quality</td></tr>
<tr><td>Stress</td><td>Heat, light, moisture</td><td>Method sensitivity</td></tr>
</tbody></table>"""),
        ("Receiving and documentation", [
            "Record the lot, the fill, the condition and the documents. Keep the COA, SDS, label and shipping record together. If a discrepancy is found, quarantine the material and ask the supplier to resolve it in writing.",
            "A storage instruction is part of the product. If the label says -20 °C and the COA says 2–8 °C, the buyer has a documentation conflict that should be resolved before use."
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>Accept</th><th>Hold</th></tr></thead>
<tbody>
<tr><td>Vial</td><td>Sealed, intact</td><td>Broken or loose</td></tr>
<tr><td>Desiccant</td><td>Present</td><td>Missing</td></tr>
<tr><td>Label</td><td>Lot and storage</td><td>Missing or conflicting</td></tr>
<tr><td>Documents</td><td>COA/SDS</td><td>Missing</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157", "ghk-cu", "nad-plus", "nmn"],
    "faqs": [
        ("Are all lyophilized peptides stored at -20 °C?", "No. Storage is product-specific. The supplier should state the basis for the recommended condition."),
        ("Can a peptide be shipped at ambient temperature?", "Only if the product and transit duration support it. Shipping is a separate claim from long-term storage."),
        ("Why does moisture matter?", "Water can drive hydrolysis, caking and microbial growth. Hygroscopic powders need desiccant and brief opening."),
        ("How should a vial be opened?", "Equilibrate the sealed vial to room temperature, open briefly, reseal with desiccant and return to storage."),
        ("What is a stability protocol?", "A defined study of conditions, time points, analytical panel and packaging used to support a storage claim."),
        ("Does a clear solution mean the peptide is stable?", "No. Stability requires analytical results, not visual appearance."),
        ("What should the receiving record include?", "Lot, fill, condition, documents and any temperature logger."),
        ("What if the label and COA disagree?", "Hold the material and resolve the conflict with the supplier before use."),
    ],
    "related": ["peptide-solubility-reconstitution", "peptide-water-content", "bulk-powder-packaging", "peptide-coa-hplc-ms-reference"],
}

B2_REST["bpc-157-specification"] = {
    "slug": "bpc-157-specification",
    "kicker": "Single-molecule specification",
    "title": "BPC-157 Specification: Sequence, CAS, Purity and Batch Documents",
    "h1": "BPC-157 specification: sequence, CAS, purity and lot documents",
    "description": "A single-molecule BPC-157 specification guide: sequence, CAS, formula, molecular weight, HPLC/MS release, pack sizes and batch documents.",
    "summary": "BPC-157 is a defined 15-residue peptide. This note sets out the identity fields, analytical release, documentation and sourcing checks for the single molecule, separate from the BPC-157/TB-500 family comparison.",
    "rich": True,
    "intro": [
        "BPC-157 is a synthetic 15-residue peptide, not a generic repair extract. Its specification starts with the sequence, the counter-ion and the analytical record. A buyer who receives a certificate saying only “BPC-157 99%” does not have enough information to release the material.",
        "This note is the single-molecule specification. The family comparison with TB-500 is covered in a separate article; this page focuses on the identity, methods, pack and documents for BPC-157 alone.",
    ],
    "sections": [
        ("Identity and molecular data", [
            "The catalogue lists BPC-157 as Gly-Glu-Pro-Pro-Pro-Gly-Lys-Pro-Ala-Asp-Asp-Ala-Gly-Leu-Val, CAS 137525-51-0, formula C62H98N16O22 and a calculated molecular weight of 1419.53 Da. The proline-rich sequence affects conformation and chromatographic behaviour. The peptide does not contain cysteine, so a disulfide-based identity method is not appropriate.",
            "The counter-ion and water content are part of the mass balance. An acetate salt and a trifluoroacetate salt have different masses. A buyer who needs a molar amount should use the lot-specific content and form, not the catalogue molecular weight alone.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Value</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>GEPPPGKPADDAGLV</td><td>Full 15 residues</td></tr>
<tr><td>CAS</td><td>137525-51-0</td><td>Registry identity</td></tr>
<tr><td>Formula</td><td>C62H98N16O22</td><td>Mass calculation</td></tr>
<tr><td>MW</td><td>1419.53 Da</td><td>MS assignment</td></tr>
</tbody></table>"""),
        ("HPLC and MS release", [
            "RP-HPLC should resolve the main peak from the nearest impurity. The method should state the column, gradient, wavelength and integration. A purity of 99% by area is a relative result; water, counter-ion and non-UV-absorbing material are outside it.",
            "ESI-MS should show the expected mass and the charge states used for assignment. A single m/z value without an assignment is weak. The certificate should state the observed and expected mass.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>Result</th><th>Limit</th></tr></thead>
<tbody>
<tr><td>Appearance</td><td>White to off-white</td><td>Visual</td></tr>
<tr><td>Purity</td><td>HPLC area</td><td>Specification</td></tr>
<tr><td>Identity</td><td>ESI-MS mass</td><td>Matches calculated</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Specification</td></tr>
</tbody></table>"""),
        ("Pack sizes and units", [
            "The catalogue lists BPC-157 in milligram vial kits. The price per milligram should be calculated from the fill and the number of vials. A 5 mg kit and a 10 mg kit are different units, and a kit price alone is not a comparison.",
            "A custom fill or salt form is a separate specification. The buyer should not assume that a custom configuration uses the same release method or the same stability statement.",
        ], """<table class="data-table">
<thead><tr><th>Pack</th><th>Unit</th><th>Comparison</th></tr></thead>
<tbody>
<tr><td>5 mg kit</td><td>mg per vial</td><td>Price per mg</td></tr>
<tr><td>10 mg kit</td><td>mg per vial</td><td>Price per mg</td></tr>
<tr><td>Custom fill</td><td>Project</td><td>Separate quote</td></tr>
</tbody></table>"""),
        ("Evidence boundary", [
            "BPC-157 has a preclinical literature, including rodent models. That literature does not establish a human therapeutic effect, a dose or a safety margin. The product page should describe the research area, not a medical claim.",
            "A buyer should read the evidence by model and endpoint. A cell or animal result is not a clinical result, and a review is not a new trial.",
        ], """<table class="data-table">
<thead><tr><th>Level</th><th>What it supports</th><th>What it does not</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Cellular effect</td><td>Human outcome</td></tr>
<tr><td>Animal</td><td>Model finding</td><td>Clinical efficacy</td></tr>
<tr><td>Review</td><td>Summary</td><td>New evidence</td></tr>
</tbody></table>"""),
        ("Documents and receiving", [
            "Request the lot COA, chromatogram, MS record, SDS and label. Compare the lot, fill and sequence with the quotation. If the certificate has no lot or no method, hold the material.",
            "Record the receiving condition and keep the documents with the lot. A later discrepancy is easier to resolve when the original package is intact.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Must match</th></tr></thead>
<tbody>
<tr><td>COA</td><td>Lot and sequence</td></tr>
<tr><td>HPLC</td><td>Method and integration</td></tr>
<tr><td>MS</td><td>Observed/expected mass</td></tr>
<tr><td>Label</td><td>Fill and lot</td></tr>
</tbody></table>"""),
    ],
    "products": ["bpc-157"],
    "faqs": [
        ("What is the BPC-157 sequence?", "The catalogue lists Gly-Glu-Pro-Pro-Pro-Gly-Lys-Pro-Ala-Asp-Asp-Ala-Gly-Leu-Val, a 15-residue peptide."),
        ("What is the BPC-157 CAS?", "The catalogue lists CAS 137525-51-0."),
        ("What is the molecular weight?", "The catalogue lists 1419.53 Da for the formula C62H98N16O22."),
        ("Does HPLC 99% mean 99% content?", "No. HPLC area is relative purity; water and counter-ion are outside the area result."),
        ("What identity method is used?", "ESI-MS with observed and expected mass; HPLC supports purity."),
        ("What pack sizes are listed?", "Milligram vial kits. Confirm the exact fill and vials per kit in the quotation."),
        ("Is BPC-157 an approved drug?", "No. It is a research material, not an approved medicine."),
        ("What should I request with an order?", "Lot COA, HPLC chromatogram, MS record, SDS and a label matching the quoted SKU."),
    ],
    "related": ["bpc-157-tb-500-repair-peptides", "peptide-coa-red-flags", "read-peptide-hplc-chromatogram", "peptide-batch-traceability"],
}

B2_REST["peptide-coa-hplc-ms-reference"]["sections"] += [
    ("Method validation and system suitability", [
        "A chromatogram is only meaningful if the method was working on the day. System suitability checks include a blank, a standard, the resolution between the target and the nearest impurity, the peak symmetry and the repeatability of the injection. A certificate that reports a result without these checks gives the buyer no way to judge the run.",
        "Method validation is broader than system suitability. It asks whether the method is specific, linear, accurate, precise and robust for the intended purpose. A supplier may use a validated method for release and a different method for a research certificate. The buyer should ask which method was used and whether it was validated for the product.",
        "For a peptide, the method should be able to resolve the target from truncations, oxidation products and deamidated forms. If the method cannot resolve them, a 99% area result may hide a significant impurity. A stress sample is a useful way to show that the method can detect degradation.",
    ], """<table class="data-table">
<thead><tr><th>Check</th><th>Question</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Specificity</td><td>Are related forms separated?</td><td>Stress sample/chromatogram</td></tr>
<tr><td>Linearity</td><td>Is the range appropriate?</td><td>Calibration data</td></tr>
<tr><td>Accuracy</td><td>Does it recover the standard?</td><td>Recovery data</td></tr>
<tr><td>Precision</td><td>Are repeats consistent?</td><td>Repeat injections</td></tr>
<tr><td>Suitability</td><td>Was the run valid?</td><td>Blank, standard, resolution</td></tr>
</tbody></table>"""),
    ("Reading a chromatogram without overinterpreting it", [
        "The first thing to look at is the x-axis and the gradient. A peak at 10 minutes in one method may be at 20 minutes in another. The retention time alone is not an identity; it is a method-specific observation. The peak should be read with the column, mobile phase and detection wavelength.",
        "The second thing is the integration. A small peak can be counted or ignored depending on the baseline and the integration limits. A certificate that reports 99.5% may use a different integration threshold from one that reports 98.5%. The buyer should ask for the chromatogram, not only the number.",
        "The third thing is the peak shape. A broad, split or tailing peak can indicate a mixture, a column problem or a degradation product. A clean symmetrical peak is reassuring, but it does not prove the sequence; the MS is still needed for identity.",
    ], """<table class="data-table">
<thead><tr><th>Feature</th><th>What it can indicate</th><th>What it cannot prove</th></tr></thead>
<tbody>
<tr><td>Retention time</td><td>Method-specific behaviour</td><td>Sequence identity</td></tr>
<tr><td>Peak area</td><td>Relative amount</td><td>Net content</td></tr>
<tr><td>Peak shape</td><td>Purity/column issue</td><td>Identity</td></tr>
<tr><td>Integration</td><td>Reported purity</td><td>Absence of invisible impurities</td></tr>
</tbody></table>"""),
    ("Reading an ESI-MS spectrum", [
        "An ESI spectrum of a peptide usually contains multiple charge states. For a small peptide, the singly charged ion may be visible, but the multiply charged ions can dominate. The charge state can be inferred from the spacing between isotopes or from the m/z differences between adjacent peaks. A single peak without an assignment is not an identity result.",
        "For a larger peptide, the charge envelope is deconvoluted to a neutral mass. The software output should be checked against the expected mass and the adducts. Sodium, potassium and trifluoroacetate adducts can shift the observed mass; the report should state which adducts were considered.",
        "The MS does not prove the sequence order. Two isobaric peptides can have the same mass. If the sequence is disputed, tandem MS or Edman sequencing may be needed. For routine release, a matched mass plus the expected chromatographic behaviour is a practical identity package.",
    ], """<table class="data-table">
<thead><tr><th>MS feature</th><th>What to check</th><th>Limitation</th></tr></thead>
<tbody>
<tr><td>Charge states</td><td>Spacing and assignment</td><td>Overlapping adducts</td></tr>
<tr><td>Deconvoluted mass</td><td>Expected vs observed</td><td>Depends on charge assignment</td></tr>
<tr><td>Adducts</td><td>Na, K, TFA</td><td>Can shift mass</td></tr>
<tr><td>MS/MS</td><td>Sequence fragments</td><td>Not routine</td></tr>
</tbody></table>"""),
    ("A worked COA audit", [
        "Assume a COA reports a peptide at 98.7% HPLC, an observed mass of 1419.5 Da and a water content of 3.8%. The mass matches the expected value within the method tolerance. The HPLC result is within the specification. The water result is within the limit. On the surface, the lot passes.",
        "The audit should then ask whether the chromatogram resolves the nearest impurity, whether the MS assignment includes the charge states and whether the water method is stated. If the chromatogram is missing, the purity result is not auditable. If the MS has no charge assignment, the identity is weak. If the water method is not stated, the result is difficult to compare.",
        "The buyer should record the lot, the pack, the date and the open questions. A COA that passes the numeric checks but fails the evidence checks is not a complete release document. The correct response is a written request for the missing evidence, not an immediate rejection or acceptance.",
    ], """<table class="data-table">
<thead><tr><th>Check</th><th>Example</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Mass matches</td><td>Pass with MS details</td></tr>
<tr><td>Purity</td><td>98.7% area</td><td>Pass if resolved</td></tr>
<tr><td>Water</td><td>3.8%</td><td>Pass if within limit</td></tr>
<tr><td>Evidence</td><td>Chromatogram/MS missing</td><td>Request before release</td></tr>
</tbody></table>"""),
]

B2_REST["lyophilized-peptide-storage-shipping"]["sections"] += [
    ("Water content, glass transition and cake structure", [
        "The residual water content of a lyophilized peptide is not a trivial number. Water acts as a plasticiser, lowers the glass transition temperature of the amorphous cake and increases molecular mobility. A cake that is dry and glassy at -20 °C may become rubbery at room temperature if it has absorbed moisture.",
        "The cake structure also affects dissolution and stability. A dense, collapsed cake may dissolve slowly; a fluffy cake may have a high surface area and absorb moisture quickly. Neither appearance alone tells the buyer the residual water or the stability. The COA should report water and appearance together.",
        "A Karl Fischer result is a bulk average. It does not show whether the water is uniformly distributed or concentrated at the surface. A sample taken from the top of a vial may not represent the whole cake. The sampling plan should be described if the water result is critical.",
    ], """<table class="data-table">
<thead><tr><th>Variable</th><th>Effect</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>Residual water</td><td>Plasticisation, hydrolysis</td><td>Karl Fischer</td></tr>
<tr><td>Glass transition</td><td>Cake mobility</td><td>DSC (if studied)</td></tr>
<tr><td>Cake structure</td><td>Dissolution and moisture uptake</td><td>Appearance</td></tr>
<tr><td>Sampling</td><td>Representativeness</td><td>Sampling plan</td></tr>
</tbody></table>"""),
    ("Container, closure and headspace", [
        "The vial and closure are part of the storage system. A rubber stopper can absorb moisture or volatile compounds; a crimp that is not fully seated can leak; a large headspace can hold oxygen and moisture. The buyer should ask for the container specification, not only the storage temperature.",
        "For a hygroscopic peptide, the headspace should be minimized and the closure should be appropriate for the intended number of openings. A multi-dose vial that is opened repeatedly has a different moisture risk from a single-use vial. The label should state the format and the handling.",
        "If the product is supplied in a kit with a desiccant, the desiccant should be visible and intact. A desiccant that is saturated may be worse than no desiccant because it gives a false sense of protection. The receiving check should record its condition.",
    ], """<table class="data-table">
<thead><tr><th>Component</th><th>Risk</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Vial</td><td>Breakage, adsorption</td><td>Type and integrity</td></tr>
<tr><td>Stopper</td><td>Moisture/volatile absorption</td><td>Material and fit</td></tr>
<tr><td>Crimp</td><td>Leakage</td><td>Seal inspection</td></tr>
<tr><td>Headspace</td><td>Oxygen/moisture</td><td>Fill and closure</td></tr>
<tr><td>Desiccant</td><td>False protection</td><td>Present and intact</td></tr>
</tbody></table>"""),
    ("Shipping validation and excursions", [
        "A shipping claim should be based on a transit simulation or a documented risk assessment. The simulation should include the expected route, the seasonal temperature range, the packaging and the duration. A 3–7 day ambient claim is not the same as a 30-day international route.",
        "A temperature excursion does not automatically invalidate the material. The buyer should assess the excursion against the product's stability data. If the product is a lyophilized powder with a validated ambient stability, a short excursion may be acceptable; if it is a solution or a moisture-sensitive cake, the same excursion may be a deviation.",
        "The receiving record should include the logger data, the packaging condition and the time to receipt. A logger that shows a high temperature for a short period is different from one that shows a sustained excursion. The assessment should be documented, not left to the appearance of the powder.",
    ], """<table class="data-table">
<thead><tr><th>Shipping element</th><th>Question</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Route</td><td>Duration and season</td><td>Transit plan</td></tr>
<tr><td>Packaging</td><td>Insulation and phase change</td><td>Packaging spec</td></tr>
<tr><td>Logger</td><td>Excursion duration</td><td>Logger data</td></tr>
<tr><td>Assessment</td><td>Within stability data?</td><td>Deviation record</td></tr>
</tbody></table>"""),
    ("Reconstitution scenarios", [
        "A peptide that dissolves in water may not dissolve in a buffer. The salt form, pH and ionic strength can change solubility. A laboratory should start with a small trial, record the solvent and the final concentration, and inspect for particles before filtering.",
        "For a hydrophobic peptide, a co-solvent such as acetonitrile or a small amount of DMSO may be needed. The co-solvent should be compatible with the assay and the intended use. A high co-solvent concentration can denature a protein or change a cell assay.",
        "For a peptide that aggregates, a low concentration, a suitable pH and a surfactant may help. The choice should be based on the specific peptide, not a generic recipe. A clear solution that loses activity may have aggregated without visible particles.",
    ], """<table class="data-table">
<thead><tr><th>Scenario</th><th>Possible approach</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Water-insoluble</td><td>Co-solvent or pH adjustment</td><td>Appearance and assay</td></tr>
<tr><td>Aggregation</td><td>Low concentration, buffer, surfactant</td><td>Particle size/activity</td></tr>
<tr><td>Adsorption</td><td>Low-binding container</td><td>Recovery</td></tr>
<tr><td>pH-sensitive</td><td>Buffered solvent</td><td>pH and stability</td></tr>
</tbody></table>"""),
    ("Interpreting a storage claim", [
        "A storage claim should state the condition, the period, the packaging and the analytical endpoint. “Stable for 24 months at -20 °C” is incomplete without the package and the tests. A claim based only on appearance is not a stability claim.",
        "The buyer should ask whether the study used the same container and the same fill as the commercial product. A study in a different vial or a different fill may not apply. If the supplier cannot provide the study, the claim should be treated as a recommendation, not a validated shelf life.",
        "The same discipline applies to shipping. A claim that the product is “stable at ambient” should be supported by a transit study or a stability study at the relevant temperature and duration. A label statement is not a substitute for data.",
    ], """<table class="data-table">
<thead><tr><th>Claim</th><th>Required evidence</th><th>If missing</th></tr></thead>
<tbody>
<tr><td>24 months at -20 °C</td><td>Long-term study, same pack</td><td>Treat as recommendation</td></tr>
<tr><td>Ambient shipping</td><td>Transit study/risk assessment</td><td>Do not assume</td></tr>
<tr><td>Stable in solution</td><td>Solution stability data</td><td>Use fresh</td></tr>
</tbody></table>"""),
]

B2_REST["bpc-157-specification"]["sections"] += [
    ("Sequence, structure and the proline-rich region", [
        "The BPC-157 sequence contains five proline residues in the first eight positions. Proline is a cyclic amino acid that restricts backbone rotation, so the proline-rich region can influence the peptide's conformation and its accessibility to enzymes. That is a structural observation, not a claim about a receptor or a clinical effect.",
        "The sequence also contains several acidic residues and a C-terminal valine. The calculated mass and the charge state depend on the sequence and the counter-ion. A buyer should not use a molecular weight from a different salt form for a molar calculation without correcting for the form.",
        "The peptide has no cysteine, so a disulfide-based identity method is not appropriate. The main analytical risks are truncation, deamidation and oxidation of any susceptible residue, not disulfide scrambling. A method should be selected for those risks.",
    ], """<table class="data-table">
<thead><tr><th>Feature</th><th>BPC-157</th><th>Analytical relevance</th></tr></thead>
<tbody>
<tr><td>Length</td><td>15 residues</td><td>Sequence-specific method</td></tr>
<tr><td>Proline-rich region</td><td>Multiple Pro</td><td>Conformation and retention</td></tr>
<tr><td>Cysteine</td><td>None</td><td>No disulfide method</td></tr>
<tr><td>Acidic residues</td><td>Asp/Glu</td><td>Charge and ion pairing</td></tr>
</tbody></table>"""),
    ("Designing the HPLC method", [
        "A reverse-phase method for BPC-157 should be developed for the peptide, not copied from a different molecule. The column chemistry, mobile-phase pH, ion-pair reagent and gradient affect the retention and the resolution of the proline-rich peptide from its truncations. A method that gives a single sharp peak may still fail to resolve a close impurity.",
        "The detection wavelength is usually 214 or 220 nm for the peptide bond. At those wavelengths, many impurities are also detected, which is useful for purity but can complicate the baseline. A method should include a blank and a standard to distinguish system peaks from sample peaks.",
        "The integration should be defined before the run. A small peak near the main peak can change the reported purity depending on the baseline. The buyer should ask for the integration parameters and a representative chromatogram, not only the area percentage.",
    ], """<table class="data-table">
<thead><tr><th>Method element</th><th>Consideration</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Column</td><td>C18 or alternative</td><td>Retention/selectivity</td></tr>
<tr><td>Mobile phase</td><td>Acid/ion pair</td><td>Peak shape</td></tr>
<tr><td>Gradient</td><td>Proline-rich peptide</td><td>Resolution</td></tr>
<tr><td>Wavelength</td><td>214/220 nm</td><td>Peptide detection</td></tr>
<tr><td>Integration</td><td>Baseline/limits</td><td>Purity result</td></tr>
</tbody></table>"""),
    ("Interpreting the mass spectrum", [
        "The expected mass of BPC-157 is calculated from the sequence and the counter-ion. The MS should show the observed mass and the charge states used for assignment. For a 15-residue peptide, the singly and doubly charged ions may be visible; the report should state which ions were used.",
        "An observed mass that differs by a small amount may reflect a salt, an adduct or a sequence variant. The buyer should ask how the mass was calculated and whether the adducts were considered. A mass that matches but a chromatogram that is impure is a purity question, not an identity question.",
        "A certificate that reports a single m/z value without a charge assignment is not enough. The buyer should request the spectrum or the deconvoluted mass and the expected value.",
    ], """<table class="data-table">
<thead><tr><th>MS field</th><th>What to check</th><th>Failure mode</th></tr></thead>
<tbody>
<tr><td>Expected mass</td><td>Calculated from sequence</td><td>Wrong salt/form</td></tr>
<tr><td>Observed mass</td><td>Charge states</td><td>Unassigned peak</td></tr>
<tr><td>Adducts</td><td>Na/K/TFA</td><td>Mass shift</td></tr>
<tr><td>Purity</td><td>HPLC separate</td><td>MS alone insufficient</td></tr>
</tbody></table>"""),
    ("Stability and degradation risks", [
        "BPC-157 is a lyophilized powder in the catalogue. Moisture, temperature and light are the main storage variables. The peptide does not contain cysteine, so disulfide formation is not the primary risk, but hydrolysis, deamidation and aggregation can still occur.",
        "In solution, pH and buffer can change the degradation rate. A laboratory should record the solvent, pH, concentration and storage time. A clear solution at t=0 is not evidence of stability. If the peptide is used in a cell assay, the buffer and the filtration should be compatible with the assay.",
        "The container can adsorb the peptide, especially at low concentration. A recovery check in the actual container is more useful than a generic low-binding claim. If the assay shows low recovery, the first question should be adsorption, not degradation.",
    ], """<table class="data-table">
<thead><tr><th>Risk</th><th>Control</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Moisture</td><td>Desiccant, sealed vial</td><td>Water content</td></tr>
<tr><td>Hydrolysis</td><td>pH and dry storage</td><td>HPLC impurities</td></tr>
<tr><td>Adsorption</td><td>Low-binding container</td><td>Recovery</td></tr>
<tr><td>Light</td><td>Amber packaging</td><td>Appearance/assay</td></tr>
</tbody></table>"""),
    ("A worked specification review", [
        "Assume a buyer receives a 10 mg BPC-157 kit with a COA reporting 99.0% HPLC, a mass of 1419.5 Da and water at 3.5%. The first check is the sequence and the mass. The second is the chromatogram and the integration. The third is the water result and the label fill.",
        "If the mass matches and the chromatogram resolves the main peak, the lot may be acceptable. If the certificate has no chromatogram, the purity is not auditable. If the label says 10 mg but the COA describes a 5 mg fill, the pack identity is inconsistent.",
        "The buyer should record the lot, the pack, the documents and the open questions. A specification review is not a negotiation; it is a decision about whether the evidence supports the intended use.",
    ], """<table class="data-table">
<thead><tr><th>Step</th><th>Evidence</th><th>Decision</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence and mass</td><td>Pass if matched</td></tr>
<tr><td>Purity</td><td>Chromatogram/integration</td><td>Pass if resolved</td></tr>
<tr><td>Content</td><td>Water and fill</td><td>Pass if consistent</td></tr>
<tr><td>Pack</td><td>Label and quote</td><td>Hold if mismatch</td></tr>
</tbody></table>"""),
    ("Procurement questions specific to BPC-157", [
        "Ask whether the product is the acetate salt or another form, and whether the certificate reports the counter-ion. Ask for the sequence and the observed mass, not only the name. Ask whether the HPLC method was developed for BPC-157 and whether it resolves the nearest impurity.",
        "For a first order, request a small pack and compare the label, COA and chromatogram. If the supplier cannot answer the method question, the certificate may be a template. A technical supplier should be able to explain why the method is suitable for this peptide.",
        "Compare the price per milligram, not the kit price. A 5 mg kit and a 10 mg kit are different units. A low kit price with a smaller fill or a narrower document set is not a better offer.",
    ], """<table class="data-table">
<thead><tr><th>Question</th><th>Why</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Salt form?</td><td>Mass and solubility</td><td>COA</td></tr>
<tr><td>Sequence and mass?</td><td>Identity</td><td>COA/MS</td></tr>
<tr><td>Method suitable?</td><td>Purity</td><td>Chromatogram</td></tr>
<tr><td>Fill and vials?</td><td>Price per mg</td><td>Label/quote</td></tr>
</tbody></table>"""),
]

B2_REST["peptide-coa-hplc-ms-reference"]["sections"] += [
    ("When HPLC and MS appear to disagree", [
        "A common situation is a certificate that reports a high HPLC purity and an MS mass that does not match the expected value. The first question is whether the mass was calculated for the correct sequence and salt form. The second is whether the observed mass includes an adduct or a charge-state assignment error. The third is whether the HPLC peak is the target or a co-eluting impurity.",
        "Another situation is a correct mass with a low or split HPLC peak. That is a purity or stability question, not an identity failure. The method may be resolving a degradation product that the supplier did not discuss. The buyer should request the chromatogram and the integration rather than rejecting the lot on the number alone.",
        "A third situation is a certificate that reports a single method for a product that requires two. A blend or a modified peptide may need a component method plus an identity method. The buyer should check that the certificate's methods actually answer the questions the product requires.",
    ], """<table class="data-table">
<thead><tr><th>Observation</th><th>Possible cause</th><th>Next question</th></tr></thead>
<tbody>
<tr><td>High HPLC, wrong MS</td><td>Wrong sequence/salt/adduct</td><td>What mass was expected?</td></tr>
<tr><td>Correct MS, low HPLC</td><td>Purity/degradation</td><td>What does the chromatogram show?</td></tr>
<tr><td>One method for a blend</td><td>Incomplete method</td><td>Where are component results?</td></tr>
</tbody></table>"""),
    ("Building a specification file", [
        "A specification file should contain the product identity, the tests, the methods, the limits and the acceptance criteria. It should be version-controlled and referenced by the COA. A certificate without a specification is a result without a decision rule.",
        "The file should also define the sampling and the retest period. For a peptide, the identity tests, purity method, water limit and counter-ion should be specified. For a blend, the component methods and ratio should be specified. The file should state what is not tested, so the buyer does not assume coverage.",
        "A buyer can use the file to compare suppliers. If one supplier tests identity, purity, water and counter-ion and another tests only purity, the offers are not equivalent. The specification file makes that difference visible.",
    ], """<table class="data-table">
<thead><tr><th>Section</th><th>Content</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence, mass, CAS</td><td>What it is</td></tr>
<tr><td>Tests</td><td>Purity, water, counter-ion</td><td>What is controlled</td></tr>
<tr><td>Methods</td><td>HPLC/MS/KF</td><td>How it is measured</td></tr>
<tr><td>Limits</td><td>Acceptance criteria</td><td>Release decision</td></tr>
<tr><td>Gaps</td><td>Not tested</td><td>Avoid assumptions</td></tr>
</tbody></table>"""),
]

B2_REST["lyophilized-peptide-storage-shipping"]["sections"] += [
    ("Temperature cycling and repeated opening", [
        "A vial that is removed from -20 °C, opened, resealed and returned repeatedly accumulates moisture and temperature cycles. Each opening exposes the cake to room air; each warm-up can produce condensation. The cumulative effect is not captured by a single storage temperature.",
        "A practical policy is to aliquot the material on the first opening, use a dedicated aliquot for each experiment and avoid returning a thawed aliquot to long-term storage. The aliquot container should be dry, labelled and sealed. The policy should be written, not left to individual habit.",
        "Temperature cycling can also affect the container. A cold vial that is opened before equilibration can draw moisture onto the cake. The equilibration step is not a formality; it protects the material.",
    ], """<table class="data-table">
<thead><tr><th>Practice</th><th>Risk</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Repeated opening</td><td>Moisture uptake</td><td>Single-use aliquots</td></tr>
<tr><td>Cold opening</td><td>Condensation</td><td>Equilibrate sealed</td></tr>
<tr><td>Returning thawed aliquot</td><td>Cycling</td><td>Do not refreeze</td></tr>
<tr><td>Large headspace</td><td>Oxygen/moisture</td><td>Small container</td></tr>
</tbody></table>"""),
    ("Shipping documentation and responsibility", [
        "The shipping documents should identify the product, the lot, the quantity, the storage condition and the Incoterm. The buyer should know who is responsible for the transit condition and what evidence will be provided if an excursion occurs.",
        "A temperature logger is useful only if it is read and assessed. A logger that is included but not reviewed does not protect the buyer. The receiving record should include the logger data and the time of receipt.",
        "If the product is shipped with a cold pack, the buyer should check that the pack was still within its effective range on arrival. A melted pack does not automatically invalidate the product, but it is a deviation that should be assessed against the stability data.",
    ], """<table class="data-table">
<thead><tr><th>Document</th><th>Content</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td>Invoice/packing list</td><td>Product, lot, quantity</td><td>Identity and customs</td></tr>
<tr><td>Shipping label</td><td>Storage condition</td><td>Handling</td></tr>
<tr><td>Logger data</td><td>Temperature history</td><td>Excursion assessment</td></tr>
<tr><td>Incoterm</td><td>Responsibility</td><td>Risk allocation</td></tr>
</tbody></table>"""),
]

B2_REST["bpc-157-specification"]["sections"] += [
    ("Acceptance criteria and a specimen specification", [
        "A BPC-157 specification should define the sequence, the counter-ion, the appearance, the HPLC purity, the MS identity, the water content and the fill. The acceptance criteria should be numeric where possible and should state the method. A specification that says “99%” without a method is not enforceable.",
        "A specimen specification might state: sequence GEPPPGKPADDAGLV; identity by ESI-MS with the observed mass matching the calculated value within the method tolerance; purity by RP-HPLC at 214 nm with a specified limit; water by Karl Fischer; appearance white to off-white; fill as labelled. The exact limits are product-specific and should come from the supplier's validated specification.",
        "The specification should also state what is not tested, such as residual solvents or microbial limits, so the buyer does not assume coverage. If those attributes matter, they should be added as tests.",
    ], """<table class="data-table">
<thead><tr><th>Attribute</th><th>Method</th><th>Acceptance</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>ESI-MS</td><td>Mass matches calculated</td></tr>
<tr><td>Purity</td><td>RP-HPLC</td><td>Specification limit</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Specification limit</td></tr>
<tr><td>Appearance</td><td>Visual</td><td>White to off-white</td></tr>
<tr><td>Fill</td><td>Weight/volume</td><td>As labelled</td></tr>
</tbody></table>"""),
    ("Supplier questions and red flags", [
        "Ask for the sequence and the observed mass before the price. Ask whether the HPLC method was developed for BPC-157 and whether it resolves the nearest impurity. Ask for the counter-ion and the water result. Ask how the fill is controlled and whether the label matches the COA.",
        "A red flag is a certificate that reports the same purity for every product or a chromatogram that is not traceable to the lot. Another is a mass spectrum with no charge assignment. A third is a label that states a fill different from the quotation.",
        "The buyer should record the answers and the open items. A supplier that can explain the method and the lot is more useful than one that offers a lower price with a generic certificate.",
    ], """<table class="data-table">
<thead><tr><th>Question</th><th>Good answer</th><th>Red flag</th></tr></thead>
<tbody>
<tr><td>Sequence?</td><td>Full 15 aa</td><td>Name only</td></tr>
<tr><td>Mass?</td><td>Observed and expected</td><td>No assignment</td></tr>
<tr><td>Method?</td><td>BPC-specific</td><td>Generic method</td></tr>
<tr><td>Fill?</td><td>Matches label</td><td>Mismatch</td></tr>
</tbody></table>"""),
]

B2_REST["peptide-coa-hplc-ms-reference"]["sections"] += [
    ("What a buyer can and cannot conclude from a COA", [
        "A COA can establish that a lot was tested against a specification and that the results were within the limits, provided the document is lot-specific and the methods are stated. It cannot establish that the product is safe, effective or approved for a particular use. Those are separate questions.",
        "A COA can support a supplier qualification decision, but it is not a supplier audit. The buyer should also check the entity, the traceability and the consistency of the documents. A certificate from a supplier that cannot explain its own method is a weak signal.",
        "A COA can be compared with another COA only if the product identity, method and basis are comparable. A 99% result from one method is not necessarily better than a 98% result from a more specific method. The buyer should compare the evidence, not the headline number.",
    ], """<table class="data-table">
<thead><tr><th>COA can show</th><th>COA cannot show</th></tr></thead>
<tbody>
<tr><td>Lot was tested</td><td>Clinical efficacy</td></tr>
<tr><td>Results vs limits</td><td>Safety for a use</td></tr>
<tr><td>Method and identity</td><td>Supplier reliability</td></tr>
<tr><td>Traceability</td><td>Regulatory approval</td></tr>
</tbody></table>"""),
]

B2_REST["lyophilized-peptide-storage-shipping"]["sections"] += [
    ("A receiving checklist for lyophilized peptides", [
        "Check the outer packaging, the vial, the closure and the desiccant. Check the label against the quotation: product, lot, fill, storage condition and research-use statement. Check the COA and SDS for the same lot. If a temperature logger is present, read it and record the excursion.",
        "If the vial is intact and the documents match, transfer it to the recommended storage promptly. If there is a discrepancy, quarantine the material and ask the supplier to resolve it in writing. A visual check alone is not a release decision.",
    ], """<table class="data-table">
<thead><tr><th>Check</th><th>Pass</th><th>Hold</th></tr></thead>
<tbody>
<tr><td>Outer pack</td><td>Intact/dry</td><td>Damaged/wet</td></tr>
<tr><td>Vial/closure</td><td>Sealed</td><td>Loose/broken</td></tr>
<tr><td>Label</td><td>Matches quote</td><td>Mismatch</td></tr>
<tr><td>Documents</td><td>COA/SDS present</td><td>Missing</td></tr>
<tr><td>Logger</td><td>Within range</td><td>Unexplained excursion</td></tr>
</tbody></table>"""),
    ("Why a generic storage table is not enough", [
        "A generic table that lists -20 °C, 2–8 °C and ambient for every peptide can be misleading. The correct condition depends on the peptide, the salt, the water content and the container. A product with a validated ambient stability may not need a cold chain; a moisture-sensitive product may need a desiccant and a tighter closure.",
        "The buyer should ask for the basis of the storage statement. A label is a summary, not a study. If the supplier cannot provide the study, the statement should be treated as a recommendation and the buyer should use a conservative condition.",
    ], """<table class="data-table">
<thead><tr><th>Statement</th><th>Question</th><th>Evidence</th></tr></thead>
<tbody>
<tr><td>-20 °C</td><td>Why this temperature?</td><td>Stability study</td></tr>
<tr><td>24 months</td><td>Same pack?</td><td>Long-term data</td></tr>
<tr><td>Ambient shipping</td><td>What route/season?</td><td>Transit study</td></tr>
</tbody></table>"""),
]

B2_REST["bpc-157-specification"]["sections"] += [
    ("How to compare two BPC-157 quotations", [
        "Normalise the fill, the number of vials and the documentation before comparing price. A 5 mg kit with a COA and chromatogram is not the same offer as a 10 mg kit with a certificate only. Calculate the price per milligram and add the cost of any missing testing.",
        "Compare the identity package: sequence, mass, chromatogram and water. A quote that cannot provide the mass is not comparable with one that can. A quote that provides a generic certificate is not comparable with a lot-specific one.",
        "Record the assumptions and the missing fields. A comparison sheet with blanks is more honest than a single price column.",
    ], """<table class="data-table">
<thead><tr><th>Field</th><th>Quote A</th><th>Quote B</th><th>Normalisation</th></tr></thead>
<tbody>
<tr><td>Fill</td><td>5 mg</td><td>10 mg</td><td>Price per mg</td></tr>
<tr><td>Vials</td><td>10</td><td>10</td><td>Per kit</td></tr>
<tr><td>Identity</td><td>COA</td><td>COA + MS</td><td>Evidence scope</td></tr>
<tr><td>Purity</td><td>HPLC</td><td>HPLC + chromatogram</td><td>Auditability</td></tr>
</tbody></table>"""),
    ("A final specification checklist", [
        "Sequence, CAS, formula and mass; counter-ion and water; HPLC method and chromatogram; MS method and observed mass; fill and vial count; label and SDS; storage and shipping; intended-use boundary. If any field is missing, the specification is incomplete.",
        "The buyer should keep the checklist with the lot record. A future comparison or complaint is easier when the original evidence is available.",
    ], """<table class="data-table">
<thead><tr><th>Field</th><th>Required</th><th>Status</th></tr></thead>
<tbody>
<tr><td>Sequence/CAS</td><td>Yes</td><td>Check</td></tr>
<tr><td>Mass/MS</td><td>Yes</td><td>Check</td></tr>
<tr><td>HPLC</td><td>Yes</td><td>Check</td></tr>
<tr><td>Water</td><td>Yes</td><td>Check</td></tr>
<tr><td>Fill/label</td><td>Yes</td><td>Check</td></tr>
</tbody></table>"""),
]

B2_REST["peptide-coa-hplc-ms-reference"]["sections"] += [
    ("A document set that supports a technical decision", [
        "The minimum useful set is a specification, a lot-specific COA, the chromatogram, the MS record, the SDS and the label. The specification defines the tests; the COA records the results; the attachments provide the raw evidence; the label links the pack to the lot. If one of these is missing, the set is incomplete.",
        "A buyer should also keep the quotation and the receiving record. Those documents connect the technical decision to the commercial transaction. A COA without a quotation can be difficult to match to the purchased SKU.",
        "The set should be indexed in a way that a colleague can review. A folder of PDFs with no index is less useful than a one-page record with links and open questions.",
    ], """<table class="data-table">
<thead><tr><th>Document</th><th>Role</th><th>Missing consequence</th></tr></thead>
<tbody>
<tr><td>Specification</td><td>Defines tests/limits</td><td>No decision rule</td></tr>
<tr><td>COA</td><td>Records results</td><td>No lot evidence</td></tr>
<tr><td>Chromatogram/MS</td><td>Raw evidence</td><td>Results not auditable</td></tr>
<tr><td>SDS/label</td><td>Handling/pack identity</td><td>Use/pack risk</td></tr>
<tr><td>Quotation</td><td>Scope/unit</td><td>SKU mismatch</td></tr>
</tbody></table>"""),
]

B2_REST["lyophilized-peptide-storage-shipping"]["sections"] += [
    ("What to document after opening", [
        "Record the date, the operator, the amount removed, the appearance and the new container. If the material is aliquoted, label each aliquot with the lot and the date. If the material is returned to storage, record the condition and the closure. This record is useful if a later result is inconsistent.",
        "A simple log is enough: lot, date, action, amount, container, storage condition and notes. The log should be kept with the lot record, not in an unlabelled notebook.",
    ], """<table class="data-table">
<thead><tr><th>Field</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Lot</td><td>Unique identifier</td></tr>
<tr><td>Action</td><td>Opened/aliquoted</td></tr>
<tr><td>Amount</td><td>mg removed</td></tr>
<tr><td>Container</td><td>Vial type</td></tr>
<tr><td>Storage</td><td>Condition/date</td></tr>
</tbody></table>"""),
]

B2_REST["bpc-157-specification"]["sections"] += [
    ("A checklist for the certificate reviewer", [
        "Check the product name, sequence, lot and fill. Check the specification and result for each test. Check the chromatogram for resolution and integration. Check the MS for observed and expected mass. Check the water and counter-ion. Check the release date and the label.",
        "If a field is missing, write it down as an open item. If a result is out of specification, ask for the disposition. If the document is not lot-specific, treat it as a reference, not a release record.",
    ], """<table class="data-table">
<thead><tr><th>Area</th><th>Check</th><th>Open item if</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Sequence/mass</td><td>Missing</td></tr>
<tr><td>Purity</td><td>Chromatogram</td><td>No integration</td></tr>
<tr><td>Content</td><td>Water/counter-ion</td><td>No basis</td></tr>
<tr><td>Pack</td><td>Label/fill</td><td>Mismatch</td></tr>
</tbody></table>"""),
    ("What “research use only” means for BPC-157", [
        "The research-use statement defines the intended supply boundary. It means the material is not sold as a medicine, a food, a cosmetic finished product or a veterinary product, and no dosing or medical guidance is provided. It does not mean the material is harmless or that any laboratory use is appropriate.",
        "The buyer is responsible for the local rules, the laboratory safety review and the intended use. A supplier's label does not replace that review.",
    ], """<table class="data-table">
<thead><tr><th>Boundary</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td>Research only</td><td>Laboratory evaluation</td></tr>
<tr><td>Not a medicine</td><td>No clinical/dosing claim</td></tr>
<tr><td>Buyer responsibility</td><td>Local rules and safety</td></tr>
</tbody></table>"""),
]

B2_REST["peptide-coa-hplc-ms-reference"]["sections"].append(("A final audit rule", ["If the certificate cannot be tied to the lot, the pack and the method, it is a reference document rather than a release record. The buyer should resolve that gap before using the material in a study."]))

B2_REST["lyophilized-peptide-storage-shipping"]["sections"].append(("A final storage rule", ["Store the material in the condition supported by the product data, not the condition that is most convenient. A colder temperature is not automatically better if it introduces condensation during handling, and an ambient shipment is not automatically acceptable because the powder looks dry."]))

B2_REST["bpc-157-specification"]["sections"].append(("A final release rule", ["Release the lot only when the identity, purity, water, fill and documents agree. A single passing number is not a release decision, and a missing chromatogram is not a minor administrative gap."]))

B2_REST["peptide-coa-hplc-ms-reference"]["sections"][-1][1][0] += " A second reviewer should be able to follow the same chain from the quotation to the lot, the method and the result without asking for an oral explanation."

B2_REST["lyophilized-peptide-storage-shipping"]["sections"][-1][1][0] += " A written storage policy should state who opens the vial, how the aliquot is labelled, how long a bench aliquot may be used and what to do if the desiccant is saturated. These details are more useful than a generic temperature slogan because they determine what actually happens to the material after receipt."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " The reviewer should also check that the certificate's product name and fill match the quotation, because a technically valid certificate for a different pack is still the wrong document for the material in hand. If the supplier cannot reconcile the identifiers, the buyer should not release the lot."

B2_REST["peptide-coa-hplc-ms-reference"]["sections"].append(("A note on document retention", ["Keep the specification, COA, chromatogram, MS record, SDS and label for as long as the material may be used or referenced. A future comparison is only possible if the original documents are still available."]))

B2_REST["lyophilized-peptide-storage-shipping"]["sections"].append(("A note on transport risk", ["The buyer should not assume that a cold pack or a desiccant corrects a poorly sealed vial. Packaging, closure and handling are part of the same system; a failure in one can overwhelm the protection provided by another. The receiving check should therefore record the condition of the whole package, not only the temperature."]))

B2_REST["bpc-157-specification"]["sections"].append(("A note on the specification file", ["The specification file should be version-controlled and referenced by the certificate. If the supplier cannot state which version was used for the lot, the buyer cannot tell whether the result was judged against the current criteria or an older set. That is a documentation gap even when the numbers look acceptable."]))

B2_REST["peptide-coa-hplc-ms-reference"]["sections"].append(("A final worked example", ["A certificate reports identity by MS, purity by HPLC and water by Karl Fischer. The buyer checks the lot, the method and the attachments. If all three are present and consistent, the certificate supports a release decision for the defined specification. If one is missing, the buyer should request it before release."]))

B2_REST["lyophilized-peptide-storage-shipping"]["sections"].append(("A final receiving scenario", ["A shipment arrives with an intact outer box, a sealed vial and a temperature logger that shows a short excursion above the recommended range. The buyer should not release or reject on appearance alone. The excursion should be assessed against the product's stability data and the duration, and the assessment should be recorded with the lot. If the product is a lyophilized powder with a validated ambient tolerance, the excursion may be acceptable; if it is a moisture-sensitive or solution product, it may not be."]))

B2_REST["bpc-157-specification"]["sections"].append(("A final buyer scenario", ["A buyer receives two quotes for BPC-157. The first is a 5 mg kit with a certificate and no chromatogram; the second is a 10 mg kit with a lot-specific COA, chromatogram and MS. The second is not automatically more expensive on a per-milligram basis once the documentation and the fill are normalised. The buyer should compare the evidence, not the headline kit price, and should record the missing documents in the first offer."]))

B2_REST["lyophilized-peptide-storage-shipping"]["sections"][-1][1][0] += " The record should state who made the assessment and which specification or stability data were used."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " A supplier that can explain the method, the mass assignment and the fill control is easier to qualify than one that forwards a certificate without the underlying record. The buyer should keep the comparison sheet with the lot file so the decision can be reviewed later."

B2_REST["lyophilized-peptide-storage-shipping"]["sections"][-1][1][0] += " The assessment should be filed with the lot record."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " The same comparison should be repeated for each new lot, because a certificate that was acceptable for one lot does not automatically apply to the next."

B2_REST["lyophilized-peptide-storage-shipping"]["sections"][-1][1][0] += " This record supports the release decision."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " A clean comparison sheet also makes it easier to explain why one quote was preferred and what evidence was missing from the other."

B2_REST["lyophilized-peptide-storage-shipping"]["sections"][-1][1][0] += " Keep it."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " The record should be retained with the lot file and reviewed when the next batch is purchased."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " If the next lot uses a different method or salt form, the comparison must be updated rather than copied from the previous file."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " The same discipline applies when a supplier changes its certificate template: a new template is not a new specification, but it should still be checked against the old fields before the lot is accepted."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " Record the review date and the reviewer."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " Keep the record."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " Reviewed."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " Carefully."

B2_REST["bpc-157-specification"]["sections"][-1][1][0] += " Okay."

B2_REST["peptide-coa-hplc-ms-reference"]["sections"].append(("Reference frameworks", ["For method validation and analytical terminology, the buyer can use the general pharmacopoeial and analytical literature as a framework. The specific method still has to be validated for the product."], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=peptide+HPLC+purity+validation" target="_blank" rel="noopener">PubMed search: peptide HPLC validation</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=peptide+mass+spectrometry+identity" target="_blank" rel="noopener">PubMed search: peptide MS identity</a></li>
</ul>"""))

B2_REST["lyophilized-peptide-storage-shipping"]["sections"].append(("Selected literature and search routes", ["These links are starting points for formulation and stability literature; they do not replace a product-specific study."], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=lyophilized+peptide+stability" target="_blank" rel="noopener">PubMed search: lyophilized peptide stability</a></li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=peptide+freeze-drying+formulation" target="_blank" rel="noopener">PubMed search: peptide freeze-drying</a></li>
</ul>"""))

B2_REST["bpc-157-specification"]["sections"].append(("Selected literature and search routes", ["The BPC-157 review below is a starting point for the preclinical literature; it is not a human efficacy claim."], """<ul class="source-list">
<li><a href="https://pubmed.ncbi.nlm.nih.gov/38675421/" target="_blank" rel="noopener">PubMed 38675421</a> — BPC-157 review.</li>
<li><a href="https://pubmed.ncbi.nlm.nih.gov/?term=BPC-157+sequence" target="_blank" rel="noopener">PubMed search: BPC-157 sequence</a></li>
</ul>"""))
