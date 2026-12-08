# -*- coding: utf-8 -*-
"""B7 extension (second part): ghk-cu-cosmetic-formulation.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here. The companion module
notes_b7_ghk_a.py already covers copper coordination across pH, the origin of
the blue colour, chelators and reducing agents, the preservative conflict and
container/light effects. This module adds the operational layer that sits on top
of that chemistry: an ingredient-class compatibility matrix, analytical recovery
from a finished base, the design of a stability protocol, qualitative formula
archetypes, scale-up behaviour, packaging and container closure, and the
boundary of what any of this can be claimed to show.

Nothing here reports a measurement from any lot. No figure is an analytical
result, a specification or a validated formulation, and no statement describes
an effect on skin or a finished-product performance claim. Numbers that do
appear are molecular weights, guideline conditions or explicitly hypothetical
arithmetic.

The base note is not marked "rich", so paragraph strings are escaped by the
renderer; keep them plain text.

Wiring (do not modify the base files from this module):

    from notes_b7_ghk_b import EXTRA as B7_GHK_B_EXTRA
    for _slug, _sections in B7_GHK_B_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "ghk-cu-cosmetic-formulation": [
        ("Compatibility by ingredient class", [
            "A compatibility matrix is a testing plan, not a list of permitted ingredients. The question for each ingredient class is whether it changes copper speciation, peptide charge or water activity, because those three shifts move colour, assay and preservative performance together. A material benign at one level can strip the metal at another, and the same material can be safe in a gel and disruptive in an emulsion. Every row below is a question to answer in the intended base, at the use level proposed, with one variable changed at a time.",
            "Anionic surfactants and carboxylated polymers carry charge that competes for the copper and pairs with the protonated lysine amine; carbomer is neutralised with hydroxide or an amine, which adds cations and lifts pH in the same step. Cationic polymers adsorb to both the peptide and the droplet interface. Nonionic emulsifiers are usually the least reactive choice, though ethoxylated grades can carry peroxide impurities that oxidise histidine. Avobenzone is itself a chelator, so a sunscreen base can pull copper away from the complex, and alpha-hydroxy acids push pH down towards dissociation. Glycols and sugars at high levels lower water activity and slow the same equilibrium from the other side.",
            "Read the matrix as a ranking of attention rather than of prohibition. A likely interaction still deserves a trial when the ingredient is needed, because the outcome depends on level, order of addition and the rest of the base.",
        ], """<table class="data-table">
