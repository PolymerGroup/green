# -*- coding: utf-8 -*-
"""B8 extension: peptide-sequence-nomenclature.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here. This module supplies the
technical layer behind the base note: the two notation systems, chain direction,
terminal and side-chain modifications, stereochemistry, isomers, mass
arithmetic, CAS and synonym practice, sequence variants, the supplier document
packet and a worked identity review.

Nothing here reports a measurement from a real lot, a specification or a
validated method. The review in the final sections is explicitly hypothetical,
and every number that appears is either a published residue or group mass, a
defined arithmetic shift, or an explicitly labelled example.

The base note does not set "rich": True, so paragraph strings are escaped by the
renderer; keep them plain text. Tables are inserted as raw markup.

Wiring (the parent merges this; the base files are not modified from here):

    from notes_b8_sequence_extra import EXTRA as B8_SEQUENCE_EXTRA
    _EXTRA_NOTE_INDEX = {n["slug"]: n for n in EXTRA_NOTES}
    for _slug, _sections in B8_SEQUENCE_EXTRA.items():
        _EXTRA_NOTE_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "peptide-sequence-nomenclature": [
        ("The sequence is the identity record", [
            "A peptide is defined by the order of its amino-acid residues, its two terminal groups and any modification attached to a side chain or terminus. The sequence is the shortest description that survives translation between suppliers, languages and catalogues. A brand or family name does not carry that information, and two suppliers can use the same name for constructs that differ by a residue, a terminal group or a counter-ion.",
            "Read a sequence record as four fields: the residue chain in the stated direction, the N-terminal group, the C-terminal group and the modifications with their sites. A record missing a field is incomplete, not necessarily wrong. The buyer compares the four fields, the calculated mass and the lot data together, because any one of them can be transcribed incorrectly while the others look plausible.",
        ], None),
        ("One-letter codes and what they hide", [
            "The one-letter code assigns a single capital to each of the 20 common residues: A alanine, C cysteine, D aspartic acid, E glutamic acid, F phenylalanine, G glycine, H histidine, I isoleucine, K lysine, L leucine, M methionine, N asparagine, P proline, Q glutamine, R arginine, S serine, T threonine, V valine, W tryptophan and Y tyrosine. The code is compact enough for databases, alignments and mass calculators, which is why it dominates archives.",
            "Compactness costs information. The string does not state stereochemistry, terminal groups, disulfide connectivity, amidation or any side-chain modification. Ambiguity codes add a second layer: B means Asp or Asn, Z means Glu or Gln, J means Leu or Ile and X means any residue. A catalogue string containing B, Z, J or X describes a mixture or an unknown, not one defined peptide, and should not be accepted against a specification that names a single molecule.",
        ], None),
        ("Three-letter codes and the hyphen convention", [
            "Three-letter notation writes each residue as a three-letter abbreviation separated by hyphens: Ala-Gly-Glu-Lys. It is longer but has room for prefixes that a one-letter string omits, so catalogues and certificates often use it. The N-terminus is written first and may carry H- for a free amine or Ac- for acetyl; the C-terminus may carry -OH for a free acid or -NH2 for an amide.",
            "The hyphen is a separator, not a bond description. A three-letter string says which residues are present and in what order; it does not say whether a disulfide bridges two cysteines, whether a serine is phosphorylated or whether a lysine carries a fatty acid. Those facts belong in a modification list beside it. Three-letter notation also makes stereochemistry visible, because a D residue can be written explicitly where a one-letter string needs a separate convention.",
        ], """<table class="data-table">
