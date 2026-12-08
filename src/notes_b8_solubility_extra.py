# -*- coding: utf-8 -*-
"""B8 extension: peptide-solubility-reconstitution.

Content only; notes.py renders it. The base article for this slug lives in
notes_extra.py as EXTRA_NOTES and is not modified here. The base note covers
solvent and pH in outline and concentration and handling in outline; this module
adds the operational layer beneath those headings: what "dissolved" is taken to
mean, how sequence and counter-ion steer the first solvent choice, a tiered
solvent ladder, pH and ionic-strength effects, co-solvent selection and removal,
concentration limits, aggregation, adsorption to labware, filtration,
reconstitution technique, a diagnostic order for incomplete dissolution, assay
and recovery, a worked archetype matrix, and the record needed to make a
preparation reproducible.

Nothing here reports a measurement from any lot. No figure is an analytical
result, a specification or a validated protocol: numbers that appear are pKa
values of free amino acids, buffer pKa ranges, pore sizes, guideline proportions
or explicitly hypothetical arithmetic. No statement describes a biological
effect or a product performance claim.

The base note is not marked "rich", so paragraph strings are escaped by the
renderer; keep them plain text. Only the optional table strings carry markup.

Wiring (do not modify the base files from this module):

    from notes_b8_solubility_extra import EXTRA as B8_SOLUBILITY_EXTRA
    _EXTRA_NOTE_INDEX = {n["slug"]: n for n in EXTRA_NOTES}
    for _slug, _sections in B8_SOLUBILITY_EXTRA.items():
        _EXTRA_NOTE_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "peptide-solubility-reconstitution": [
        ("What dissolved means at the bench", [
            "At the bench, dissolved is an operational judgement rather than a measured property. A preparation is accepted as dissolved when it shows no visible particles against dark and light backgrounds, no haze when diluted into the method buffer, and a signal that behaves like the standard. None of that establishes thermodynamic solubility, which is the concentration at which dissolved and undissolved peptide coexist at equilibrium. A bench solution is often a kinetic state that has not reached it: it can be supersaturated, and it can deposit during standing, on dilution or inside an autosampler.",
            "Solubility belongs to the system, not the peptide alone. Sequence and salt form, solvent, pH, ionic strength, temperature and time all move it, so a figure quoted without those conditions cannot be transferred. Treat each starting condition as a hypothesis, test it at the working concentration and temperature the method will use, and inspect at the timescale of the run.",
        ], None),
        ("Reading the sequence and the counter-ion", [
            "A sequence gives the first useful map. At a given pH, aspartate and glutamate side chains are negative, lysine and arginine are positive, histidine is partly positive near neutrality, the N-terminus is positive and the C-terminus negative. The isoelectric point is the pH of zero net charge, and a peptide is often least soluble there. Approximate side-chain pKa values - aspartate 3.9, glutamate 4.3, histidine 6.0, cysteine 8.3, tyrosine 10.1, lysine 10.5, arginine 12.5 - are those of the free amino acids and shift in a peptide, so the calculation ranks likely behaviour rather than predicting a number. At pH 7 a basic peptide is positive and an acidic peptide negative.",
            "The counter-ion is part of the material. Peptides purified by reversed-phase chromatography are commonly trifluoroacetate salts, and residual trifluoroacetic acid can take an unbuffered solution to about pH 2; acetate, chloride and ammonium salts behave differently. The salt form changes the mass weighed, the pH of the first solution, the hygroscopicity of the powder and the ion-pairing background in a chromatogram. A vial that dissolves readily in water may be dissolving because the water has become acidic. Record the salt form, and if it is not stated, measure the pH of the first solution.",
            "The sequence also flags liabilities: free cysteine oxidises, methionine and tryptophan oxidise, asparagine and glutamine can deamidate, and N-terminal glutamine can cyclise. Those risks argue for the mildest pH and the shortest exposure.",
        ], None),
        ("Choosing a solvent in tiers", [
            "Solvent choice is a ladder, climbed from the mildest rung. Start with purified water. If the solution is hazy or the pH is uncontrolled, move to a buffer that holds the pH the sequence needs and the assay tolerates: ammonium acetate or formate for mass spectrometry, phosphate, Tris or citrate for ultraviolet work and general handling. If the peptide is still not fully dissolved, add the smallest amount of a water-miscible organic co-solvent that gives a clear solution, and only then consider a dilute acid or base to move the charge, or a very low level of detergent to break surface interactions. Each step adds a variable that travels into the assay.",
            "The least aggressive solvent that works is usually right, but the assay sets a hard boundary. A co-solvent that keeps the peptide in solution and suppresses the ion signal, shifts a circular dichroism spectrum or kills the cells has not solved the problem; it has moved it. Check the method's tolerance for organic fraction, dimethyl sulfoxide and detergent before the first weighing, and record the final composition as part of the sample. A volatile buffer is preferable when the sample will be dried or injected, because non-volatile salts deposit on the interface.",
        ], """<table class="data-table">
