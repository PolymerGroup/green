# -*- coding: utf-8 -*-
"""B7 extension: snap-8-matrixyl-formulation, part B.

The base note in notes_extra.py sets the identity and sourcing frame; part A in
notes_b7_snap_a.py covers charge state, solubility, pH, oxidation and emulsion
partitioning. These sections carry the same slug into the work that follows a
formulation decision: the preservative system and its pH coupling, extraction and
recovery before any assay is trusted, how to read a compatibility matrix, how to
design a stability programme around two different degradation routes, what a
grade claim should contain, and what changes between a bench batch and a pilot.

Paragraphs are plain text because the base note is not marked "rich"; only the
table strings carry markup. Numbers are method parameters, pKa values or
regulatory limits, not measurements of any lot. Nothing here is an efficacy or
finished-formulation claim.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES):

    from notes_b7_snap_b import EXTRA as B7_SNAP_B_EXTRA
    for _slug, _sections in B7_SNAP_B_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "snap-8-matrixyl-formulation": [
        ("Preservation is a system property", [
            "Peptides are nutrients. An aqueous base carrying Snap-8 or Matrixyl will support bacteria, yeast and mould unless the system makes growth impossible, and a preservative is only one part of that system. Water activity, pH, chelation, packaging and the microbial quality of the raw materials all contribute, so a preservative selected without reference to them is a guess. For a leave-on cosmetic, preservative efficacy is normally demonstrated by a challenge test to ISO 11930, run in the finished base at the lowest proposed level, with the peptide present. A placebo is not a substitute, because a peptide changes the water phase.",
            "The acidic preservatives show the coupling. Benzoic acid and sorbic acid act through their un-ionised forms, with pKa values near 4.2 and 4.8, so efficacy falls steeply as pH rises above about 5.5. The acidic range slows Snap-8 deamidation but exposes Matrixyl to acid hydrolysis at elevated temperature. Phenoxyethanol is much less pH dependent and is commonly used up to 1%, the EU maximum, often with a chelator or booster such as ethylhexylglycerin, which does not replace a preservative. Formaldehyde releasers need a warning: formaldehyde reacts with primary amines, so Matrixyl's lysine side chains, and more slowly Snap-8's arginine guanidines, offer sites for hydroxymethylation. If one is used, peptide and preservative assays must both show the base is unchanged.",
        ], """<table class="data-table">
<thead><tr><th>Class</th><th>pH dependence</th><th>Check in base</th></tr></thead>
<tbody>
<tr><td>Benzoic, sorbic acid</td><td>Below pH 5.5</td><td>Hydrolysis</td></tr>
<tr><td>Phenoxyethanol</td><td>Broad</td><td>Partitioning</td></tr>
<tr><td>Formaldehyde releaser</td><td>Broad</td><td>Amine reaction</td></tr>
<tr><td>Isothiazolinone</td><td>Broad</td><td>Leave-on limit</td></tr>
</tbody></table>"""),

        ("Extraction and recovery before the assay", [
            "An assay result for a peptide in a cream describes an extraction, not the cream. The matrix contains polymers, oils, surfactants and preservatives, any of which can retain the peptide, suppress its ionisation or add peaks at the detection wavelength. Method development therefore starts with a spike-and-recovery experiment in a placebo of the intended base: add a known amount at the use level, equilibrate, extract, and compare the response with a standard prepared in the same final solvent. A neat-solution calibration is convenient and often wrong, because it ignores both recovery and matrix effects.",
            "Recovery limits are a decision, not a discovery: 80 to 120% of the added amount is a common window for a mid-range spike, with the limits written before the experiment. Breaking an emulsion needs heat, salt or a water-miscible solvent, and the choice depends on the peptide. Snap-8 is hydrophilic but anionic, so a cationic polymer can hold it and a high-salt extraction may be needed. Matrixyl is amphiphilic, and an extraction that leaves part of the oil phase behind will under-report it. Filtration is the other silent loss, because nylon and some PVDF membranes bind peptides; compare filtered and centrifuged aliquots. A mass balance across extract, filter and container separates poor recovery from degradation. If both share a base, resolve them on one gradient or use separate methods, since a combined assay hides one behind the other.",
        ], None),

        ("Reading a compatibility matrix", [
            "A compatibility matrix is a screening aid, not a release document. Its useful form names the ingredient class, the likely failure mode and the test that would reveal it, and leaves the verdict to a measurement in the intended base. A component can be chemically compatible and physically incompatible at once: an anionic thickener may not react with Snap-8 and still produce haze through a pH shift, and a solubiliser may keep Matrixyl clear while carrying the peroxides that oxidise Snap-8's methionine.",
            "The classes worth listing are the ones a cosmetic base actually contains: anionic and non-ionic thickeners, cationic polymers, chelators, humectants, non-ionic surfactants, ethanol, antioxidants and the preservative system. The interactions follow charge and surface activity. A cationic polymer is the most likely to bind anionic Snap-8, and a charged carbomer offers the same risk in weaker form. Matrixyl's palmitoyl tail makes it the molecule that partitions into micelles and oil, and the one whose assay falls when a filter or an interface takes it up. Ethoxylated surfactants are not excluded, but their peroxide value belongs in the file. High glycol levels change water activity and can weaken preservation without touching either peptide.",
        ], """<table class="data-table">
