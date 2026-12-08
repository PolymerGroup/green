# -*- coding: utf-8 -*-
"""B5 extension: quantitative basis sections for the HPLC purity vs content note.

Content only; notes.py renders it. The base article for this slug is defined as
BATCH2["hplc-purity-vs-peptide-content"] in notes_batch2.py, not in
notes_batch1.py, so this module is kept separate and that file is not modified.

The base article draws the distinction between area purity, content and net
peptide. These sections add the arithmetic and method detail the base only
names: a mass-balance worksheet, response factors and standard qualification,
water and counter-ion corrections, the nitrogen assay comparison, the failure
modes of area normalization, a worked weighing calculation and method transfer.

The numerical examples are explicitly hypothetical placeholders chosen to make
the arithmetic visible. They are not measurements from any lot and must not be
quoted as analytical results.

Wiring, once the parent updates notes.py:

    from notes_b5_content_extra import EXTRA as B5_CONTENT_EXTRA
    for _slug, _sections in B5_CONTENT_EXTRA.items():
        BATCH2[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "hplc-purity-vs-peptide-content": [
        ("A mass-balance worksheet that closes", [
            "A mass balance starts from the weighed sample and closes only when every fraction is assigned: peptide by assay, water by Karl Fischer, counter-ion by ion chromatography or titration, residual solvent by gas chromatography, and a remainder. The remainder is a finding, not a placeholder; a large one points to an unmeasured component or a biased assay, and a total above 100% points to double counting.",
            "Take a hypothetical 10.00 mg fill with an assay of 88.0%, water at 4.0%, trifluoroacetate at 7.0%, residual solvent at 0.5% and unassigned mass at 0.5%. The fractions are 8.80, 0.40, 0.70, 0.05 and 0.05 mg, summing to 10.00 mg. Area purity in this illustration is 98.5%. The peptide fraction of the water- and counter-ion-free material is 8.80/(10.00 - 0.40 - 0.70), or 98.9%. All three are correct and answer different questions. The values are arithmetic placeholders, not measurements from a batch.",
        ], """<table class="data-table">
<thead><tr><th>Component</th><th>Method</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>Peptide</td><td>HPLC assay against a standard</td><td>Mass fraction as received</td></tr>
<tr><td>Water</td><td>Karl Fischer</td><td>Mass fraction as received</td></tr>
<tr><td>Counter-ion</td><td>Ion chromatography or titration</td><td>Mass fraction as received</td></tr>
<tr><td>Remainder</td><td>Difference</td><td>Unassigned mass</td></tr>
</tbody></table>"""),
        ("Response factors: from peak area to mass", [
            "Area normalization treats one unit of peak area as one unit of mass, which holds only when every species has the same response factor at the detection wavelength. The relative response factor is a species' area per mass divided by the main peak's area per mass, and a corrected area is the measured area divided by that factor. Uncorrected, area percentage is a UV-visible fraction, not a mass fraction.",
            "At 214 nm the amide backbone dominates, so peptides of similar length respond within a moderate range, though sequence still matters. At 280 nm only tryptophan, tyrosine and, weakly, phenylalanine and disulfides absorb; a peptide without aromatic residues gives little signal, and an impurity without them may give none. A deamidated, oxidised or truncated species can move the response factor either way. An impurity with half the main peak's response is twice as large by mass as its area suggests.",
            "The standard anchors the calculation: the same molecule, characterised for identity, assay, water and counter-ion, weighed on a peptide basis rather than as the salt, with a purity that is measured rather than claimed.",
        ], None),
        ("Water and counter-ion corrections", [
            "Water and loss on drying are not interchangeable. Karl Fischer measures water; loss on drying measures everything volatile under the test conditions, which can include residual trifluoroacetic acid, acetonitrile or alcohol. For a lyophilized peptide, Karl Fischer is the defensible water value, and the sample must be weighed without picking up ambient moisture.",
            "The counter-ion is measured, not assumed. Trifluoroacetate at 114.02 g/mol, acetate at 59.04, chloride at 35.45 and sulfate at 96.06 differ enough that the salt form changes the mass balance materially. Ion chromatography, titration or NMR quantifies the ion, and elemental analysis cross-checks it. Stoichiometry follows from the sequence, but the bound amount is what the method finds: a nominal di-trifluoroacetate salt may be partly dissociated or mixed. A 1,000 Da peptide with two trifluoroacetate ions is about 81.4% peptide if the salt is fully stoichiometric.",
            "The correction order matters. If the assay reports peptide mass per mass of sample and water and counter-ion are also mass fractions of the sample, absolute peptide mass is assay times fill, while the normalized water- and counter-ion-free fraction is assay divided by one minus water minus counter-ion. A supplier who multiplies factors uses a different convention. Ask for the formula, and check whether residual solvent sits in the denominator.",
        ], None),
        ("Nitrogen assay is not a peptide assay", [
            "Nitrogen assays measure an element, not a molecule. Kjeldahl digests the sample and determines ammonia; Dumas combusts it and measures nitrogen gas. Both need a conversion factor to become peptide content. The familiar 6.25 assumes 16% nitrogen; a peptide's factor is molecular weight divided by the product of the nitrogen atom count and 14.007.",
            "For a 1,000 Da peptide with ten nitrogen atoms, nitrogen is 14.0% and the factor is about 7.14. Applying 6.25 reports 87.5% where the true content is 100%. For a tryptophan-rich or acetylated peptide with less than 16% nitrogen, the generic factor underestimates; for an arginine-rich peptide with more than 16%, it overestimates and may exceed 100%. A result above 100% is evidence that the factor does not fit the molecule.",
            "Specificity is the larger problem. Ammonium acetate, urea, Tris, dimethylformamide and ammonium counter-ions all contribute nitrogen, and the assay cannot distinguish peptide nitrogen from reagent nitrogen. Nor can it distinguish intact peptide from hydrolysed fragments: total nitrogen can stay flat while the intact-peak area falls. Nitrogen is a useful orthogonal check, but not a replacement for a specific assay.",
        ], """<table class="data-table">