<thead><tr><th>Residue</th><th>One-letter</th><th>Three-letter</th><th>Residue mass (Da)</th></tr></thead>
<tbody>
<tr><td>Glycine</td><td>G</td><td>Gly</td><td>57.02146</td></tr>
<tr><td>Alanine</td><td>A</td><td>Ala</td><td>71.03711</td></tr>
<tr><td>Serine</td><td>S</td><td>Ser</td><td>87.03203</td></tr>
<tr><td>Proline</td><td>P</td><td>Pro</td><td>97.05276</td></tr>
<tr><td>Valine</td><td>V</td><td>Val</td><td>99.06841</td></tr>
<tr><td>Leucine</td><td>L</td><td>Leu</td><td>113.08406</td></tr>
<tr><td>Isoleucine</td><td>I</td><td>Ile</td><td>113.08406</td></tr>
<tr><td>Lysine</td><td>K</td><td>Lys</td><td>128.09496</td></tr>
<tr><td>Glutamic acid</td><td>E</td><td>Glu</td><td>129.04259</td></tr>
<tr><td>Arginine</td><td>R</td><td>Arg</td><td>156.10111</td></tr>
</tbody></table>"""),
        ("Direction: N-terminus to C-terminus", [
            "By convention a sequence is written from the N-terminus, the end with the free or substituted alpha-amino group, to the C-terminus, the end with the free or amidated alpha-carboxyl group. The convention is universal in databases and catalogues and is the first thing to check when a sequence is copied between systems. A reversed string is a different molecule even though it contains the same residues.",
            "Mass cannot catch a direction error. A peptide and its reverse have the same amino-acid composition and therefore the same calculated mass, so a certificate that matches the mass can still describe the wrong order. The check is textual and structural: read the first and last residue against the stated terminal groups, confirm that each terminal group is attached to the correct end, and compare the full string with the supplier's drawing.",
        ], None),
        ("Terminal groups: acetyl, amide and pyroglutamate", [
            "The two termini are the most frequently mis-stated part of a peptide record. N-terminal acetylation adds C2H2O, a monoisotopic shift of +42.0106 Da, and removes the positive charge that a free alpha-amine carries at neutral pH. It is common on stabilised and cosmetic peptides because it blocks aminopeptidase attack. C-terminal amidation replaces the hydroxyl of the free acid with an amino group, a shift of -0.9840 Da, and removes a negative charge; it is common on signalling peptides and changes charge and hydrogen bonding.",
            "Pyroglutamate is a cyclisation, not a simple cap. An N-terminal glutamine loses ammonia (-17.0265 Da) and an N-terminal glutamic acid loses water (-18.0106 Da) to form the lactam. The result is a blocked N-terminus that resists Edman degradation, which is one reason a sequence can look truncated in a report. The free acid and the amide differ by about one dalton, close to the mass of a hydrogen atom; a low-resolution measurement cannot separate them reliably, so the terminal group must be stated rather than inferred.",
        ], """<table class="data-table">