<thead><tr><th>Ingredient class</th><th>Interaction</th><th>Measure</th></tr></thead>
<tbody>
<tr><td>Humectants, glycols</td><td>Lower water activity; weak binding</td><td>Colour, assay</td></tr>
<tr><td>Carbomer, neutralisers</td><td>Cations; pH rises</td><td>pH, viscosity</td></tr>
<tr><td>Anionic surfactants</td><td>Charge competition</td><td>Recovery, clarity</td></tr>
<tr><td>Nonionic emulsifiers</td><td>Peroxide impurities</td><td>Colour drift</td></tr>
<tr><td>UV filters</td><td>Chelation by avobenzone</td><td>Colour, assay</td></tr>
<tr><td>Acids, acid actives</td><td>pH falls; dissociation</td><td>pH, colour</td></tr>
<tr><td>Reducing antioxidants</td><td>Cu(II) to Cu(I)</td><td>Colour loss</td></tr>
</tbody></table>"""),
        ("Analytical recovery from a finished base", [
            "Detection and recovery are different questions. A method that finds the peptide in a standard can still lose it in an emulsion, where it adsorbs to droplet interfaces, partitions into the oil or co-elutes with an emulsifier. Recovery is established by spiking a placebo of the same base with a known amount of the same lot and carrying it through the whole procedure: extraction, dilution, centrifugation, injection. A spike that returns less than the standard has lost material to the method or the matrix, not to the batch. Report the recovery for each base tested, and use it either to correct the result or to choose a better extraction.",
            "Copper needs its own method: inductively coupled plasma mass spectrometry or atomic absorption after digestion, with an internal standard and a matrix-matched calibration. The copper-to-peptide ratio is then the cheapest consistency check available. In a one-to-one complex of GHK, molecular weight about 340 Da, with copper at 63.55, copper is roughly 15.7 percent of the complex by mass; a lot whose copper sits far below that figure has lost metal to the base or the container, and one far above it carries extra. That is arithmetic on stated molecular weights, not a measurement, and it assumes the complex is the only copper species present.",
        ], None),
        ("Designing the stability protocol", [
            "Set acceptance criteria before the first sample goes on test, and write them as change from the initial value rather than a number borrowed from another product. Run long-term storage at the intended condition, accelerated storage at elevated temperature with controlled humidity, a refrigerated arm, a freeze-thaw cycle and a light-exposed set with a dark control. Timepoints bracket the expected shelf life, and every point is read on the same instrument as the zero point.",
            "Attributes are appearance and instrumental colour, pH, viscosity where relevant, peptide content by a stability-indicating method, total copper, preservative content and microbial challenge at the start and end. A stability-indicating method resolves the main peak from its degradants; otherwise a falling assay cannot be told apart from a co-eluting fragment. Accelerated data indicates what may happen rather than establishing shelf life, so the long-term arm and the final pack in its real orientation both matter.",
        ], None),
        ("Qualitative formula archetypes", [
            "The three sketches below are structural, not tested recipes, and levels are omitted because they depend on the base. An aqueous gel is the simplest: water and a humectant, a gelling agent, a neutraliser, a preservative, and the peptide added after pH is set. The peptide goes in late and at the lowest shear that disperses it, with a colour and pH check immediately afterwards. Uneven colour at that point usually means undissolved powder or a pH still moving.",
            "An oil-in-water emulsion adds an oil phase, an emulsifier and often a thickener, and brings a partition problem: the preservative divides between water and oil while the peptide stays aqueous, where it can still meet copper-reactive impurities from the oil. Cool-down addition protects the peptide from heat. An anhydrous or low-water base cannot dissolve the complex at all, so the peptide is dispersed rather than dissolved and uneven colour is the predictable defect; such a base needs a glycol or a small aqueous phase to carry the copper evenly.",
            "Order of addition is part of the formula. Neutralising a carbomer after the peptide is present exposes the complex to a pH swing and to a local excess of base; adding the peptide before the preservative changes what the preservative meets. A scale-up that reorders the steps is a different formula, and the batch record should show the order as written.",
        ], None),
        ("Scale-up from bench to batch", [
            "Scale-up changes shear, temperature history and hold time, and each of those acts on this molecule. High-shear homogenisation foams the aqueous phase and presents a large air interface where oxidation is fastest, and a copper peptide adsorbs to stainless steel and to some gaskets. Add the peptide after the high-shear step, at the lowest speed that keeps the batch mixed, and do not hold it warm while the line catches up.",
            "In-process checks belong where the formula can change: pH after neutralisation, colour and pH after peptide addition, and an assay sample at the start and end of fill. Cleaning between products needs verification by analysis, because copper and peptide both carry over below the level a rinse reveals. Water quality, bioburden and the interval between making and filling complete the record; a formula stable in a beaker can fail in a tank that sat warm overnight.",
        ], None),
        ("Packaging and container closure", [
            "The container is part of the stability question. An airless pack limits headspace and re-exposure; a pump adds air on every stroke; a dropper opens the bulk to light and oxygen each time it is used. Amber glass attenuates short wavelengths, an opaque tube blocks them, and a secondary carton protects both. Plastics permeate oxygen slowly and can adsorb preservative and peptide, so one formula in two packs is two studies rather than one.",
            "Container closure testing is its own short program: store filled packs upright, inverted and shaken, check mass loss where it matters, inspect the closure for corrosion, and confirm that the label and print survive contact with the product. Extractables from a gasket or an inner coating can appear as a colour shift unrelated to the peptide, and a clear pack shows sediment that an opaque one would hide.",
        ], None),
        ("Claim boundaries", [
            "What such a program supports is narrow and useful: a specific base, a specific pack and documented conditions under which colour, pH, peptide content and copper stayed within pre-set limits. It does not support a claim about what the ingredient does on skin. Colour is not potency, a stable assay is not an efficacy result, and no formulation data replaces the studies a performance claim would require.",
            "The catalogue material is supplied for research and formulation work. Claims for a finished product belong to the brand owner and depend on jurisdiction, intended use and the evidence held. Statements about repair, regeneration or clinical improvement are not supported by anything in this note, and none is made. The defensible position is procedural: describe the test, report the result, keep the lot number beside it, and build any claim on evidence that was actually generated.",
        ], None),
    ],
}