<thead><tr><th>Method</th><th>Measures</th><th>Limit</th></tr></thead>
<tbody>
<tr><td>Kjeldahl</td><td>Ammonia after digestion</td><td>Includes reagent nitrogen</td></tr>
<tr><td>Dumas</td><td>Nitrogen gas after combustion</td><td>Same, with a smaller sample</td></tr>
<tr><td>HPLC assay</td><td>Intact peptide against a standard</td><td>Needs a characterised standard</td></tr>
</tbody></table>"""),
        ("Where area normalization breaks down", [
            "Area percentage is a ratio inside a defined set: the main peak over every peak detected, integrated and included. Anything that does not absorb at the chosen wavelength, does not elute in the run, or falls below the threshold is outside the calculation. The result describes the chromatogram as processed, not the sample as weighed.",
            "Integration drives most of the variability. Baseline placement across a gradient, threshold and minimum-area settings, shoulder rejection, smoothing and a merged impurity all change the denominator. Overloading broadens peaks and can hide a shoulder; injecting too dilute drops minor peaks below the threshold. An excluded pre-peak is also excluded from the percentage.",
            "The wavelength changes the ranking: at 214 nm the backbone and the mobile phase both absorb, so drift and trifluoroacetic acid ghosts are common; at 280 nm the signal is selective for aromatic residues and blind to impurities that lack them. Photodiode-array peak purity is supportive but not conclusive, because two co-eluting species with similar spectra can pass. Report method, wavelength, gradient, integration parameters and threshold beside the percentage.",
        ], None),
        ("A worked calculation from fill to solution", [
            "The calculation reuses the hypothetical values above to show the sequence, not to report a lot. A 10.00 mg fill at 88.0% assay contains 8.80 mg of peptide. To prepare 5.00 mL of a 1.000 mg/mL solution, weigh 5.68 mg and dissolve to volume, because 5.68 mg times 0.88 equals 5.00 mg.",
            "The common error is to use the normalized 98.9% figure as the as-received content. Dividing 5.00 mg by 0.989 gives 5.06 mg, which contains only 4.45 mg of peptide at the 88.0% assay, an 11% shortfall. The normalized value describes the water- and counter-ion-free material, not the powder in the vial. Both numbers are correct; only one belongs in the weighing.",
            "The standard follows the same logic. A 92.0% standard needs 1.087 mg per millilitre for 1.000 mg/mL of peptide, and the weights belong with the assay, water and counter-ion values that produced them. A net figure resting on a one-decimal water result should not be reported to four significant figures.",
        ], None),
        ("Method transfer without moving the number", [
            "A method transfer moves a procedure, not a number. The receiving laboratory must reproduce system suitability, the retention of the main peak and the resolution of the critical pair before its area percentages can be compared with the sending laboratory's. Column chemistry and lot, gradient delay volume, detector cell volume, flow rate, temperature and injection solvent all shift retention and peak shape.",
            "A transfer protocol names the critical pair, suitability criteria and acceptance limits before any sample is run. The same lot is analysed on both systems, bracketed by the same standard, with blank and carryover injections. Retention is compared relative to the standard rather than as an absolute time, and the assay or area percentage is compared against a limit chosen for the decision. Spiked recovery is stronger evidence than agreement on one lot.",
            "If the transfer fails, correct the method on the receiving system and repeat suitability. Re-integrating until the number matches defeats the purpose. A method change is a change control: old and new results should not be plotted as one series, and the report should record what differed.",
        ], None),
    ]
}
