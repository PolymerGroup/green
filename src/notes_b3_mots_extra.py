# -*- coding: utf-8 -*-
"""B3 extension: additional technical sections for the MOTS-c and SS-31 pair note.

Content is data only; notes.py renders it. Kept in a separate module so the
base article in notes_b3.py is not modified.
"""

EXTRA = {
    "mots-c-ss-31-mitochondrial": [
        ("Chemical differences that decide the method", [
            "The two molecules differ in nearly every property a method depends on. SS-31 has four residues and a mass of 639.80 Da. MOTS-c has sixteen residues and a mass near 2174 Da. In the acidic mobile phase of a typical reversed-phase method, SS-31 carries about three positive charges, from its D-arginine, its lysine and its N-terminus, while MOTS-c carries four or five, from Arg2, Arg13, Arg16, Lys14 and the N-terminus. Charge density changes how each peptide pairs with trifluoroacetate, and therefore how it retains and how sharp its peak is.",
            "Residue composition matters as much as length. SS-31 combines a cationic D-arginine with an aromatic dimethyltyrosine and a phenylalanine, a balance that gives it charge and lipophilicity at the same time. MOTS-c contains a hydrophobic block, Trp3, Tyr8, Ile9, Phe10, Tyr11 and Pro12, together with two methionines and a glutamine at position four. The block drives strong retention on C18 and makes carryover likely; the methionines create an oxidation series that any purity method has to resolve. A gradient that gives a sharp SS-31 peak in fifteen minutes may leave MOTS-c eluting late and broadly.",
        ], """<table class="data-table">
<thead><tr><th>Feature</th><th>SS-31</th><th>MOTS-c</th><th>Method consequence</th></tr></thead>
<tbody>
<tr><td>Residues</td><td>4</td><td>16</td><td>Different gradient window</td></tr>
<tr><td>Charge at acidic pH</td><td>About +3</td><td>About +4 to +5</td><td>Different ion pairing</td></tr>
<tr><td>Hydrophobic block</td><td>Small</td><td>Large</td><td>Later elution, carryover</td></tr>
<tr><td>Labile residues</td><td>Dmt</td><td>Met1, Met6, Trp3</td><td>Oxidation series to resolve</td></tr>
</tbody></table>"""),

        ("What the mitochondrial label asserts, and what it does not", [
            "For MOTS-c the label is genomic. The sequence is read from the 12S rRNA region of the mitochondrial genome, so the molecule has a reference sequence that exists independently of any supplier. That reference is useful for identity: a catalogue sequence can be compared with the published peptide. It says nothing about what happens when the same sequence arrives in a vial. Origin and uptake are separate questions, and the first does not answer the second.",
            "For SS-31 the label is physicochemical. The sequence is designed rather than encoded, a Szeto-Schiller peptide built from D-arginine, dimethyltyrosine, lysine and a phenylalanine amide. There is no genomic locus to compare against, so the supplier's specification has to carry the identity, including stereochemistry and the amide. Cardiolipin association is the research theme the design was built around; it is studied in membrane preparations, not assumed from the name.",
            "The documentation consequence is asymmetric: a MOTS-c lot can be checked against an external sequence record, while an SS-31 lot can only be checked against an internal specification. A supplier that treats both as name-only items has skipped the check that matters for each one.",
        ], """<table class="data-table">
<thead><tr><th>Label</th><th>Basis</th><th>Can be checked against</th><th>Does not assert</th></tr></thead>
<tbody>
<tr><td>Mitochondrial-derived</td><td>Sequence in the mitochondrial genome</td><td>Published 16-residue sequence</td><td>Uptake by mitochondria</td></tr>
<tr><td>Mitochondria-targeted</td><td>Designed D-Arg and Dmt sequence</td><td>Specification with D-form and amide</td><td>Delivery, potency or efficacy</td></tr>
</tbody></table>"""),

        ("Method design for a tetrapeptide", [
            "SS-31 behaves more like a small molecule than like a typical peptide. A 100 mm C18 column, water and acetonitrile with 0.1% trifluoroacetic acid, and a shallow gradient from about 10% to 45% organic over twenty minutes will usually place it in the middle of the run. The shallow slope is deliberate. The impurities that matter are close in structure: the free acid, a diastereomer at the arginine, a truncated sequence, an acetylated N-terminus. A steep generic gradient compresses those pairs into one peak.",
            "Detection at 214 nm captures the peptide bond, and a second channel at 280 nm captures the Dmt ring. The ratio of the two channels is a useful consistency check between lots, though it is not an identity test. Mass spectrometry supplies identity: the amide and the free acid differ by about 1 Da, which a retention time cannot distinguish but a mass spectrum can. Stereochemistry needs a separate experiment, usually acid hydrolysis followed by chiral derivatisation, for example with Marfey's reagent, and LC, because D- and L-arginine share a mass and behave almost identically on a reversed-phase column.",
            "Sample preparation deserves one small check. A dilute solution left overnight in an autosampler vial can lose a measurable fraction to the surface, so a low-binding vial and a same-day injection are the safer default.",
        ], None),

        ("Method design for a 16-mer", [
            "MOTS-c needs a different starting point. Its hydrophobic block raises retention, so elution occurs at a higher organic content and the gradient should be adjusted around the elution window rather than stretched across the whole run. Column temperature matters more than for a tetrapeptide, because small conformational changes shift retention and peak shape; hold the column at a constant 35 degrees Celsius. Trifluoroacetic acid sharpens the peak but suppresses electrospray signal, so an MS-compatible method often uses formic acid and accepts a slightly broader peak.",
            "The impurity profile is also more complex. Deletion sequences that differ by a single residue can elute close to the main peak, and the two methionines produce oxidation products at about +16 and +32 Da. Oxidised forms are more polar and usually elute earlier on C18, so the chromatogram should be inspected on both sides of the main peak instead of only for a leading shoulder. Carryover is a real risk: a hydrophobic 16-mer can stick in the injector and appear in the next blank, inflating a purity estimate or distorting a stability comparison.",
            "Stock solutions deserve their own check. A concentrated aqueous stock at neutral pH may aggregate or adsorb, and a dimethyl sulfoxide stock kept for weeks can oxidise the methionines. A fresh stock, a recorded solvent and an injection of the stock itself before dilution are more useful than a nominal concentration.",
        ], None),

        ("Charge states in electrospray mass spectra", [
            "Electrospray ionisation adds protons, so a peptide appears as a series of ions rather than a single peak, and the number of charges scales roughly with mass. A 640 Da peptide is mainly observed at charge states one and two; a 2174 Da peptide at three, four and five. MOTS-c ions fall near m/z 726, 544 and 436; SS-31 ions near m/z 641 and 321. A spectrum that shows a single ion at the nominal mass of a 16-mer is therefore unusual, and the reviewer should ask why.",
            "Isotope spacing is the quickest way to assign charge. Adjacent isotopes are separated by 1/z, so the spacing is about 1.0 for a singly charged ion, 0.5 for a doubly charged one, 0.33 for a triply charged one and 0.25 for a quadruply charged one. Once charge is known, neutral mass follows from (m/z multiplied by z) minus z. Deconvolution software does the same arithmetic, but a deconvoluted mass is only as good as the charge assignment behind it; a misassigned envelope yields a plausible and wrong mass.",
            "Adducts complicate the picture. Sodium replaces a proton and shifts the neutral mass by about 22 Da, potassium by about 38 Da, and trifluoroacetate can appear near +113 Da, most often in negative-mode spectra. An adduct series is not an impurity series: a chromatographic peak whose mass spectrum carries an extra 22 Da is a salt, not a failed synthesis. A lot record should list observed m/z values with charge labels and the deconvoluted mass, so that the assignment can be repeated rather than trusted.",
        ], """<table class="data-table">
<thead><tr><th>Species</th><th>Charge</th><th>m/z</th><th>Isotope spacing</th></tr></thead>
<tbody>
<tr><td>SS-31 [M+H]+</td><td>1</td><td>641</td><td>1.0</td></tr>
<tr><td>SS-31 [M+2H]2+</td><td>2</td><td>321</td><td>0.5</td></tr>
<tr><td>MOTS-c [M+3H]3+</td><td>3</td><td>726</td><td>0.33</td></tr>
<tr><td>MOTS-c [M+4H]4+</td><td>4</td><td>544</td><td>0.25</td></tr>
<tr><td>MOTS-c [M+5H]5+</td><td>5</td><td>436</td><td>0.2</td></tr>
</tbody></table>"""),

        ("Oxidation chemistry and mass shifts", [
            "Methionine oxidation adds one oxygen, a shift of about 16 Da, and it is the dominant degradation route for MOTS-c. With methionines at positions one and six, a partly oxidised lot can contain mono- and di-sulfoxide forms alongside the parent. Trp3 adds a second route: hydroxytryptophan is also a +16 product, while further oxidation gives N-formylkynurenine and related products at about +32 Da. These products are more polar than the parent and usually elute earlier, so a method that reports only the main peak area can miss a large oxidised fraction.",
            "The drivers are ordinary laboratory exposures: dissolved oxygen, peroxide impurities in some solvents, metal traces in buffers, light and heat. Aqueous stocks at neutral pH oxidise faster than acidic ones, and a vial left on the bench under fluorescent light is a plausible source of a +16 peak that appears between two injections. Because the reaction is often metal-catalysed, high-purity water and clean glassware matter as much as storage temperature.",
            "SS-31 oxidises differently. Its dimethyltyrosine phenol can convert to a quinone and take part in coupling reactions that produce no single clean +16 shift. A falling 280/214 ratio across a stability series is a warning sign, and D-amino acids resist proteases, not oxygen.",
        ], """<table class="data-table">
<thead><tr><th>Residue</th><th>Product</th><th>Nominal shift</th><th>Chromatographic sign</th></tr></thead>
<tbody>
<tr><td>Met</td><td>Sulfoxide</td><td>+16</td><td>Earlier elution</td></tr>
<tr><td>Met</td><td>Sulfone</td><td>+32</td><td>Earlier still</td></tr>
<tr><td>Trp</td><td>Hydroxytryptophan</td><td>+16</td><td>Earlier, often split</td></tr>
<tr><td>Dmt</td><td>Quinone and coupled products</td><td>Variable</td><td>Loss of 280 nm signal</td></tr>
</tbody></table>"""),

        ("Stability, handling and the container", [
            "Powder and solution are different problems. A lyophilised cake is hygroscopic, and opening a cold vial before it reaches room temperature draws moisture onto the peptide. Desiccation at -20 degrees Celsius, a sealed secondary container and a documented equilibration step are the basics. The counter-ion matters here as well: an acetate salt and a trifluoroacetate salt do not take up water identically, and the net peptide per vial depends on which form is present and on the water content reported.",
            "In solution, pH is the main lever. Mildly acidic conditions slow both deamidation of the glutamine and oxidation of the methionines; strongly alkaline conditions accelerate hydrolysis and should be avoided unless an assay requires them. Freezing aliquots at -80 degrees Celsius and thawing once is preferable to cycling a working vial. Adsorption to plastic is concentration-dependent and appears as falling recovery rather than as a new impurity peak, so a recovery check in the actual container answers a question that a purity assay cannot.",
            "Light protection is often stated and rarely practised. Trp3 is the reason it matters for MOTS-c, and amber glass or a foil wrap costs little. A label that states only a cool dry place has not specified the storage condition.",
        ], None),

        ("Reading the evidence in the right order", [
            "The literature on these molecules is not one body of evidence. For SS-31, work begins with biophysical binding to cardiolipin-containing membranes, continues through isolated mitochondria and cell models, and includes animal studies and clinical trials in mitochondrial disease, including Barth syndrome and primary mitochondrial myopathy. For MOTS-c, work begins with the discovery of a peptide in a mitochondrial reading frame, continues through metabolic and exercise models, and includes human data that are largely observational. A result from one layer does not transfer to another.",
            "A useful reading checklist has four questions. Was the material identified by sequence and mass, or only by name? What were the dose, route and formulation? Which model and endpoint produced the result? Does the paper's molecule match the catalogue item, including salt form and stereochemistry? A membrane binding study answers a mechanism question. It does not answer a dosing question, and it does not apply to the other peptide.",
            "The shared label invites the wrong inference. A trial of elamipretide reports an endpoint in a defined population; it is not evidence about a research vial, and it is not evidence about MOTS-c.",
        ], None),

        ("Buyer comparison and lot review", [
            "Price comparison should start from net peptide, not from the kit label. Two vials of the same nominal fill can differ in fill accuracy, water content, counter-ion and the fraction of the fill that is peptide rather than salt or bulking agent. Normalising to milligrams of peptide per vial, then to price per milligram of peptide, is the only basis that survives a change of salt form.",
            "The document set is the other half of the comparison. A usable lot record contains the lot number, the sequence, the calculated and observed mass, the HPLC method with its chromatogram, the water content, the counter-ion, the storage condition and a retest date. For SS-31 the D-configuration and the amide should also be named; for MOTS-c, the calculated mass, since no formula is published.",
            "A short review sequence: confirm the lot on the certificate matches the lot on the vial; confirm the method is described well enough to repeat; confirm the mass assignment includes charge states; confirm the purity figure has a named method and integration basis; confirm the fill, the form and the label. A missing item is a question to ask before release, not a reason to assume the worst.",
        ], """<table class="data-table">
<thead><tr><th>Checkpoint</th><th>SS-31</th><th>MOTS-c</th><th>Fail condition</th></tr></thead>
<tbody>
<tr><td>Sequence</td><td>D-Arg-Dmt-Lys-Phe-NH2</td><td>Sixteen residues</td><td>Name only</td></tr>
<tr><td>Mass</td><td>639.80 Da</td><td>Calculated mass stated</td><td>Peak without charge assignment</td></tr>
<tr><td>Modification</td><td>C-terminal amide</td><td>None stated</td><td>Amide or D-form omitted</td></tr>
<tr><td>Oxidation</td><td>Dmt</td><td>Met1, Met6</td><td>No +16 check</td></tr>
<tr><td>Form</td><td>Salt stated</td><td>Acetate stated</td><td>Form unstated</td></tr>
</tbody></table>"""),

        ("Common mistakes that survive a certificate review", [
            "Plainest error: method transfer. A gradient and column that resolve SS-31 do not necessarily resolve a 16-mer, and a purity figure from the wrong method is not comparable. Second: reading an HPLC area percentage as content. The area excludes water, counter-ion and material that does not elute, so a 99% area is not 99% peptide. Third: treating the amide as a detail. The free acid differs by about 1 Da and by a small shift in retention, and a certificate that does not name the amide has not specified the molecule.",
            "Other errors are quieter. A single peak at the nominal mass is accepted as identity without a charge assignment. D-amino acids are assumed to confer stability without any thought about oxidation. A mitochondrial label is used as a mechanism claim. Kit prices are compared across different fills and salt forms. Both molecules are stored by one rule because they arrived in one category, which is a habit rather than a rationale.",
        ], None),
    ]
}

EXTRA["mots-c-ss-31-mitochondrial"] = [s for s in EXTRA["mots-c-ss-31-mitochondrial"] if s[0] not in ("Common mistakes that survive a certificate review", "Reading the evidence in the right order")]
