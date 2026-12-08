# -*- coding: utf-8 -*-
"""B7 extension: ghk-cu-cosmetic-formulation.

The base article lives in notes_extra.py (EXTRA_NOTES). These sections add the
chemistry the base note only names: copper coordination across pH, the origin of
the blue colour, chelators and reducing agents, the preservative/pH conflict,
and container, light and headspace effects. The base note is not marked
"rich", so paragraph strings are escaped by the renderer; keep them plain text.

No measurements from any lot are reported here, and nothing here is an efficacy
or finished-formulation claim.

Wiring (do not modify the base files from this module):

    from notes_b7_ghk_a import EXTRA as B7_GHK_A_EXTRA
    for _slug, _sections in B7_GHK_A_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "ghk-cu-cosmetic-formulation": [
        ("Copper coordination and pH", [
            "GHK is a tripeptide, Gly-His-Lys, and its copper complex is held by four nitrogen donors: the N-terminal amine, the imidazole ring of histidine and the amide nitrogens of the two peptide bonds. The geometry is approximately square planar, and the complex closes only after those amide protons are lost. Binding is therefore conditional on pH rather than a fixed property of the molecule. The histidine imidazole titrates near pH 6, the N-terminus near pH 8 and the lysine side chain near pH 10.5, so the fraction of peptide able to hold copper changes steadily across the range a cosmetic base is likely to occupy.",
            "Below about pH 5 the imidazole and the amide nitrogens are largely protonated, the tetradentate complex cannot close, and the blue fades as copper separates from the peptide. Near neutral the complex is favoured, but the same range accelerates copper-catalysed oxidation and leaves little headroom for an acidic preservative. Above about pH 8, copper hydroxides become insoluble and the risk of precipitation or surface deposition rises. The buffer matters as much as the pH value: phosphate can precipitate copper, citrate competes for it, and some organic buffers bind trace metals themselves. There is no universal pH for a GHK-Cu base; there is a range to be found in the intended formula, confirmed by colour, copper balance and peptide assay.",
        ], """<table class="data-table">