<thead><tr><th>Group</th><th>Site</th><th>Shift (Da)</th><th>Charge effect</th></tr></thead>
<tbody>
<tr><td>Acetyl</td><td>N-terminus</td><td>+42.0106</td><td>Removes positive charge</td></tr>
<tr><td>Formyl</td><td>N-terminus</td><td>+27.9949</td><td>Removes positive charge</td></tr>
<tr><td>Amide</td><td>C-terminus</td><td>-0.9840</td><td>Removes negative charge</td></tr>
<tr><td>Free acid</td><td>C-terminus</td><td>Reference</td><td>Negative charge retained</td></tr>
<tr><td>Pyroglutamate from Gln</td><td>N-terminus</td><td>-17.0265</td><td>Blocks N-terminus</td></tr>
<tr><td>Pyroglutamate from Glu</td><td>N-terminus</td><td>-18.0106</td><td>Blocks N-terminus</td></tr>
</tbody></table>"""),
        ("Lipophilic chains: palmitoyl and other acyl groups", [
            "Palmitoylation attaches a 16-carbon saturated fatty acid to the N-terminus or a lysine side chain, usually through an amide bond. The shift is +238.2297 Da for the palmitoyl group, equivalent to palmitic acid minus water. The chain makes the peptide strongly lipophilic: aqueous solubility falls, aggregation and surface adsorption rise, and reversed-phase retention increases. In a cosmetic formula the change is deliberate, because it improves association with lipid phases; analytically it is a problem, because recovery from glass, plastic and emulsion bases can be incomplete.",
            "Other acyl groups follow the same arithmetic: myristoyl adds about 210.198 Da, stearoyl about 266.261 Da and acetyl about 42.011 Da. Chain length and attachment site are separate facts; a record should state both. A peptide palmitoylated on a lysine rather than the N-terminus has the same mass and a different structure, so the site needs evidence beyond a mass shift. The same caution applies to a fatty acid on a serine or threonine hydroxyl, which is an ester rather than an amide.",
        ], None),
        ("D-amino acids and stereochemistry", [
            "Every residue except glycine has a chiral alpha-carbon, and the L configuration is the biological default. A D residue has the same atoms, the same formula and therefore the same mass; only the spatial arrangement differs. D- and L-peptides are enantiomers when every centre is inverted and diastereomers when only some are. Mass spectrometry cannot tell them apart; a certificate reporting only mass and purity leaves it unstated.",
            "Notation is inconsistent across suppliers. Three-letter notation usually writes the D residue explicitly in the residue string; one-letter notation sometimes uses lower case, so a lower-case letter is a warning that the case carries meaning and should not be normalised away. A mixture of diastereomers is common when a synthesis racemises at a susceptible residue, particularly cysteine, aspartic acid and serine, and the result assays correctly but behaves differently in structure or stability work.",
            "Chiral chromatography after hydrolysis, optical rotation, NMR or enzymatic digestion can establish stereochemistry, and none is a routine part of a peptide certificate. If the configuration matters for the intended work, it belongs in the specification as a stated requirement with a named method, not as an assumption.",
        ], None),
        ("Isomers, isobars and the limits of a mass match", [
            "Some pairs of residues are isobaric or nearly so. Leucine and isoleucine both have a residue mass of 113.08406 Da and cannot be distinguished by mass at any resolution. Lysine and glutamine differ by 0.0364 Da, which high-resolution mass spectrometry can resolve but a unit-resolution instrument cannot. Aspartic acid and isoaspartic acid are isomers formed through a succinimide intermediate, and deamidation of asparagine produces the same pair. A mass match is a constraint on composition, not a proof of sequence.",
            "Sequence isomers are the larger category: any rearrangement of the same residues has the same mass. Two variants that differ by a swap of adjacent residues, a reversed fragment or a shifted amide will pass a mass check. Distinguishing them needs fragmentation that covers the backbone, a chromatographic method that resolves them, or an independent sequencing method. A mass match supports identity only when the sequence is already known and the observed mass is consistent with it; it does not select the sequence from a list of candidates.",
        ], None),
        ("Sequence variants and family names", [
            "A family name can cover several constructs: a full-length peptide, an N-terminal fragment, a C-terminal fragment, a substituted analogue, a salt and a modified form. The differences matter. Removing one residue changes the mass, the charge and often the receptor interaction; substituting one residue can change the mass by a fraction of a dalton or by more than a hundred; acetylating or amidating a terminus changes the charge without changing the length.",
            "The buyer's defence is to write the specification around the construct, not the name. Name the residues in order, the terminal groups, the modifications with sites and the counter-ion, then add the calculated mass and the expected chromatographic behaviour. A supplier who cannot map a catalogue name onto those fields has not described a single molecule. A family name is a search term; the sequence is the order line.",
        ], None),
        ("Calculating the mass from the sequence", [
            "The monoisotopic mass of a linear peptide is the sum of the residue masses plus 18.01056 Da for the elements of water, because each free amino acid loses one water on joining the chain and the terminal groups restore one. Residue masses, not free-amino-acid masses, are used. For a modified peptide, add the monoisotopic shift of each modification and apply the terminal-group corrections; for a disulfide, subtract 2.01565 Da per bridge.",
            "Two conventions compete. Monoisotopic mass uses the most abundant isotope of each element and is the right comparison for a high-resolution measurement of a small peptide. Average mass uses natural isotope abundances and is closer to what a low-resolution instrument reports for a larger peptide; the two diverge by a few tenths of a dalton at 1 kDa and by several daltons at 10 kDa. A calculation is usable only when it states which convention and which residue set it used.",
        ], None),
        ("Why a calculated and observed mass differ", [
            "A gap between stated and calculated mass is a diagnostic; its size points to a cause. A few hundredths of a dalton is rounding, a different convention or a residue-table error. About 1 Da is a terminal-group error, a missed deamidation or a missed amidation. About 16 Da is oxidation, about 42 Da is acetylation, about 80 Da is phosphorylation and about 238 Da is palmitoylation. A difference near 22, 38 or 113 Da points to a sodium, potassium or trifluoroacetate adduct rather than to a modification.",
            "The comparison is fair only when both numbers describe the same species. A certificate may report the mass of the free base while the product is an acetate salt; it may include counter-ion mass or exclude it; it may report average mass against a monoisotopic calculation. Water content moves the formula mass without moving the peptide, and a hygroscopic lyophilised powder can carry several percent. Ask which species the number describes before treating a mismatch as a defect.",
        ], None),
        ("CAS numbers, synonyms and public records", [
            "A CAS Registry Number identifies a substance record, not a sequence. It is assigned to a defined chemical entity, which may be a free acid, a salt, a hydrate or a mixture, and the same peptide backbone can carry different numbers for different forms. Many peptides, especially custom or recent sequences, have no CAS number at all. A number on a certificate is a useful cross-reference; it is not evidence that the lot is the peptide named on the label.",
            "Synonyms create a parallel problem. A single peptide may appear as an abbreviation, a descriptive name, a family name and a sequence, and the same word can describe different constructs at different suppliers. A synonym list is a set of claims to verify, not a set of equivalents. The defensible comparison is field by field: sequence, terminal groups, modifications, calculated mass, CAS if present and the analytical record. Where a synonym is ambiguous, the sequence resolves it.",
        ], None),
        ("Supplier documentation: the identity packet", [
            "The identity packet for a peptide lot normally contains a specification, a certificate of analysis, a mass spectrum, a chromatogram and a safety data sheet. Each answers a different question. The specification says what the product is intended to be; the certificate says what the lot was found to be; the spectrum supports the mass; the chromatogram supports purity; the safety sheet supports handling. None alone establishes identity, and a certificate that reports only a purity percentage does not describe a molecule.",
            "Read the documents against each other. The lot number on the certificate should match the label and the spectrum. The sequence and calculated mass on the specification should match the certificate, and the observed mass should be consistent with both. The chromatographic method should be named, with column, gradient, wavelength and integration, because a percentage without a method is not comparable. The counter-ion, water content and appearance belong in the specification; they change the mass balance without changing the peptide.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Question answered</th><th>Common gap</th></tr></thead>
<tbody>
<tr><td>Specification</td><td>What the product should be</td><td>Terminal groups omitted</td></tr>
<tr><td>Certificate of analysis</td><td>What the lot measured</td><td>No lot or method link</td></tr>
<tr><td>Mass spectrum</td><td>Whether the mass fits</td><td>No charge labels</td></tr>
<tr><td>Chromatogram</td><td>Whether purity fits</td><td>No method named</td></tr>
<tr><td>Safety data sheet</td><td>How to handle the material</td><td>Identifiers inconsistent</td></tr>
</tbody></table>"""),
        ("A worked identity review", [
            "This review is hypothetical and uses exact arithmetic to show the order of checks; it is not a record from any lot. A catalogue entry reads Example peptide, Ac-Ala-Gly-Glu-Lys-NH2, MW 445.22, CAS not stated. The specification lists purity by HPLC, a white powder and storage at -20 C.",
            "Calculate from the sequence. The residue sum is 71.03711 + 57.02146 + 129.04259 + 128.09496 = 385.19612. Adding water gives 403.20668 for the free acid; adding acetyl gives 445.21725; subtracting 0.98402 for the amide gives 444.23323. The stated 445.22 is about 0.99 Da higher, which is the amide correction. The entry therefore describes the acetylated free acid, while its sequence line states an amide. The gap is small enough to pass a casual check and large enough to matter: the two forms differ in charge and chromatography.",
            "Continue the review. Check the direction: the N-terminal residue is alanine and the C-terminal residue is lysine, consistent with the Ac- and -NH2 labels. Check the one-letter string if one is given. Confirm the mass convention is monoisotopic and the counter-ion is stated. Then check the variant risk: the reverse sequence Lys-Glu-Gly-Ala has the same composition and the same mass, so the mass cannot confirm the order. The entry is inconsistent on the terminal group and unverified on order; the buyer asks for a corrected specification and a labelled spectrum before release.",
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>What the record says</th><th>What the sequence gives</th><th>Finding</th></tr></thead>
<tbody>
<tr><td>Residues</td><td>Ac-Ala-Gly-Glu-Lys</td><td>385.19612 residue sum</td><td>Consistent</td></tr>
<tr><td>Termini</td><td>Ac- and -NH2</td><td>444.23323</td><td>445.22 fits the free acid</td></tr>
<tr><td>Direction</td><td>Ala first, Lys last</td><td>Reversed is isomeric</td><td>Order unconfirmed</td></tr>
<tr><td>Salt form</td><td>Not stated</td><td>Not calculable</td><td>Request the counter-ion</td></tr>
</tbody></table>"""),
        ("A buyer's identity checklist", [
            "The checks are ordered by cost. Start with the four fields of the sequence record and the terminal groups, because a mismatch there is common and cheap to see. Then recalculate the mass from the stated residues and modifications, and compare it with the certificate under a stated convention. Then read the analytical record for method, lot linkage, charge states and a raw spectrum. Finally check the counter-ion, water content and appearance against the specification.",
            "A record that survives all four steps is not proven, but it is consistent, and the remaining questions are the ones that need specialised methods: stereochemistry, disulfide connectivity, sequence order and the identity of any minor component. Those should be named as open questions rather than assumed. The conclusion should state what was checked, what matched, what did not and what remains unknown.",
        ], None),
    ],
}