<thead><tr><th>Component</th><th>Snap-8</th><th>Matrixyl</th><th>Watch</th></tr></thead>
<tbody>
<tr><td>Anionic thickener</td><td>Charge</td><td>Phase risk</td><td>Haze, assay</td></tr>
<tr><td>Cationic polymer</td><td>Binding</td><td>Lower risk</td><td>Recovery</td></tr>
<tr><td>Surfactant</td><td>Peroxide source</td><td>Solubiliser</td><td>Peroxide value</td></tr>
<tr><td>Glycol</td><td>Soluble</td><td>Soluble</td><td>Water activity</td></tr>
</tbody></table>"""),

        ("Designing the stability programme", [
            "A stability programme answers a question that must be written first: which attribute, at which limit, defines failure? For these two peptides the answer differs. Snap-8's characteristic degradant is methionine sulfoxide, so the assay must resolve it and the protocol must control light, headspace oxygen and peroxide sources. Matrixyl has no methionine, cysteine, tryptophan or histidine, so direct oxidation is not its main route; its risks are backbone hydrolysis, adsorption and aggregation at interfaces, and a change in the solubility of the palmitoyl chain as the base changes.",
            "The design is ordinary: real-time storage at the intended temperature, an accelerated condition such as 40 °C and 75% relative humidity, an intermediate condition if the data trend, freeze-thaw cycles for an emulsion and a photostability exposure. Timepoints at 0, 1, 2, 3 and 6 months are a common minimum for a development batch. The attribute list should include appearance, pH, peptide assay, specified degradants, preservative content, viscosity and phase separation, and the packaging variants proposed. Placebo samples attribute a degradant peak, and spiked placebo keeps recovery honest. Report trends, not one passing timepoint, and treat 40 °C as a screening condition: an emulsion can phase-invert there for reasons unrelated to the peptide, and hydrolysis does not always follow Arrhenius.",
        ], None),

        ("What grade actually means", [
            "Grade is a specification, not an adjective. The same sequence can be sold as a research material or as a cosmetic ingredient, and the difference lies in the documents and controls behind the pack, not in the name on the label. A cosmetics buyer should ask for a lot-specific certificate that states sequence and molecular weight with the method, purity by a named HPLC method with wavelength and gradient, counter-ion, water content, residual solvents, elemental impurities, microbial limits and appearance. The counter-ion is often under-checked: acetate is customary; trifluoroacetate from purification is a residue to declare.",
            "The file should also carry an SDS, a retest date with its storage condition, a statement of origin, an allergen declaration and a change-control commitment. For the destination market, confirm that the ingredient can be listed at all: the EU uses CosIng, China uses IECIC, and other markets keep their own inventories. No certificate authorises a claim. Handling is part of the grade question: a lyophilised cake is hygroscopic, so bring the vial to room temperature before opening, weigh in low humidity and keep the stock cold and dark. The pack also limits weighing resolution: 10 mg and 100 mg for Snap-8, 10 mg for Matrixyl; this sets how small an accurate batch can be.",
        ], None),

        ("From bench batch to pilot", [
            "Scale-up is not multiplication. A lab batch made in a beaker with an overhead stirrer becomes, at pilot scale, a jacketed vessel with different heat transfer, a longer cool-down, a larger surface-to-volume ratio and a pump and filter in the path. The formula can be identical and the product still differ, because the peptide sees a different thermal history and a different interface. The first task is to write the process as parameters: addition temperature, mixing regime, hold time, filtration and fill, each with a range.",
            "Peptide addition belongs at cool-down, after the pH has been set and the emulsion has formed, under low-shear mixing. High shear after addition creates foam, and foam is an interface where an amphiphilic peptide such as Matrixyl accumulates; air entrainment also feeds oxidation of Snap-8's methionine. A stock solution, assayed before use, is more accurate than weighing milligrams into a tank, and corrects for purity and water content. Filtration for preservation must be checked for peptide loss, because a 0.22 µm membrane can retain a surface-active peptide, and a flush volume is part of the method. Cleaning validation should include a peptide-specific rinse check, and the pilot record should show actual, not set, temperatures and times.",
        ], None),
    ]
}
