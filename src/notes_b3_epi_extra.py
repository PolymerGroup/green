# -*- coding: utf-8 -*-
"""Additional technical sections for B3["epithalon-pinealon-reference"].

Kept in a separate module so the base article in notes_b3.py stays readable.
Each entry mirrors the (heading, paragraphs, table-or-None) shape used by the
note renderer.
"""

EXTRA = {
    "epithalon-pinealon-reference": [
        ("Charge state, pH and column behaviour", [
            "Composition predicts behaviour. AEDG carries two acidic side chains, glutamic and aspartic acid, and a free C-terminal carboxyl, three acidic groups in all; its only basic group is the N-terminal amino group. EDR carries the same two acidic side chains and adds an arginine guanidinium, which stays protonated well above pH 7. That single difference sets the charge profile any method has to resolve.",
            "Estimated from residue pKa values, both peptides pass through net zero charge near pH 4. They are therefore cationic in the dilute acid used for most reversed-phase peptide methods, where 0.1% trifluoroacetic acid gives a pH near 2, and anionic in phosphate-buffered saline. The magnitudes differ: at pH 7.4 AEDG is roughly -2 and EDR roughly -1, because the arginine offsets one carboxylate. A buffer change can move a peak between the retained and unretained parts of a gradient, and the same arithmetic explains why EDR binds a cation exchanger more tightly at low pH while AEDG binds an anion exchanger more tightly at neutral pH.",
        ], """<table class="data-table">
<thead><tr><th>Property</th><th>AEDG</th><th>EDR</th><th>Analytical consequence</th></tr></thead>
<tbody>
<tr><td>Acidic side chains</td><td>Glu, Asp</td><td>Glu, Asp</td><td>Anionic above pH 4</td></tr>
<tr><td>Basic side chains</td><td>None</td><td>Arg</td><td>EDR keeps cation-exchange retention</td></tr>
<tr><td>Charge at pH ~2</td><td>about +1</td><td>about +2</td><td>Both retained as cations</td></tr>
<tr><td>Charge at pH 7.4</td><td>about -2</td><td>about -1</td><td>Both anionic in saline</td></tr>
<tr><td>Estimated pI</td><td>near 4</td><td>near 4</td><td>Lowest solubility near pI</td></tr>
</tbody></table>"""),
        ("Method development for short polar peptides", [
            "A four-residue peptide with no aromatic side chain gives a C18 phase little to hold. On a conventional 5-95% acetonitrile gradient over 20 minutes, AEDG can elute within the first few column volumes, close to the injection front, where retention time is least repeatable. A shallower gradient across a narrower organic range, or a phase chosen for polar analytes such as a mixed-mode, pentafluorophenyl or porous graphitic carbon column, is usually more productive than lengthening the run.",
            "Trifluoroacetic acid at 0.1% is the usual ion-pair reagent. It protonates the peptide, sharpens peaks and holds the mobile phase near pH 2. It also absorbs below about 220 nm, producing a rising baseline in an acetonitrile gradient read at 210-214 nm, and it reduces the positive-mode electrospray response compared with formic acid. The UV method and the confirmatory LC-MS method are therefore developed as a pair, not as one method used with two detectors.",
            "Injection solvent is a common and under-documented cause of distortion. A stock at 1 mg/mL in 50% acetonitrile, injected into a gradient starting at 5% organic, can break through as a split or fronted peak when the peptide is weakly retained. Dissolving in the weakest solvent that gives complete solution, and matching sample and standard matrices, removes most of the problem. Suitability should then cover retention time and area repeatability, tailing factor, resolution from the nearest related peak and a blank injection, with limits written before the run.",
        ], """<table class="data-table">
<thead><tr><th>Decision</th><th>What to check</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Gradient</td><td>Slope over the elution window</td><td>Weak retention needs shallow gradients</td></tr>
<tr><td>Ion-pair reagent</td><td>TFA for UV, formic acid for MS</td><td>Selectivity and response differ</td></tr>
<tr><td>Injection solvent</td><td>Weakest solvent that dissolves</td><td>Strong solvents distort early peaks</td></tr>
<tr><td>Wavelength</td><td>214 nm against a gradient blank</td><td>The mobile phase absorbs there too</td></tr>
</tbody></table>"""),
        ("Identity, purity, content and salt form", [
            "Three questions are routinely collapsed into one number. Identity asks whether the material is the intended sequence. Purity asks what fraction of the UV-absorbing material is the main peak. Content asks how much peptide is in the vial, which is a mass-balance question including water, counter-ion and residual solvent. A certificate can report 98% purity and 76% peptide content for one lot without contradiction.",
            "Mass is necessary but not sufficient. Isoaspartate has the same mass as aspartate, and D- and L-residues are isobaric, so a single [M+H]+ ion cannot distinguish an isomerised or epimerised batch from the intended one. For a three- or four-residue peptide, fragmentation can be too sparse to order the residues unambiguously. Identity is built from the synthesis record, the observed mass, an amino acid composition result where available and co-elution with a reference standard; NMR is the fallback when the sequence has to be proved rather than inferred.",
            "Salt form decides how much material is in the vial. AEDG has a free-peptide formula mass of 390.35 Da; a di-acetate salt weighs about 510 Da and a di-trifluoroacetate about 618 Da. A certificate quoting 390.35 is quoting the free molecule, not the powder on the balance. A buyer who needs a molar amount has to ask for the counter-ion, the water result and the assay basis together, because any one of them alone only restates the fill weight.",
        ], """<table class="data-table">
<thead><tr><th>Attribute</th><th>Question it answers</th><th>Typical record</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>Is it the intended sequence?</td><td>Mass plus synthesis record</td></tr>
<tr><td>Purity</td><td>How much of the signal is main peak?</td><td>HPLC area percentage</td></tr>
<tr><td>Content</td><td>How much peptide is in the vial?</td><td>Amino acid analysis or qNMR</td></tr>
<tr><td>Salt form</td><td>Which counter-ion is present?</td><td>Ion chromatography or titration</td></tr>
<tr><td>Water</td><td>How much moisture remains?</td><td>Karl Fischer</td></tr>
</tbody></table>"""),
        ("Degradation, adsorption and container effects", [
            "The sequence-specific risk in AEDG is the aspartate-glycine pair. Asp-Gly is the classic substrate for succinimide formation, a base-catalysed route that resolves to isoaspartate or aspartate. The product has the same mass as the starting peptide, so an MS identity check will not see it and only a separation method will. Keeping working solutions mildly acidic to neutral, avoiding alkaline conditions and heat, and looking for a shoulder at the same mass in the purity method are more useful controls than a general stability claim.",
            "Other pathways are less prominent here. Neither peptide contains methionine, cysteine, tryptophan or histidine, so oxidation is not the primary risk it is for longer sequences. Neither contains asparagine or glutamine, so deamidation is not the main route either. Arginine in EDR can hydrolyse to ornithine and urea under prolonged alkaline or thermal stress, and its guanidinium group reacts with aldehydes, which matters if a container or excipient introduces one.",
            "Adsorption is the failure mode most often mistaken for degradation. At 0.1-1 mg/mL, a short polar peptide can be lost to polypropylene, untreated glass and filtration membranes, and the loss grows as the amount shrinks. Low-binding tubes, few transfers, pre-rinsed filters and a recovery check by absorbance at 214 nm in the actual container test the container rather than the peptide. Repeated freeze-thaw of one stock is the second avoidable loss; single-use aliquots cost less than an experiment on material that has changed.",
        ], None),
        ("How to grade the evidence for each name", [
            "Evidence for a short peptide is not one quantity. A cell-culture result answers whether a preparation changed a measured endpoint in that model. An animal result adds distribution and a whole-organism response. A small human study adds variability, blinding and endpoint-validity problems of its own. Each level supports a narrower statement than the level below, and none of it transfers automatically between the two molecules in this note.",
            "For Epithalon the endpoints most often discussed are telomerase activity and telomere length, and the measurement method matters as much as the result. Telomere length by terminal restriction fragment analysis and by quantitative PCR are different assays with different error profiles, and telomerase activity is an enzyme measurement, not a telomere measurement. A change in one is not evidence of a change in the other. Reports also differ in whether the test article's sequence, purity and salt form were stated, which limits how far a single result can be generalised.",
            "For Pinealon the literature is smaller and weighted toward in vitro neural models, so it is a different evidence base rather than a second sample of the same one. A page that lists both products under a single research-area heading compresses two unequal literatures into one label.",
            "The useful test for a buyer is whether the claim matches what the design can support. 'Studied in a cell model' is defensible. 'Supports telomere maintenance' is a conclusion the buyer cannot verify from a catalogue, and a supplier should not present it as established.",
        ], """<table class="data-table">
<thead><tr><th>Level</th><th>Statement it supports</th><th>Statement it cannot</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>A response in a defined cell model</td><td>A whole-organism effect</td></tr>
<tr><td>Animal</td><td>A response at a stated dose and route</td><td>A human dose or outcome</td></tr>
<tr><td>Small human study</td><td>A signal that needs replication</td><td>Approval or general efficacy</td></tr>
<tr><td>Commentary</td><td>Context and hypothesis</td><td>New experimental evidence</td></tr>
</tbody></table>"""),
        ("Batch records and supplier audit questions", [
            "A certificate is a summary; the batch record is the evidence behind it. It should tie a lot number to a batch size, a synthesis date, a purification step, a lyophilization cycle, the fill weights and the release results, and show an investigation where a result was out of specification rather than a corrected number.",
            "Audit questions are about traceability rather than capability. Can a vial label be traced to a lot and the lot to a batch record? Who ran the assay, in-house or at a contract laboratory, and is the raw chromatogram available as well as the summary? Was the release method the same one used for stability, how are out-of-specification results handled, how is expiry assigned, and are reserve samples kept? Written answers qualify a supplier faster than a brochure.",
            "Some certificate patterns deserve a question rather than an assumption: a purity figure with no method or wavelength, a chromatogram identical across lots, third-party testing with no laboratory named, results listed without acceptance limits, a specification that appears only after the buyer asks. None of these proves a problem; each makes the batch harder to audit.",
        ], """<table class="data-table">
<thead><tr><th>Record</th><th>What it should show</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Lot number</td><td>Vial-to-batch link</td><td>Traceability</td></tr>
<tr><td>Raw analytical data</td><td>Chromatogram and spectrum</td><td>Checks the summary</td></tr>
<tr><td>Deviation file</td><td>Investigations and closure</td><td>Release integrity</td></tr>
<tr><td>Stability protocol</td><td>Timepoints and conditions</td><td>Basis for expiry</td></tr>
</tbody></table>"""),
        ("A worked comparison of two quotations", [
            "The arithmetic is simple once the certificate supplies the fields. Take two quotations for the same Epithalon specification, each a ten-vial kit with a nominal 10 mg fill. Quote A reports 6.0% water and 15.0% counter-ion and residue at a kit price index of 100. Quote B reports 4.0% water and 26.0% counter-ion at an index of 94. Peptide mass per vial is the fill multiplied by the non-water, non-counter-ion fraction.",
            "Quote B is 6% cheaper per kit and about 6% more expensive per milligram of peptide. As amount of substance, 79 mg of the 390.35 Da free peptide is about 202 µmol against about 179 µmol for 70 mg, so the cheaper kit delivers roughly 11% fewer moles. Neither quotation is wrong; they are priced on different bases. The comparison holds only when both certificates state water, counter-ion and assay basis, because without those fields the buyer is comparing fill weight and calling the result price.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Quote A</th><th>Quote B</th></tr></thead>
<tbody>
<tr><td>Nominal fill</td><td>10.0 mg</td><td>10.0 mg</td></tr>
<tr><td>Water, Karl Fischer</td><td>6.0%</td><td>4.0%</td></tr>
<tr><td>Counter-ion and residue</td><td>15.0%</td><td>26.0%</td></tr>
<tr><td>Calculated peptide per vial</td><td>7.9 mg</td><td>7.0 mg</td></tr>
<tr><td>Peptide per ten-vial kit</td><td>79 mg</td><td>70 mg</td></tr>
<tr><td>Kit price index</td><td>100</td><td>94</td></tr>
<tr><td>Index per mg peptide</td><td>12.7</td><td>13.4</td></tr>
</tbody></table>"""),
        ("Technical clarifications", [
            "These are the questions that recur once the identity and pack checks in the earlier sections have been passed.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Short answer</th></tr></thead>
<tbody>
<tr><td>Why has my solution lost peptide overnight?</td><td>Adsorption to the container or filter is the usual cause at low concentration; test recovery in the actual vessel before assuming degradation.</td></tr>
<tr><td>Can either peptide be measured at 280 nm?</td><td>No. Neither has tryptophan or tyrosine; use 214 nm with a qualified method, amino acid analysis or qNMR.</td></tr>
<tr><td>Does one clean HPLC peak prove the sequence?</td><td>No. Isoaspartate and D-epimers share the mass and may co-elute with the main peak.</td></tr>
<tr><td>Is 99% HPLC purity the same as 99% peptide?</td><td>No. Area percentage excludes water and counter-ion; content is a separate measurement.</td></tr>
<tr><td>Can one method serve both peptides?</td><td>Not without revalidation. The charge difference changes retention and the suitability limits.</td></tr>
<tr><td>Does the counter-ion change how much I weigh?</td><td>Yes. Weigh the salt and convert to free-peptide mass using the certificate values.</td></tr>
</tbody></table>"""),
    ],
}

EXTRA["epithalon-pinealon-reference"] = [s for s in EXTRA["epithalon-pinealon-reference"] if s[0] != "Technical clarifications"]
