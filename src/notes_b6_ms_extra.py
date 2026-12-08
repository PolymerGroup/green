# -*- coding: utf-8 -*-
"""Additional ESI-MS sections for the note "read-esi-ms-peptide-spectrum".

The base article lives in notes_extra.py. This module keeps the expanded
technical material separate so the base note stays readable. Each entry is
(heading, paragraphs, table-or-None), the same shape the note renderer accepts:
the heading is escaped, paragraphs are escaped unless the note is rich, and the
optional table string is inserted as raw markup.
"""

EXTRA = {
    "read-esi-ms-peptide-spectrum": [
        ("ESI is a solution-phase source", [
            "Electrospray ionisation converts a liquid flow into charged droplets. A few kilovolts applied between emitter and inlet form a Taylor cone; the cone breaks into droplets whose charge is limited by surface tension. As solvent evaporates in the heated source, each droplet shrinks to the Rayleigh limit, divides, and releases ions from the smallest daughters. The charged residue model and the ion evaporation model describe the last step; both operate, and both make the spectrum depend on solvent, pH, flow and temperature as much as on the molecule.",
            "The practical result is that ESI does not produce one ion per molecule. It produces a distribution of protonated species, often with adducts, and that distribution moves when the liquid or the source changes. An MS identity record is therefore a record of a method as well as a molecule.",
        ], None),
        ("Charge states", [
            "The number of attached protons sets the charge state, and the charge state sets the position on the m/z axis. In positive mode, protonation occurs at the N-terminus, arginine, lysine and, less reliably, histidine. A peptide with one basic residue usually appears as 1+ and 2+; a peptide with three or four basic residues can appear as 3+, 4+ or higher. The distribution is not fixed by sequence. Acidic pH, organic solvent and source temperature shift it, and ion-pairing agents suppress it.",
            "Denaturing solvent favours higher charge because the peptide extends and exposes basic sites; native-like solvent favours lower charge because the folded structure buries them. For a synthetic linear peptide of 1-5 kDa, two to four charge states are common. A single peak is possible, but it should not be assumed to be singly charged: a 2+ ion at m/z 1,000 and a 1+ ion at m/z 1,000 are different molecules.",
        ], None),
        ("m/z and neutral mass", [
            "For a protonated ion, m/z = (M + z x 1.00728) / z, where M is the neutral monoisotopic mass, z is the number of protons and 1.00728 is the proton mass. The proton mass is used rather than the hydrogen atom mass because the electron is not part of the cation, so a singly charged ion appears about one dalton above M.",
            "Two adjacent charge states determine both z and M. If the higher-m/z peak is a and the next lower is b, the spacing is D = a - b and the charge of the a peak is z = (b - 1.00728) / D. The mass is then M = z x (a - 1.00728). A result near 2.04 or 2.97 means the pair is not a clean adjacent pair, or that one peak is an adduct or another species. Mass accuracy is separate: 10 ppm at 1,000 Da is 0.01 Da, while a unit-resolution instrument may only guarantee 0.5 Da.",
        ], None),
        ("Isotopes and charge", [
            "Carbon is 98.93% carbon-12 and 1.07% carbon-13, so a peptide is a mixture of isotopologues separated by 1.00335 Da per carbon-13. For an ion of charge z, the m/z spacing is 1.00335 / z: 0.5017 at 2+ and 0.3345 at 3+. This is the most reliable way to read charge from a high-resolution spectrum, and it works when only one envelope is visible.",
            "The monoisotopic peak contains only the most abundant isotopes; the average mass is the abundance-weighted centroid. At about 1 kDa the monoisotopic peak is still prominent, though M+1 and M+2 are substantial; above roughly 5 kDa it is often too small to see, and reports switch to average mass. The two conventions differ by a few tenths of a dalton at 1 kDa and by several daltons at 10 kDa, so a mass match only means something when the convention is stated. Resolving the cluster also sets a resolution requirement: at m/z 1,000 with z = 2, a 0.50 Da spacing needs a resolution of about 2,000.",
        ], None),
        ("Deconvolution", [
            "Deconvolution assigns charge states to the observed peaks and combines them into a neutral mass. Software enumerates candidate charges, tests whether the resulting masses agree, and scores the fit; maximum-entropy and Bayesian reconstructions are common. The output is a mass list with a score, not a new measurement.",
            "The artifacts are predictable. A misassigned charge state gives a mass that is a simple multiple or fraction of the true mass, often 2x or 0.5x. A harmonic series can create a plausible false mass. Co-eluting species produce overlapping envelopes, and an algorithm may combine peaks from two components into one mass. An adduct series may appear as several masses rather than one mass with satellites. The defence is to inspect the raw m/z spectrum, check that every proposed charge state has a consistent isotope spacing, and confirm the mass with more than one charge state. Deconvolution re-expresses the data; it does not add information.",
        ], None),
        ("Adducts", [
            "In positive mode the proton is not the only cation that can attach. Sodium and potassium are ubiquitous in glass, plastic, salts and solvents, and they compete with protons. Replacing one proton with one sodium shifts the ion by 21.9819 Da at the same charge; replacing one proton with one potassium shifts it by 37.9559 Da. For a 2+ ion those shifts appear as 10.991 and 18.978 in m/z, which is why an adduct can look like a small modification rather than a salt.",
            "Trifluoroacetic acid is a special case because it is both a common LC additive and an ion-pairing agent. The trifluoroacetate anion is 112.9856 Da and the neutral acid is 113.9929 Da. In positive mode a TFA ion pair appears 113.99 Da above [M + H]+, consistent with [M + 2H + TFA]+; the composition, not just the number, should be stated. TFA also suppresses peptide signal through ion pairing and surface activity, which is why some methods substitute formic acid even when the chromatography worsens.",
        ], """<table class="data-table">
<thead><tr><th>Species</th><th>Neutral shift (Da)</th><th>Shift at charge z</th></tr></thead>
<tbody>
<tr><td>Na+ for H+</td><td>21.9819</td><td>21.9819 / z</td></tr>
<tr><td>K+ for H+</td><td>37.9559</td><td>37.9559 / z</td></tr>
<tr><td>NH4+ for H+</td><td>17.0265</td><td>17.0265 / z</td></tr>
<tr><td>TFA pair, positive</td><td>113.9929</td><td>above [M+H]+</td></tr>
<tr><td>TFA anion</td><td>112.9856</td><td>adduct mass</td></tr>
</tbody></table>"""),
        ("Overlapping envelopes", [
            "One peptide produces a family of charge states, and each charge state produces its own isotope envelope. When two peptides co-elute, the families overlap and the spectrum becomes interleaved. The problem is worse for a parent and a deamidated form, because their masses differ by less than a dalton and their envelopes sit almost on top of each other. A deconvolution that assumes one component may report a mass between the two, or split the signal arbitrarily.",
            "There are practical checks. Adjacent charge states are not evenly spaced: the gap shrinks as charge rises. The isotope spacing within each envelope must match the assigned charge. The mass from each pair of charge states should agree within the instrument's accuracy. If the 2+/3+ pair gives 963.466 and the 3+/4+ pair gives 963.9, the spectrum probably contains more than one component. A blank infusion and a second separation dimension are stronger evidence than a better algorithm.",
        ], None),
        ("Sequence and modification shifts", [
            "The mass of a linear peptide is the sum of its residue masses plus 18.01056 Da for water. Residue masses are not integers, and their fractional parts are what make high-resolution mass spectrometry useful. Glycine is 57.02146, alanine 71.03711, serine 87.03203, proline 97.05276, valine 99.06841, threonine 101.04768, cysteine 103.00919, leucine and isoleucine both 113.08406, asparagine 114.04293, aspartic acid 115.02694, glutamine 128.05858, lysine 128.09496, glutamic acid 129.04259, methionine 131.04049, histidine 137.05891, phenylalanine 147.06841, arginine 156.10111, tyrosine 163.06333 and tryptophan 186.07931.",
            "Modifications add or subtract a defined mass. Deamidation adds 0.98402, methionine oxidation 15.99491, N-terminal acetylation 42.01057, pyroglutamate formation from N-terminal glutamine loses 17.02655, carbamidomethylation 57.02146, phosphorylation 79.96633, C-terminal amidation loses 0.98402, and a disulfide loses 2.01565 per pair of cysteines. These shifts are diagnostic when observed, but they are not unique: a mass difference is a composition, not a structure.",
        ], """<table class="data-table">
<thead><tr><th>Change</th><th>Shift (Da)</th><th>Common ambiguity</th></tr></thead>
<tbody>
<tr><td>Deamidation</td><td>0.98402</td><td>Acid vs amide</td></tr>
<tr><td>Met oxidation</td><td>15.99491</td><td>Trp oxidation</td></tr>
<tr><td>N-acetyl</td><td>42.01057</td><td>Isobaric substitutions</td></tr>
<tr><td>Pyroglutamate</td><td>-17.02655</td><td>N-terminal Gln</td></tr>
<tr><td>Phosphorylation</td><td>79.96633</td><td>Site not localised</td></tr>
<tr><td>Disulfide</td><td>-2.01565</td><td>Connectivity unknown</td></tr>
</tbody></table>"""),
        ("Reading a mass difference", [
            "A measured mass difference is a constraint, not an answer. A shift of +15.9949 is consistent with methionine oxidation, tryptophan oxidation or hydroxylation elsewhere; the mass does not say which. A shift of +0.9840 is consistent with deamidation, but it is also the difference between a free acid and an amide at the C-terminus, and the sign matters. A shift of +42.0106 is consistent with N-terminal acetylation, but the mass does not localise it and another modification can add the same increment.",
            "Some coincidences survive high mass accuracy. Leucine and isoleucine are isobaric and cannot be distinguished by mass. Lysine and glutamine differ by 0.0364 Da, which a high-resolution instrument can separate but a unit-resolution instrument cannot. A sodium adduct differs from the protonated ion by 21.9819 Da, which can be mistaken for a modification if the adduct is not recognised. Localising a modification requires fragment ions that carry the shift.",
        ], None),
        ("MS/MS and its limits", [
            "Tandem mass spectrometry selects a precursor, activates it and measures the fragments. In low-energy CID the main pathway is amide-bond cleavage, giving b ions that retain the N-terminus and y ions that retain the C-terminus. The mass difference between adjacent b ions, or adjacent y ions, identifies a residue. Other series (a, x, c, z) and neutral losses add information. Fragmentation is not uniform: proline directs cleavage at its N-terminal side, aspartic acid promotes cleavage at its C-terminal side, and the mobile-proton model explains why a peptide with a sequestered charge fragments poorly.",
            "MS/MS has hard limits. It fragments only the selected precursor, so a low-abundance modified peptide may never be chosen and a co-isolated contaminant gives a chimeric spectrum. Leucine and isoleucine remain indistinguishable, isoaspartate and aspartate have the same mass, and disulfide connectivity is not determined by one CID spectrum. Phosphopeptides often lose phosphoric acid, which can dominate the spectrum and hide the backbone. ETD and ECD preserve labile modifications but give different series and are less efficient for small peptides. A sequence is established when fragment ions cover the backbone and the shifts are localised, not when a search engine reports a score.",
        ], None),
        ("Background and noise", [
            "An ESI spectrum contains more than the analyte. Common background ions come from plasticisers such as phthalates, from polyethylene glycol with its 44.0262 Da repeat, from siloxanes, from salts and from the mobile phase. Many are singly charged, whereas a 1-5 kDa peptide is usually multiply charged; that is a useful first filter, not a rule. A singly charged background ion at m/z 963 and a 2+ peptide at m/z 963 share a nominal position and mean different things.",
            "Signal suppression is the other background problem. Co-eluting material can reduce the peptide signal without producing a visible peak, so a clean-looking spectrum is not proof of a clean sample. The controls are a blank injection, a blank infusion, a check of the isotope pattern and a comparison of response across the run. Calibration belongs to the same picture: a mass-accuracy claim is only as good as the calibrant, the lock mass and the tuning on the day.",
        ], None),
        ("Method transfer", [
            "Transferring an MS identity method means reproducing the conditions that determine the ions. On the liquid side, column chemistry, dimensions, particle size, flow, gradient and mobile-phase pH and ion-pair concentration change retention and the adduct environment. On the source side, spray voltage, gas flows, source temperature and emitter position change the charge-state distribution and sensitivity. On the data side, scan range, resolution, collision energy, calibration and deconvolution settings change the reported mass.",
            "The failures are predictable. A method developed on a 4.6 x 250 mm column at 1.0 mL/min does not reproduce on a 2.1 x 100 mm column at the same flow, because linear velocity and gradient volume differ; the larger column holds about 4.2 mL and the smaller about 0.35 mL. Dwell volume adds a fixed delay, so a 0.5 mL and a 2.5 mL system differ by two minutes at 1.0 mL/min. A method that uses TFA on one system and formic acid on another will show different adducts and sensitivity. Transfer is checked with a known standard and a blank before it is used to release a lot.",
        ], None),
        ("A worked hypothetical spectrum", [
            "The numbers in this section are hypothetical and show the order of checks, not a measured lot. A synthetic decapeptide of neutral monoisotopic mass 963.466 Da is infused in positive mode. The spectrum shows peaks at m/z 241.874, 322.163, 329.490, 482.740, 483.242, 493.731 and 504.722. The peak at 482.740 is the most intense.",
            "Start with the charge states. The spacing between 482.740 and 322.163 is 160.577. Using z = (322.163 - 1.00728) / 160.577 gives 2.00, so the 482.740 peak is 2+ and the neutral mass is 2 x (482.740 - 1.00728) = 963.465. The pair 322.163 and 241.874 gives a spacing of 80.289 and a charge of 3.00 for the 322.163 peak, and 3 x (322.163 - 1.00728) = 963.467. Two independent pairs agree within 2 mDa, about 2 ppm at this mass. The isotope spacing within the 482.740 envelope is 0.502, consistent with 1.00335 / 2.",
            "The remaining peaks are satellites. The 493.731 peak is 10.991 above the 2+ ion, which is 21.9819 / 2, so it is consistent with [M + H + Na]2+. The 504.722 peak is another 10.991 higher, consistent with two sodium substitutions. The 329.490 peak is 7.327 above the 3+ ion, which is 21.9819 / 3, so it is the 3+ sodium adduct. The 483.242 peak is 0.502 above the 2+ ion and is the first isotope of the same envelope. A deamidated form would be expected at 483.232, only 0.010 away; separating it from the isotope peak at this charge state would require a resolution of about 48,000, so on a lower-resolution instrument it would not be resolved and should not be claimed.",
            "The interpretation is limited but useful: the spectrum is consistent with a peptide of neutral mass 963.466 Da, present as 2+, 3+ and 4+ ions, with sodium adducts and a normal isotope envelope. It does not establish the sequence, and it does not show whether the deamidated form is present. Those questions need MS/MS and a separation that resolves the two forms.",
        ], """<table class="data-table">
<thead><tr><th>Observed m/z</th><th>Assignment</th><th>Charge</th></tr></thead>
<tbody>
<tr><td>241.874</td><td>[M+4H]4+</td><td>4+</td></tr>
<tr><td>322.163</td><td>[M+3H]3+</td><td>3+</td></tr>
<tr><td>329.490</td><td>[M+2H+Na]3+</td><td>3+</td></tr>
<tr><td>482.740</td><td>[M+2H]2+</td><td>2+</td></tr>
<tr><td>483.242</td><td>M+1 isotope</td><td>2+</td></tr>
<tr><td>493.731</td><td>[M+H+Na]2+</td><td>2+</td></tr>
<tr><td>504.722</td><td>[M+2Na]2+</td><td>2+</td></tr>
</tbody></table>"""),
        ("What MS cannot prove", [
            "An MS identity record is evidence of mass, not identity in the full sense. It cannot establish purity: a co-eluting impurity with a different mass may be invisible if it ionises poorly, and a co-eluting isobar cannot be separated by mass at all. It cannot establish the complete sequence unless fragmentation covers the backbone and the interpretation is reported. It cannot distinguish leucine from isoleucine or aspartate from isoaspartate, and disulfide connectivity needs additional experiments. It cannot establish enantiomeric purity, because D- and L-amino acid peptides have the same mass.",
            "It also cannot establish biological activity, safety, sterility, endotoxin, residual solvents, heavy metals, water content, counterion identity, polymorph or particle size. Those are separate methods and specifications. An MS match is one line of evidence alongside the HPLC record, the specification and the batch documentation. It is strongest when the expected mass, the charge states, the isotope pattern and the adducts all agree; it is weakest when a single peak is reported without the raw spectrum, the method or the mass tolerance.",
        ], None),
        ("A reading checklist", [
            "Before accepting an MS identity record, check that it names the product, the lot and the method; that it shows the raw m/z spectrum as well as the deconvoluted mass; that the charge states and isotope spacing are consistent; that the mass convention is stated; that adducts are identified; that calibration and mass accuracy are stated; and that the expected mass is given independently of the observed mass. The deconvoluted mass should also be compared with a mass calculated from the stated sequence and modifications, because that calculation is independent evidence, whereas a number copied from the same software is not. A record with only one deconvoluted number, no spectrum and no method is a claim rather than a measurement.",
        ], None),
    ],
}
