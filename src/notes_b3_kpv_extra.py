# -*- coding: utf-8 -*-
"""Additional sections for the KPV / Thymosin Alpha-1 / ARA-290 research note.

The tuples follow the same shape as the \"sections\" entries in notes_b3.py:
    (heading, [paragraph, ...], table_html_or_None)

Every figure quoted here is either a catalogue value, an arithmetic result
derived from a catalogue value, or an explicitly labelled assumption. No
study results, concentrations or clinical findings are asserted.
"""

EXTRA = {
    "kpv-thymosin-alpha-1-ara-290": [
        ("How size changes the analysis", [
            "Peak width, not molecular weight, is what a method must control. A 342 Da tripeptide diffuses quickly and forms a narrow band, so the extra-column volume of injector, tubing and detector cell is a larger share of the peak than it is for a 3,108 Da peptide. The 28-mer broadens mainly through slow mass transfer, so it responds to a shallower gradient rather than to shorter tubing.",
            "Pore size and load follow the same logic. A 100 Å column admits the tripeptide freely but excludes part of the 28-mer, which shifts retention and reduces usable load; 300 Å is the safer default when one method family must cover all three molecules. Detection is the tighter constraint. KPV and Thymosin Alpha-1 contain no aromatic residue, so A280 gives almost nothing; 214 to 220 nm is the working range, and there trifluoroacetate also absorbs, so blank subtraction and a stable baseline matter.",
            "Charge separates the three more sharply than mass. At pH 7 KPV carries roughly +1.8, because the lysine side chain is still protonated while the alpha-amine is only partly so. Thymosin Alpha-1, with nine acidic and four basic residues, carries about -5 at the same pH and does not retain well under trifluoroacetic acid alone. ARA-290 sits between the two, and its charge cannot be predicted until the declared sequence is available.",
        ], """<table class="data-table">
<thead><tr><th>Property</th><th>KPV</th><th>Thymosin Alpha-1</th><th>ARA-290</th></tr></thead>
<tbody>
<tr><td>Peptide bonds</td><td>2</td><td>27</td><td>10</td></tr>
<tr><td>ESI charge states</td><td>1+, 2+</td><td>3+ to 6+</td><td>2+ to 4+</td></tr>
<tr><td>Preferred pore size</td><td>100 Å</td><td>300 Å</td><td>300 Å</td></tr>
<tr><td>Working detection</td><td>214 nm</td><td>214 nm</td><td>Check sequence</td></tr>
</tbody></table>"""),
        ("KPV: method for a tripeptide", [
            "KPV needs a method built for a small, basic, chromophore-poor peptide. With only two peptide bonds, retention on a C18 column is weak, so a gradient running from 5 to 25 percent acetonitrile over about fifteen minutes places KPV mid-gradient instead of at the solvent front, where injection salts and system peaks interfere. Trifluoroacetate is the right ion-pair here because the peptide is cationic; 0.1 percent formic acid is the alternative when the same run must also feed the mass spectrometer.",
            "Identity has to come from more than a retention time. The protonated molecule at m/z 343.4 and the doubly charged ion at m/z 172.2 are the two signals to require, and the b2 ion at 226.15 together with the y2 ion at 197.13 already order the three residues, because each is diagnostic of a two-residue fragment. Amino acid analysis supplies an orthogonal result: lysine, proline and valine in a 1:1:1 ratio, which no dipeptide impurity can reproduce.",
            "The degradation routes are narrow, which makes KPV comparatively easy to control. It has no methionine, tryptophan or cysteine, so oxidation and thiol chemistry are not the main concerns. Hydrolysis of the Lys-Pro and Pro-Val bonds, adduct formation at the lysine side chain and moisture uptake dominate instead. A stability protocol should therefore track free lysine and the two dipeptides rather than oxidised species, and should control water, because a tripeptide that gains three percent water changes the weighed molar amount by the same three percent.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Setting</th><th>Reason</th></tr></thead>
<tbody>
<tr><td>Detection</td><td>214 nm</td><td>No aromatic residue</td></tr>
<tr><td>Column</td><td>C18, 100 × 2.1 mm, 1.8 µm</td><td>Narrow peaks, low dispersion</td></tr>
<tr><td>Gradient</td><td>5 to 25 % acetonitrile</td><td>Keeps KPV off the front</td></tr>
<tr><td>MS</td><td>343.4 (1+), 172.2 (2+)</td><td>Mass and charge confirmation</td></tr>
<tr><td>Orthogonal</td><td>Amino acid analysis 1:1:1</td><td>Sequence-level check</td></tr>
</tbody></table>"""),
        ("Thymosin Alpha-1: the acetyl group and deconvolution", [
            "The N-terminal acetyl group is part of the molecule, not a cosmetic detail. It adds 42.01 Da and removes the only free alpha-amine, which is why direct sequencing of the intact peptide fails and why a digest is needed before any residue can be read. A lot that was never acetylated reads about 42 Da below the declared mass on deconvolution, and that is an identity failure rather than a purity problem.",
            "Two mass conventions sit behind the catalogue value of 3,108.30 Da. That figure is the average mass of the C129H215N33O55 formula; the monoisotopic mass of the same formula is about 3,106.5 Da. A deconvoluted result near 3,106.5 is therefore consistent with the certificate, and a buyer who compares it with 3,108.30 without asking which convention the laboratory used will record a false discrepancy of almost two daltons.",
            "Deconvolution is only as good as the spectrum behind it. For a peptide of this size the charge envelope typically spans m/z 520 to 1,040 for charge states 6+ down to 3+, and the spacing between isotope peaks falls to about 0.17 Da at 6+, so the instrument must resolve the envelope before software can combine it. Ask for the raw spectrum, the charge states used, the calibrant and the deconvolution settings, not only the final number.",
            "Acetylation position is a separate question carrying the same mass. An N-terminal acetyl, an epsilon-acetyl on one of the four lysines and a mixture of both can sit within a few daltons of one another, and localisation needs a digest that isolates the modified peptide or a top-down experiment with electron transfer. The certificate should name the position rather than report only that the peptide is acetylated.",
        ], """<table class="data-table">
<thead><tr><th>Reported value</th><th>Reading</th><th>Buyer action</th></tr></thead>
<tbody>
<tr><td>3,108.30 Da</td><td>Average mass of the formula</td><td>Matches catalogue</td></tr>
<tr><td>3,106.5 Da</td><td>Monoisotopic, about -1.8 Da</td><td>Consistent, not an error</td></tr>
<tr><td>3,066.3 Da</td><td>Unacetylated, about -42 Da</td><td>Identity failure</td></tr>
<tr><td>3,148.3 Da</td><td>One extra acetyl, about +42 Da</td><td>Localise the site</td></tr>
</tbody></table>"""),
        ("ARA-290: identity of an 11-mer without a formula", [
            "The catalogue gives ARA-290 an approximate mass of 1,257 Da and no formula, so the buyer cannot reproduce the calculation. That is the first gap to close: the declared 11-residue sequence, the calculated monoisotopic and average masses, and the state of both termini. Without those fields a deconvoluted number cannot be judged right or wrong, only plausible.",
            "A difference of about one dalton is the most common ambiguity at this size. A C-terminal amide is 0.98 Da lighter than the corresponding free acid, and a single deamidation adds 0.98 Da, so one nominal dalton can mean either a deliberate terminal amide or a degradation product. At 1,257 Da and 10 ppm accuracy that difference is roughly 800 ppm, far outside instrument error, so a high-resolution spectrum settles what a unit-resolution spectrum hides.",
            "Other differences follow the same arithmetic. Loss of 17.03 Da indicates pyroglutamate formation from an N-terminal glutamine or glutamate; 42.01 Da indicates acetylation; 15.99 Da indicates oxidation of a susceptible residue; 79.97 Da indicates phosphorylation or sulfation. Each is a hypothesis about structure, and each needs a confirmatory experiment, normally peptide mapping against a characterised reference rather than a single intact mass.",
        ], """<table class="data-table">
<thead><tr><th>Mass difference</th><th>Interpretation</th><th>Confirmation</th></tr></thead>
<tbody>
<tr><td>0.98 Da</td><td>Amide versus acid, or deamidation</td><td>High-resolution mass</td></tr>
<tr><td>17.03 Da</td><td>Pyroglutamate at the N-terminus</td><td>Digest, then sequence</td></tr>
<tr><td>42.01 Da</td><td>Acetylation</td><td>Digest and localise</td></tr>
<tr><td>15.99 Da</td><td>Oxidation</td><td>Peptide mapping</td></tr>
<tr><td>79.97 Da</td><td>Phosphorylation or sulfation</td><td>Digest and MS/MS</td></tr>
</tbody></table>"""),
        ("Molar against mass: the unit trap", [
            "The three products are sold by mass and studied by molar concentration, and the conversion factor differs by almost an order of magnitude. At 1 mg/mL, KPV is about 2.92 mM, ARA-290 about 0.80 mM and Thymosin Alpha-1 about 0.32 mM. A dilution series copied from a paper that used one molecule will therefore be wrong by a factor of nine if it is applied to another without conversion.",
            "The reverse direction misleads just as easily. A 100 µM solution is 34 µg/mL for KPV but 311 µg/mL for Thymosin Alpha-1, so a statement that a system was exposed to 50 µg/mL describes a very different molar exposure for each. When comparing published work, convert every concentration to molar units first, then check whether vehicle, buffer and exposure time are also comparable.",
            "For laboratory planning, work in micromoles rather than milligrams. Before any content correction, a 5 mg vial holds about 14.6 micromoles of KPV, 4.0 micromoles of ARA-290 and 1.6 micromoles of Thymosin Alpha-1. The number of experiments a vial supports follows from that figure and from the working volume, not from the pack weight.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>1 mg/mL (mM)</th><th>100 µM (µg/mL)</th><th>5 mg vial (µmol)</th></tr></thead>
<tbody>
<tr><td>KPV</td><td>2.92</td><td>34.2</td><td>14.6</td></tr>
<tr><td>ARA-290</td><td>0.80</td><td>125.7</td><td>4.0</td></tr>
<tr><td>Thymosin Alpha-1</td><td>0.32</td><td>310.8</td><td>1.6</td></tr>
</tbody></table>"""),
        ("Solubility, adsorption and recovery", [
            "All three peptides dissolve readily in water, so solubility is rarely the limiting step in making a stock. The practical limits sit elsewhere. KPV is hygroscopic and electrostatic, so weighing a few milligrams on an open bench introduces both moisture and static error, and the smallest weighable amount on a five-place balance sets the lowest concentration the stock can be prepared accurately.",
            "Adsorption is the larger source of loss. KPV is cationic at neutral pH and binds to the negatively charged surface of borosilicate glass, to stainless steel and to some membrane filters; Thymosin Alpha-1 adsorbs most strongly near its isoelectric point, where its net charge is close to zero. Low-binding polypropylene, a passivation rinse and a diluent containing 0.1 percent trifluoroacetic acid or a few percent acetonitrile reduce the loss, and a mass-balance recovery test shows whether the reduction was sufficient.",
            "Filtration follows from size. A 3 kDa cut-off retains Thymosin Alpha-1 but passes both KPV and ARA-290, so a diafiltration or buffer-exchange step written for the 28-mer quietly removes the other two. For sterile filtration, 0.2 µm suits all three, but the membrane material should be checked for adsorption and the first millilitres of filtrate should be discarded.",
        ], None),
        ("Evidence, kept in three columns", [
            "Evidence does not transfer between these molecules, and it does not transfer between tiers within one molecule. A cell-culture result establishes that a preparation produced a measurable response under defined conditions; it does not establish a dose, a route or an outcome in an animal, and an animal result does not establish a human one. The tier should be named whenever a study is cited.",
            "Thymosin Alpha-1 needs a second warning because a regulated product exists. Thymalfasin is the international non-proprietary name of a formulated thymosin alpha-1 medicine available in some markets, and that history is sometimes used to lend authority to a research-grade lot. The research material is not that medicine: manufacturer, purification, formulation, release testing and regulatory status all differ, and a reference to the medicine is not a specification for a powder.",
            "KPV and ARA-290 avoid that complication but have thinner, more model-dependent literatures. Most KPV work is in small systems with short exposures, and ARA-290 work sits largely in preclinical and early clinical stages. Neither supports a general therapeutic statement, and grouping the three under one immune or repair heading merges three separate evidence bases into a claim that none of them carries.",
        ], """<table class="data-table">
<thead><tr><th>Tier</th><th>What it can support</th><th>What it cannot</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Mechanism, assay suitability</td><td>Dose, route, outcome</td></tr>
<tr><td>Animal</td><td>Target engagement, toxicity signals</td><td>A human dose</td></tr>
<tr><td>Early human</td><td>Safety, pharmacokinetics, signals</td><td>Efficacy</td></tr>
<tr><td>Regulated product</td><td>Label uses, for that product only</td><td>A research-grade lot</td></tr>
</tbody></table>"""),
        ("Pack, fill and the supplier audit", [
            "A 5 mg fill is not 5 mg of peptide. Water, counter-ion and residual solvent all contribute to the weighed powder, so net peptide content has to be stated or calculable. Taking a lot at 95 percent chromatographic purity with 6 percent water and 5 percent acetate, for example, the peptide share is roughly 85 percent of the fill, which means two suppliers quoting the same fill can differ by a fifth in the peptide actually supplied.",
            "The audit pack should be lot-specific and traceable. It needs the declared sequence and modification, the calculated and observed masses, the HPLC method identifier with an integration report, the water result, the counter-ion result, residual solvent and elemental impurity data, endotoxin and bioburden where relevant, and a stability statement naming the storage condition. Each item should carry the lot number, because a certificate without one cannot be tied to the vial in hand.",
            "Rejection is easier when the threshold is set before the order. Decide in advance what counts as an unacceptable gap: a purity figure with no method, a mass with no spectrum, a sequence with no modification state, or a retest date with no supporting data. A supplier who answers one field and ignores the rest has answered nothing, and the missing fields are the finding.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>What it proves</th><th>Frequent gap</th></tr></thead>
<tbody>
<tr><td>Sequence declaration</td><td>Identity</td><td>Modification omitted</td></tr>
<tr><td>MS record</td><td>Mass</td><td>No settings or charge states</td></tr>
<tr><td>HPLC method and chromatogram</td><td>Purity basis</td><td>Area percent, no method</td></tr>
<tr><td>Water and counter-ion</td><td>Net peptide</td><td>Not reported</td></tr>
<tr><td>Stability statement</td><td>Storage basis</td><td>No supporting data</td></tr>
</tbody></table>"""),
        ("A worked comparison", [
            "Put the three on a common basis and the pack comparison changes. Using 5 mg vials with illustrative peptide contents of 85, 80 and 78 percent, the corrected peptide masses fall within a fifth of each other, but the molar amounts do not converge: KPV delivers roughly twelve micromoles, ARA-290 about three and Thymosin Alpha-1 about one and a quarter. At an equal price per vial, the 28-mer supplies around nine times fewer micromoles than the tripeptide.",
            "Analytical scope moves the comparison again. A KPV lot can be released on one HPLC run, an intact mass and amino acid analysis; a Thymosin Alpha-1 lot needs the acetyl proof, a deconvolution record and usually a digest; an ARA-290 lot needs a declared sequence before any of the other results can be interpreted. Two quotations that look similar per milligram can therefore differ in the work required to accept the material.",
            "The exercise is a planning tool, not a ranking. The defensible summary stays narrow: three peptides of very different size, three method sets, three evidence bases, and one shared requirement that the lot documentation match the declared identity.",
        ], """<table class="data-table">
<thead><tr><th>Basis</th><th>KPV</th><th>ARA-290</th><th>Thymosin Alpha-1</th></tr></thead>
<tbody>
<tr><td>Fill</td><td>5 mg</td><td>5 mg</td><td>5 mg</td></tr>
<tr><td>Content (assumed)</td><td>85 %</td><td>80 %</td><td>78 %</td></tr>
<tr><td>Net peptide</td><td>4.25 mg</td><td>4.00 mg</td><td>3.90 mg</td></tr>
<tr><td>Micromoles</td><td>12.4</td><td>3.2</td><td>1.3</td></tr>
<tr><td>Purity approach</td><td>RP-HPLC plus AAA</td><td>RP-HPLC plus MS</td><td>RP-HPLC, digest, MS</td></tr>
</tbody></table>"""),
    ],
}

EXTRA["kpv-thymosin-alpha-1-ara-290"] = [s for s in EXTRA["kpv-thymosin-alpha-1-ara-290"] if s[0] != "Molar against mass: the unit trap"]
