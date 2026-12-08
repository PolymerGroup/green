# -*- coding: utf-8 -*-
"""B3 supplement: extended technical sections for the glutathione / AICAR / 5-Amino-1MQ note.

Each entry maps a note slug to a list of (heading, paragraphs, table-or-None) tuples
that are appended to the base note's sections.
"""

EXTRA = {
    "glutathione-aicar-5-amino-1mq": [
        ("GSH and GSSG: measuring a redox pair", [
            "The catalogue product is the reduced form, but any real measurement sees a redox pair. Oxidised glutathione (GSSG) is the disulfide dimer: CAS 27025-41-8, C20H32N6O12S2, 612.63 Da. It is two GSH units less two hydrogens, so total glutathione in GSH equivalents is GSH plus twice GSSG. A certificate that reports a glutathione result without naming the species has not defined the redox state of the lot.",
            "Three assay families answer different questions. Thiol-reactive colorimetry uses 5,5'-dithiobis(2-nitrobenzoic acid), which reacts with a free thiol to release the 2-nitro-5-thiobenzoate anion, absorbing at 412 nm with an extinction coefficient near 14,150 per mole per centimetre. It is fast but reports thiols rather than glutathione, so cysteine, protein thiols and other reductants interfere, and GSSG is invisible unless reduced first. Enzymatic recycling is more specific: glutathione reductase reduces GSSG with NADPH and the thiol generated is fed back into the colour reagent, amplifying the signal. Separation methods, with a thiol label such as monobromobimane or with tandem mass spectrometry, resolve GSH and GSSG as separate peaks.",
            "Glutathione has no strong chromophore, so detection near 210 nm is close to the mobile-phase cut-off and a single-wavelength trace is weak identity evidence. Derivatisation or mass spectrometry is the defensible route, and the certificate should say which was used.",
            "GSSG is normally the minor component, so handling decides the result. Free thiols oxidise during workup and the artefact runs one way: GSH falls and GSSG rises. The usual controls are acidic extraction with metaphosphoric or sulfosalicylic acid, EDTA to hold the metal ions that catalyse oxidation, alkylation with N-ethylmaleimide before GSSG is reduced, and cold, rapid handling. Alkaline conditions should be avoided, since the thiolate is far more reactive than the thiol.",
            "The GSH/GSSG ratio is widely quoted and easy to over-read. It depends on the extraction, the labelling chemistry and the delay before quenching, so two laboratories can report different ratios for the same cells. Turning a ratio into a redox potential needs the pH and concentrations used in the Nernst expression, and the couple's standard potential is about -240 mV.",
        ], """<table class="data-table">
<thead><tr><th>Species</th><th>CAS</th><th>MW</th><th>Reported as</th></tr></thead>
<tbody>
<tr><td>GSH</td><td>70-18-8</td><td>307.32</td><td>Free thiol</td></tr>
<tr><td>GSSG</td><td>27025-41-8</td><td>612.63</td><td>Disulfide dimer</td></tr>
<tr><td>Total, GSH equivalents</td><td>—</td><td>—</td><td>GSH + 2 × GSSG</td></tr>
</tbody></table>"""),
        ("AICAR: nucleoside identity, assay and hydrolysis", [
            "AICAR, called acadesine in the pharmacology literature, is a nucleoside and not a nucleotide: the 5'-hydroxyl is free. In cells, adenosine kinase phosphorylates it to ZMP, which mimics AMP at AMP-activated protein kinase; ZMP is also a normal intermediate in de novo purine biosynthesis, at the AICAR transformylase step. ZMP is a different material, one phosphate heavier and far more polar, and it should not be substituted for AICAR.",
            "The imidazole ring absorbs in the ultraviolet, with a maximum around 265 to 270 nm in neutral solution, so HPLC with ultraviolet detection is practical. The maximum and the absorptivity depend on protonation, so the method should be buffered and the wavelength stated. An area percentage at one wavelength still does not prove that the peak is AICAR; mass confirmation and a retention match are needed.",
            "The main liability is the glycosidic bond. Acid and heat hydrolyse it, releasing 5-aminoimidazole-4-carboxamide (AICA, C4H6N4O, 126.12 Da) and ribose. AICA is small, polar and early-eluting, and a gradient that starts too late will miss it. Hydrolysis is also why a solution should be buffered near neutrality, made fresh and filtered rather than autoclaved.",
            "Other questions are typical of a nucleoside. Is the product the free nucleoside or a salt? Fermentation-derived material can carry adenosine or inosine, close in retention and in mass, so the impurity profile should be inspected. Residual methanol, ethanol or dimethylformamide should be reported.",
        ], """<table class="data-table">
<thead><tr><th>Species</th><th>Formula</th><th>MW</th><th>Role</th></tr></thead>
<tbody>
<tr><td>AICAR</td><td>C9H14N4O5</td><td>258.23</td><td>Catalogue material</td></tr>
<tr><td>ZMP</td><td>C9H15N4O8P</td><td>338.21</td><td>Phosphorylated metabolite</td></tr>
<tr><td>AICA</td><td>C4H6N4O</td><td>126.12</td><td>Hydrolysis product</td></tr>
</tbody></table>"""),
        ("5-Amino-1MQ: a permanent cation and its iodide", [
            "5-Amino-1MQ is 5-amino-1-methylquinolin-1-ium iodide. The name and the formula in the identity table describe a salt rather than a neutral molecule: the cation is C10H11N2+ at 159.21 Da and the iodide is 126.90 Da. The charge sits on the ring nitrogen after methylation and does not titrate, so the compound cannot be neutralised by changing pH, will not partition into an organic phase as a free base, and has little retention on a conventional C18 column without an ion-pairing reagent.",
            "Ion-pair chromatography is the usual answer. An anionic pairing reagent, sodium 1-hexanesulfonate or 1-octanesulfonate, forms a lipophilic neutral pair with the cation and gives retention on a C18 column. Acidic pairing agents such as trifluoroacetic acid or heptafluorobutyric acid are a common alternative, with the caveat that they suppress signal if mass spectrometry follows. Strong cation exchange or a mixed-mode phase avoids the pairing reagent altogether. Detection can be ultraviolet, because the quinolinium ring absorbs in the near ultraviolet, or electrospray in positive mode at m/z 159.1 for the cation.",
            "The counter-ion needs its own measurement. Positive-mode electrospray sees the cation and not the iodide, so a mass spectrum alone cannot establish salt stoichiometry. Iodide is well retained on an anion-exchange column and can be quantified by suppressed conductivity, and iodine can also be measured by inductively coupled plasma techniques. Elemental analysis for carbon, hydrogen, nitrogen and iodine remains a direct check of the formula, and ion chromatography also shows chloride or sulfate, since a different counter-ion is a different product with a different molecular weight. The cation is about 55.6% of the salt by mass.",
            "Process impurities follow from the chemistry. Quaternisation with methyl iodide leaves residual methyl iodide, which is volatile and normally removed by drying, but a headspace gas chromatography result confirms it. Quinoline precursors are the other plausible carry-over. Iodide salts can darken on light exposure as iodide is oxidised, so a colour shift is a handling signal rather than proof of a purity failure.",
        ], """<table class="data-table">
<thead><tr><th>Parameter</th><th>Expected</th><th>Method</th></tr></thead>
<tbody>
<tr><td>Cation</td><td>m/z 159.1</td><td>ESI positive</td></tr>
<tr><td>Iodide</td><td>About 44.4% by mass</td><td>Ion chromatography</td></tr>
<tr><td>Formula</td><td>C10H11IN2</td><td>Elemental analysis</td></tr>
<tr><td>Residual methyl iodide</td><td>Stated, low</td><td>Headspace GC</td></tr>
</tbody></table>"""),
        ("Solubility and the vehicle matrix", [
            "The three products dissolve for three different reasons, and one vehicle will not serve all of them. Glutathione is a small polar peptide with two carboxylates and a thiol; it dissolves readily in water, poorly in non-polar solvents, and its solubility depends on pH because the carboxylates ionise. AICAR is a polar nucleoside, moderately water-soluble and often handled as a concentrated stock in dimethyl sulfoxide. 5-Amino-1MQ is an ionic salt; it dissolves in water because of the iodide and has little organic solubility unless the cation is paired.",
            "Vehicle choice carries chemistry. Dimethyl sulfoxide is not inert towards thiols and can promote disulfide formation, particularly with trace metal ions and warmth, so a glutathione stock in it should be treated as short-lived. Phosphate buffers do not stop metal-catalysed oxidation; EDTA does more for a glutathione solution than a change of buffer. For the quinolinium salt the common failure is dilution, where a concentrated organic stock precipitates as it meets an aqueous buffer.",
            "Record what was actually dissolved: solvent, nominal concentration, pH, filtration and time. For glutathione, confirm concentration by a thiol assay rather than by mass, because oxidation changes the analyte without changing the mass. At low concentration, check recovery from the actual container; thiols and aromatic cations both adsorb to surfaces to some degree.",
        ], """<table class="data-table">
<thead><tr><th>Vehicle</th><th>Glutathione</th><th>AICAR</th><th>5-Amino-1MQ</th></tr></thead>
<tbody>
<tr><td>Water</td><td>Readily soluble</td><td>Moderate</td><td>Soluble as salt</td></tr>
<tr><td>Phosphate buffer</td><td>Soluble</td><td>Soluble</td><td>Soluble</td></tr>
<tr><td>Dimethyl sulfoxide</td><td>Limited</td><td>Stock solvent</td><td>Limited</td></tr>
</tbody></table>"""),
        ("Stability, packaging and transit", [
            "Each product fails by a different route, so the storage condition should follow the chemistry rather than a family table. Glutathione fails by oxidation, first to the disulfide and then to mixed disulfides. AICAR fails by hydrolysis of the glycosidic bond, which is acid- and heat-catalysed. 5-Amino-1MQ has no hydrolysable group; its risks are moisture uptake, light-driven iodide oxidation and residual solvent.",
            "The solid state is more stable than solution for all three. A sealed amber glass vial with a polytetrafluoroethylene-lined cap, a desiccant and, where available, a nitrogen headspace covers the main risks. The vial should reach room temperature before it is opened, so that condensation does not form on the powder.",
            "In solution the rules are short. Glutathione solutions should be acidic, chelated and fresh, because a neutral, warm, aerated solution is the worst case. AICAR solutions should be buffered near neutrality and filtered rather than autoclaved. 5-Amino-1MQ solutions should be protected from light and inspected for colour change before use.",
            "Pack format is part of the specification. A milligram vial kit is a different unit from a gram bulk pack, and the label should carry the product name, CAS, lot, fill, form, storage condition and research-use statement. Where the fill is small, an overfill is normal to allow for transfer losses.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>Degradation route</th><th>Packaging control</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>Oxidation to GSSG</td><td>Amber, inert gas, desiccant</td></tr>
<tr><td>AICAR</td><td>Glycosidic hydrolysis</td><td>Dry solid, neutral solution</td></tr>
<tr><td>5-Amino-1MQ</td><td>Moisture and light</td><td>Amber, desiccated</td></tr>
</tbody></table>"""),
        ("Evidence hierarchy and wording", [
            "The three literatures are not comparable, and a catalogue that lists them side by side can imply an equivalence that does not exist. Glutathione has a very large literature because it is an endogenous molecule present in every cell; most of it concerns endogenous redox biology, and a separate clinical literature exists for glutathione as a substance in some jurisdictions. None of that turns a research-grade catalogue powder into a medicine.",
            "AICAR's literature is dominated by its use as a pharmacological tool. Phosphorylation to ZMP activates AMP-activated protein kinase, which is why AICAR appears in metabolic studies, but the same phosphorylation feeds purine biosynthesis and inhibits AICAR transformylase, and some reported effects are not explained by AMPK at all. A study that uses AICAR as an AMPK activator without controlling the AMPK-independent routes is weaker evidence than its abstract suggests.",
            "5-Amino-1MQ has the smallest literature of the three. Its theme is inhibition of nicotinamide N-methyltransferase, an enzyme that consumes S-adenosylmethionine and produces N-methylnicotinamide. The reported work is preclinical, in cells and in animal models, and NNMT biology differs between tissues.",
            "The honest hierarchy runs from an enzyme or binding assay, through a cell model, to an animal model and then to human data, and a result at one level does not carry to the next automatically. The exposure question is the usual gap: a concentration that works in a dish is not evidence that the same concentration is reached in an animal or a person.",
        ], """<table class="data-table">
<thead><tr><th>Level</th><th>Glutathione</th><th>AICAR</th><th>5-Amino-1MQ</th></tr></thead>
<tbody>
<tr><td>In vitro</td><td>Extensive</td><td>Extensive</td><td>Reported</td></tr>
<tr><td>Animal</td><td>Reported</td><td>Reported</td><td>Limited</td></tr>
<tr><td>Human</td><td>Substance-level</td><td>Limited</td><td>None located</td></tr>
</tbody></table>"""),
        ("Supplier qualification: documents and questions", [
            "Supplier qualification for these products is mostly a documentation exercise. The lot certificate should name the assay method and its basis, give the chromatogram with integration parameters, state water content and counter-ion where relevant, and list residual solvents and elemental impurities against a recognised limit.",
            "The product-specific questions separate suppliers. For glutathione: is the material the reduced form, what is the GSSG content, how was the assay done, and is the result on a dried basis. For AICAR: is it the free nucleoside or a salt, what are the ZMP and adenosine contents, and which solvents were used. For 5-Amino-1MQ: what is the iodide assay, is the counter-ion exclusively iodide, and what is the residual methyl iodide.",
            "The laboratory behind the certificate matters as much as the certificate. A quality management system certified to ISO 9001 says something about process control; accreditation of a testing laboratory to ISO/IEC 17025 says something about the competence of specific methods. Ask which methods are in-house, which are subcontracted, and how a method change is notified.",
            "Red flags are consistent: a certificate with no lot number, a purity figure with no method, the same chromatogram for different lots, a water result missing from a hygroscopic solid, and a salt product without a counter-ion result. Any one of these is a question; several together are a reason to look elsewhere.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Product</th><th>Document</th></tr></thead>
<tbody>
<tr><td>Reduced form and GSSG content</td><td>Glutathione</td><td>Lot COA, assay method</td></tr>
<tr><td>Free nucleoside or salt</td><td>AICAR</td><td>COA, MS, solvents</td></tr>
<tr><td>Iodide stoichiometry</td><td>5-Amino-1MQ</td><td>Ion chromatography</td></tr>
</tbody></table>"""),
        ("Worked comparison: moles, mass and documents", [
            "A worked comparison is the fastest way to see whether three quotations are really comparable. Compare moles of the stated species rather than pack price, because the molecular weights differ and one product is a salt in which less than half the mass is the active cation.",
            "Take a 100 mg fill of each. Glutathione at 307.32 Da is 0.325 mmol if the material is the pure free acid. AICAR at 258.23 Da is 0.387 mmol. 5-Amino-1MQ at 286.11 Da is 0.350 mmol of salt, and because the cation is 55.6% of the mass, the same vial carries 55.6 mg of cation while the molar amount stays at 0.350 mmol. Those figures are the denominator; the quoted price divided by the denominator is a price per millimole, and that is the number to compare.",
            "The numerator needs the same care. A purity figure by HPLC area is not an assay. If the certificate gives an assay on a dried basis, the fill multiplied by the assay gives the active mass; if it gives only an area percentage, the active mass is unknown and the price per millimole cannot be calculated.",
            "Then weight the documents. A quotation with a lot-specific certificate, chromatogram, identity record and water result is not the same offer as one with a generic certificate, even at the same price. A missing assay basis, a missing counter-ion result for the salt and a missing water result for a hygroscopic solid are disqualifying rather than negotiable.",
        ], """<table class="data-table">
<thead><tr><th>Product</th><th>MW</th><th>mmol per 100 mg</th><th>Active fraction</th><th>Decisive document</th></tr></thead>
<tbody>
<tr><td>Glutathione</td><td>307.32</td><td>0.325</td><td>Reduced free acid</td><td>Assay basis, GSSG</td></tr>
<tr><td>AICAR</td><td>258.23</td><td>0.387</td><td>Free nucleoside</td><td>MS, impurity profile</td></tr>
<tr><td>5-Amino-1MQ</td><td>286.11</td><td>0.350</td><td>55.6% cation</td><td>Iodide assay</td></tr>
</tbody></table>"""),
    ]
}

EXTRA["glutathione-aicar-5-amino-1mq"] = [s for s in EXTRA["glutathione-aicar-5-amino-1mq"] if s[0] != "Supplier qualification: documents and questions"]