<thead>
<tr><th>Class</th> <th>Examples</th> <th>Use</th> <th>Cost</th></tr>
</thead>
<tbody>
<tr><td>Water</td> <td>Purified</td> <td>First try</td> <td>pH drifts</td></tr>
<tr><td>Volatile buffer</td> <td>Ammonium salts</td> <td>MS pH control</td> <td>Low capacity</td></tr>
<tr><td>Phosphate, Tris</td> <td>UV, cell work</td> <td>Stable pH</td> <td>Non-volatile</td></tr>
<tr><td>Acetonitrile, methanol</td> <td>10 to 30 percent</td> <td>Wets powder</td> <td>Injection load</td></tr>
<tr><td>DMSO, DMF</td> <td>Stock</td> <td>Strong solvent</td> <td>Viscosity</td></tr>
<tr><td>Dilute acid or base</td> <td>Acetic acid</td> <td>Charge control</td> <td>Local extremes</td></tr>
</tbody>
</table>"""),
        ("pH, buffers and ionic strength", [
            "pH is the strongest single lever because it sets the charge. Solubility often falls to a minimum at the isoelectric point and rises one or two pH units away from it as the net charge grows. The working pH is a compromise between charge, stability and the buffer the method can accept. Acidic conditions favour protonation but can hydrolyse aspartyl-prolyl bonds and promote deamidation; alkaline conditions accelerate deamidation, disulfide exchange and oxidation. Choose the mildest pH that gives sufficient charge, then buffer it rather than relying on an unbuffered solution whose pH drifts as the peptide dissolves.",
            "Buffer identity matters as much as pH value. Phosphate has a second pKa near 7.2 and binds divalent metals; Tris has a pKa near 8.1, reacts with aldehydes and binds some metals weakly; acetate buffers near 4.8, and citrate covers three ranges but chelates metals. Ionic strength adds a second control: one half of the sum of each concentration multiplied by the square of its charge screens electrostatic repulsion, and the effect is not monotonic. A little salt can increase solubility, while a lot can salt out a hydrophobic peptide. Specific ions matter too, and trace iron, copper and zinc can catalyse oxidation or bridge molecules. Metal-free water and a check of the buffer's metal content are part of the preparation.",
            "In a mixed solvent the glass electrode reads an apparent pH, so report the composition and the value together.",
        ], None),
        ("Co-solvents and their removal", [
            "Co-solvents work by lowering the dielectric constant of the medium and disrupting the hydrophobic interactions that hold peptide molecules together or to a surface. Acetonitrile and methanol are volatile, compatible with reversed-phase separation and mass spectrometry, but both can denature or precipitate a peptide that needs a more aqueous environment. Dimethyl sulfoxide is a strong solvent for aromatic and hydrophobic peptides, yet it is viscous, hygroscopic, freezes near 18 degrees Celsius and can carry peroxide impurities. The co-solvent is part of the sample, not a neutral bystander.",
            "Removal or dilution needs as much thought as dissolution. Diluting a co-solvent stock into the final buffer can drop the peptide below its solubility in the new mixture, so add it slowly with mixing and watch for haze. For cell work the residual solvent is often kept at or below about one percent and matched in the vehicle control; for chromatography it must fit the loading tolerance of the column; for spectroscopy it may change the readout. Dialysis, solid-phase extraction and evaporation can each lose peptide to the membrane, the sorbent or the vessel wall, so every removal step needs its own recovery check.",
        ], None),
        ("Concentration and the solubility ceiling", [
            "Concentration is a preparation variable, not a label. The nominal value calculated from the weighed mass overstates the peptide if the powder contains counter-ion, water or a bulking agent. Where the assay depends on an accurate value, correct for the net peptide content stated on the certificate, and record the correction. The working concentration should sit below the solubility ceiling with a margin for the temperature drop in a cold room and for the local concentration at an evaporating meniscus.",
            "Both ends of the range have failure modes. At low concentration, adsorption to labware removes a larger fraction of the sample and the measured value can fall without any degradation. At high concentration, viscosity slows mixing and filtration, aggregation accelerates, and a solution that was clear at one milligram per millilitre may not be clear at ten. Prepare the concentration the method needs, not the highest the vial allows, and make one verified dilution rather than a long chain of them.",
        ], None),
        ("Aggregation in solution", [
            "Aggregation is the assembly of peptides into dimers, oligomers, fibrils or amorphous precipitate. It can be reversible or irreversible, and the visible result is only the end of the process. Hydrophobic collapse, beta-sheet stacking, disulfide-linked oligomers and metal bridging occur in solution; interfaces accelerate all of them, which is why foaming, filtration and vigorous mixing are not neutral operations. Sequences with long hydrophobic runs, alternating hydrophobic and hydrophilic patterns, several cysteines or stretches of glutamine and asparagine are the usual candidates.",
            "Control is mostly about avoiding the trigger: keep the concentration low, the temperature stable, the interfaces small and the buffer metal-free, and avoid freeze-thaw cycles that concentrate the peptide at the ice interface. Arginine, glutamate or a very low level of a non-ionic detergent are sometimes used to suppress assembly, but each must be checked against the assay. Detection needs more than the eye: turbidity, dynamic light scattering, size-exclusion chromatography, native mass spectrometry and dye-binding methods answer different questions, and a clear solution can still contain small oligomers that pass a filter.",
        ], None),
        ("Adsorption to labware", [
            "Peptides adsorb to glass, polystyrene, silicone, stainless steel and many filter membranes, and the loss is largest where it is least expected: dilute solutions in clean containers. The fraction lost depends on the surface area, the contact time, the peptide's hydrophobicity and charge, and the ionic strength, so a recovery problem can appear when a method is scaled down or moved to a different vial. A low result is not automatically degradation, and a loss that follows the container is a preparation artefact.",
            "Low-binding polypropylene tubes and tips, siliconised glass and minimal transfers reduce the surface. Rinsing a vessel with the sample before keeping it, or with a carrier the method tolerates, can saturate sites; a blocking protein is effective but usually incompatible with mass spectrometry. Autosampler vials deserve their own check, because a sample stable in the tube can disappear overnight in a different plastic. Compare the assay before and after a transfer to measure the loss.",
        ], None),
        ("Filtration as sample preparation", [
            "Filtration removes undissolved particles before injection or spectroscopy; it is not a purification step, and it does not prove that the peptide is dissolved. Membrane chemistry matters. Polyvinylidene fluoride and polyethersulfone bind relatively little peptide, nylon binds substantially and is a poor choice for dilute samples, cellulose acetate is low-binding, and polytetrafluoroethylene is hydrophobic and needs pre-wetting with an alcohol.",
            "Pre-wet and rinse the filter, discard the first portion of filtrate, match the filter diameter to the volume so that dead volume does not dominate, and avoid forcing a blocked filter with pressure that drives particles through. Record the membrane, the pore size and the lot. A 0.45 micrometre filter clarifies and a 0.22 micrometre filter removes particles and is used where sterility is claimed, but neither retains a small oligomer. Assay the filtrate against the unfiltered solution to see what the filter took.",
        ], None),
        ("Reconstitution technique", [
            "Reconstitution is a sequence of small, deliberate steps. Let the vial reach room temperature before opening it, so that moisture does not condense on a cold powder, and tap it down so the cake sits at the bottom. Add the solvent slowly down the wall or along the septum rather than directing a stream at the powder. Wet the solid, then swirl or invert gently; vortexing creates an air-liquid interface, promotes oxidation and aggregation, and is the wrong tool for a peptide. Allow time, because a cake can take minutes to wet through.",
            "For a difficult lot, add the smallest volume of the strongest tolerated solvent first to wet the powder, then dilute to the final composition with buffer, so that the peptide never sits at a high local concentration. With a septum vial, vent with a needle, use a fine-gauge syringe, and account for the dead volume. Record the volume actually added and the final concentration rather than the intended one; a nominal figure that assumes complete transfer and complete dissolution is not a measurement.",
        ], None),
        ("Incomplete dissolution: a diagnostic order", [
            "When the powder does not dissolve, the order of checks saves time. Inspect against dark and light backgrounds, and distinguish haze from particles from dust or fibres. Measure the pH. Note whether the solid is a floating film, a compacted cake or a gel. Then work through the likely causes: the solvent polarity is wrong; the pH is near the isoelectric point; the concentration exceeds the ceiling; the counter-ion was not accounted for; the powder was not wetted; the peptide is aggregating; the buffer has precipitated a salt; or the haze comes from the vial.",
            "The wrong responses are easy to list: adding more solvent without recording it, heating aggressively, sonicating a warm solution, filtering and calling the result dissolved, or adjusting pH with concentrated acid or base. Change one variable at a time, record the change and the observation, and stop when the working concentration is clear and stable. If particles persist after a proper attempt, change the solvent system or lower the working concentration; do not report a concentration derived from an incompletely dissolved sample.",
        ], None),
        ("Assay, mass balance and recovery", [
            "An assay answers a narrower question than the preparation does. Mass balance is the frame: the amount weighed, corrected for net peptide content and dilution, is compared with the amount found in solution. A spike-and-recovery experiment separates method loss from sample loss. Spike a matrix-matched blank before preparation and a second aliquot after preparation; the first shows what the whole procedure recovers, the second what the detection step recovers, and the difference is the preparation. Establish recovery in each new solvent and matrix before a single-point result is trusted, and report it beside the result.",
            "Ultraviolet absorbance at 280 nm depends on tryptophan and tyrosine, so a peptide without aromatic residues has little signal there and must be measured at a lower wavelength or by another method. Colorimetric protein assays tolerate some buffers and not others, and many are incompatible with detergents and reducing agents. Nitrogen content needs a factor that fits the sequence rather than the generic 6.25. Chromatographic purity is not content unless the standard, the blank, the injection volume and the dilution chain are controlled. Mass spectrometry adds identity and a sequence-dependent response. State the method, the standard, the blank and the recovery with every number.",
        ], None),
        ("Worked matrix: archetype to starting condition", [
            "The matrix below is a set of starting hypotheses, not validated recipes, and no cell is a measured solubility. Each row names the sequence property that drives the choice, a first attempt, the failure mode to expect and the first check to run. Read across a row, change one variable at a time, and record what happened at the working concentration rather than at a convenient one.",
        ], """<table class="data-table">