<thead><tr><th>pH band</th><th>Copper species</th><th>Formulation reading</th></tr></thead>
<tbody>
<tr><td>Below 5</td><td>Free Cu(II); apo-peptide</td><td>Blue fades; complex dissociates</td></tr>
<tr><td>5–7</td><td>Tetradentate complex favoured</td><td>Range to evaluate first</td></tr>
<tr><td>Above 8</td><td>Hydroxide species; precipitate</td><td>Cloudiness; surface deposition</td></tr>
</tbody></table>"""),
        ("Colour chemistry", [
            "Copper(II) is d9, one hole in the d subshell. The ligand field splits the d orbitals, and absorption of red and orange light leaves the transmitted blue. In the GHK complex the band sits near 600 nm. The transition is Laporte-forbidden, so the molar absorptivity is modest, on the order of tens to low hundreds per molar centimetre, and the depth of colour depends on concentration and path length as much as on the amount of complex present.",
            "The band position reports the coordination environment, not purity or potency. High chloride shifts the complex towards green; a competing chelator can strip the metal and leave a pale solution; reduction to copper(I), which is d10 and has no d-d transition, removes the blue while the copper remains in the vessel. Conversely, a deeply coloured lot may contain less peptide than a pale one if the base contributes its own colour. Extracts, vitamins, dyes and turbidity all interfere with a visual or spectrophotometric reading, so colour is best measured against a placebo of the same base and compared over time rather than against an absolute expectation. For an emulsion, a cleared diluted phase or a reflectance reading is more informative than a direct absorbance, because droplet scattering swamps the copper band.",
        ], None),
        ("Chelators and reducing agents", [
            "Chelators are added to cosmetics to sequester trace iron and copper that would otherwise catalyse oxidation, and the instinct is to carry that habit into a copper-peptide formula. The same equilibrium that captures a trace contaminant will also compete for the copper that is the ingredient. EDTA, DTPA and the phosphonates bind copper(II) strongly; citrate and gluconate bind it weakly but are present at higher concentrations. At low levels a chelator can protect the base; at higher levels it can strip the peptide, shift the colour and leave an apo-peptide whose behaviour in the formula has not been tested. The distinction is dose and intent: a trace-metal sequestrant is present to hold contaminants, while the same molecule at a higher level changes the speciation of the active.",
            "Reducing agents are a sharper problem. Ascorbic acid, thiols such as glutathione or cysteine, and sulfite or metabisulfite all reduce copper(II) to copper(I). The blue disappears, and the copper(I) that remains can react with dissolved oxygen or peroxide to generate radicals that attack the peptide, the preservative and the oil phase. Ascorbate also browns as it oxidises, so a colour change may be the antioxidant rather than the peptide. An antioxidant belongs in the formula only after it has been shown to protect the peptide at the concentration used, not because antioxidant is a default label.",
        ], None),
        ("Preservatives and the pH conflict", [
            "Preservative choice is constrained by the same pH that governs the complex. Benzoic acid, sorbic acid and levulinic acid act through the undissociated form and lose activity as the pH rises above their pKa values, near 4.2, 4.8 and 4.7 respectively, which pushes an effective organic-acid system towards pH 5 or below, where the copper complex is weakest. Phenoxyethanol, benzyl alcohol, ethylhexylglycerin and the parabens are less pH-dependent, but each has its own partition behaviour and its own compatibility questions.",
            "The evidence for a preservative system is a challenge test on the finished base, not an inference from another product. In an emulsion the preservative partitions between water and oil, so the concentration available in the aqueous phase is lower than the label figure; in a gel or serum the same system may behave differently again. Packaging matters: preservatives adsorb to some plastics, and a pump or airless pack changes both the dose and the exposure. A system validated for a non-copper peptide is a starting point for testing, not a result.",
        ], None),
        ("Container, light and headspace", [
            "Light exposure is a dose, and the relevant standard for a cosmetic study is the ICH Q1B option: 1.2 million lux hours of visible light with at least 200 W·h/m² of near ultraviolet. Ultraviolet drives photo-oxidation of histidine and of any aromatic residue, and copper can take part in photoreduction, so an unprotected aqueous formula is a poor test of the molecule's own stability. Amber glass attenuates short wavelengths without blocking all visible light; an opaque tube, an airless pack or a secondary carton does more. The control sample must be protected in the same way, or the comparison measures the packaging rather than the formula.",
            "Oxygen enters through the headspace and through permeable plastics. Polypropylene and polyethylene pass oxygen slowly but steadily, and a pump that foams the product increases the interfacial area. A nitrogen blanket at fill slows the initial reaction; it does not stop oxygen ingress through the wall. The container surface is also a reactant: peptides adsorb to glass and to some plastics, especially at low concentration, and soda-lime glass can release alkali and trace metals that change both pH and colour. Silicone oil in a syringe, adhesive on a label and the dye in a carton are all potential sources of a finding that has nothing to do with the peptide.",
        ], None),
        ("Stability testing and the formulation record", [
            "A useful stability program for a GHK-Cu base measures the things that can move independently: appearance and colour, pH, peptide content by a validated HPLC method, copper by ICP-MS or atomic absorption, preservative content, and microbial challenge at the outset. Colour is read as absorbance at the complex band or as CIELAB values against a placebo, with the same path length and the same instrument. Timepoints at 25 and 40 °C, a freeze-thaw cycle and a light-exposed arm cover the common failure modes; the placebo arm separates base degradation from peptide change.",
            "The record should name the base, the pH and buffer, the chelator and antioxidant at their concentrations, the preservative system and the container, because each of those can change the result. A colour shift alone does not establish its cause, and a stable colour does not establish that the peptide is intact; the two statements need separate evidence. The catalogue supplies a research material, not a finished formulation, and nothing in a formulation study is a claim about what the ingredient does in use. What the work can support is a documented, reproducible answer to a specific compatibility question.",
        ], None),
    ],
}