<thead>
<tr><th>Archetype</th> <th>Signal</th> <th>First attempt</th> <th>Risk</th> <th>Check</th></tr>
</thead>
<tbody>
<tr><td>Acidic-rich</td> <td>Many Asp, Glu</td> <td>Water, then pH 6 to 7</td> <td>Charge near pI</td> <td>Clarity</td></tr>
<tr><td>Basic-rich</td> <td>Many Arg, Lys</td> <td>Volatile buffer pH 4 to 5</td> <td>Glass adsorption</td> <td>Recovery</td></tr>
<tr><td>Hydrophobic</td> <td>Apolar runs</td> <td>10 to 30 percent acetonitrile</td> <td>Dilution haze</td> <td>Haze</td></tr>
<tr><td>Cysteine</td> <td>Free thiol</td> <td>Degassed buffer pH 3 to 5</td> <td>Oxidation</td> <td>Profile</td></tr>
<tr><td>Metal-binding</td> <td>His, Cys</td> <td>Metal-free buffer pH 5 to 6</td> <td>Metal oxidation</td> <td>Spectrum</td></tr>
<tr><td>Short, hydrophilic</td> <td>Few hydrophobic</td> <td>Water or buffer</td> <td>Adsorption</td> <td>Transfer loss</td></tr>
<tr><td>Aromatic</td> <td>Trp or Tyr</td> <td>Buffer at method pH</td> <td>Photodegradation</td> <td>Dark control</td></tr>
</tbody>
</table>"""),
        ("A worked example and the record", [
            "A hypothetical basic, cysteine-containing dodecapeptide at 2 milligrams per millilitre shows the logic. The sequence predicts a positive net charge at pH 7.4, so the first attempt is water with the pH measured, then a volatile buffer near pH 5 to hold the charge away from the isoelectric point; if the solution stays hazy, 5 to 10 percent acetonitrile is added slowly; the preparation is filtered through a low-binding membrane and assayed against a standard with a spike. Those numbers are conditions to test, not measurements.",
            "The record is what makes the preparation reproducible. It should carry the lot, the mass, the purity and net content used, the solvent composition and the volume added, the pH, the temperature, the mixing method and the time, the filter, the final concentration, the appearance, and the assay with its recovery. Write the conditions that were used, not the ones intended. If dissolution was incomplete, say so; a nominal concentration from a cloudy solution is not a result.",
            "The boundary of this note is general laboratory guidance. Nothing here is a product-specific protocol, a stability claim or a statement about a biological effect, and the catalogue materials are supplied for research use. The unit-level answer comes from the product documentation and a trial on the actual lot.",
        ], None),
    ],
}
