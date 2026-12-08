# -*- coding: utf-8 -*-
"""B6 extension: peptide-appearance-color.

The base article lives in notes_extra.py (EXTRA_NOTES, merged into NOTES), not
in BATCH1 or BATCH2, so this module is kept separate and that file is not
modified. The base note is short: it states that appearance is a descriptor and
not a purity grade, gives the copper-peptide example, and asks for a defined
range in the specification. These sections add the technical basis the base only
names: what an observation can and cannot support, the ligand-field chemistry of
copper-peptide colour, non-peptide sources of colour, oxidation and the fact
that most degradation is colourless, light/pH/temperature effects, controlled
visual inspection, colour standards and instrumental measurement, cake defects,
photographic documentation, acceptance criteria, a worked comparison and the
false-positive problem.

The base note does not set "rich": True, so paragraph strings are escaped by the
renderer. Keep them plain text; the only markup in this module is inside the
optional table strings.

The worked example in the final sections is explicitly hypothetical. The
numbers are arithmetic placeholders chosen to make the calculation visible.
They are not measurements from any lot and must not be quoted as results.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, not in
BATCH1 or BATCH2):

    from notes_b6_color_extra import EXTRA as B6_COLOR_EXTRA
    _EXTRA_NOTE_INDEX = {n["slug"]: n for n in EXTRA_NOTES}
    for _slug, _sections in B6_COLOR_EXTRA.items():
        _EXTRA_NOTE_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "peptide-appearance-color": [
        ("What appearance can and cannot establish", [
            "Appearance is the set of descriptors an observer records without dissolving the sample: colour, form, homogeneity and the physical state of the cake. In a specification it is a release attribute only when the viewing conditions, comparator and range are defined. It is not an assay. A white powder can be 95% peptide or 70% once water and counter-ion are counted, and a correctly blue copper complex can still fail an identity check by mass spectrometry. The observation is a screening signal, and its worth lies in the question it prompts.",
            "What appearance can support is narrow but real: a gross identity mismatch, such as a copper peptide that is not blue; a container fault, such as a cracked vial or a displaced stopper; a lyophilization failure, such as meltback or a shrunken cake; and visible foreign matter, such as fibres, glass lamellae or dark particulates. What it cannot support is equally definite: purity, peptide content, counter-ion identity, residual solvents, sterility, endotoxin, or the absence of colourless degradation such as deamidation, isomerisation, methionine oxidation or disulfide scrambling. Those attributes are measured, not seen.",
        ], None),
        ("Copper peptide colour chemistry", [
            "Copper(II) has a d9 configuration, one hole in the d subshell. The ligand field of a peptide complex splits the five d orbitals, and the hole moving between them absorbs red and orange light, leaving the transmitted or reflected light blue. The transition is Laporte-forbidden, so the molar absorptivity is modest, tens to low hundreds per molar centimetre rather than the tens of thousands of a dye. Colour intensity therefore depends on concentration and path length as much as on the complex: a dilute solution can look faintly blue and the same material at ten times the concentration looks deep blue.",
            "In GHK the copper is held by the N-terminal amine, the histidine imidazole and deprotonated amide nitrogens, in a roughly square-planar geometry with a broad absorption maximum near 600 nm. Change the ligands and the band moves: high chloride shifts the complex towards green, a competing chelator can strip the metal or leave a mixed species, and reduction to copper(I), which is d10 and has no d-d transition, removes the blue without removing the copper. A bleached copper peptide can still contain its metal by elemental analysis, and a deep blue lot can contain less peptide than a pale one. Colour tracks the coordination environment, not the copper content.",
        ], None),
        ("Non-peptide colour sources", [
            "The amide backbone absorbs in the far ultraviolet and has no chromophore in the visible region. Every visible colour in a peptide sample therefore comes from something else: an aromatic side chain and its oxidation products, a metal centre, a counter-ion or residual reagent, the container, or contamination. Tryptophan absorbs at 280 nm and photo-oxidises to yellow products; tyrosine and phenylalanine absorb weakly; cystine contributes a weak band near 250 nm. None of the canonical amino acids is blue. A blue peptide is blue because of a metal, and any other colour deserves the same question: which species is responsible?",
            "Counter-ions are usually colourless, but the reagents that accompany them are not always. Residual iron at the low parts-per-million level gives a yellow-brown cast, copper contamination tints a nominally copper-free material blue-green, ion-exchange residues can carry coloured impurities, and some excipients, including reducing sugars and certain antioxidants, brown on storage. A yellow tint that appears only at the glass wall, or only where the label adhesive touches the vial, belongs to the container. A colour that disappears on dissolution is a surface or solid-state effect; one that intensifies on dissolution points to a soluble chromophore.",
        ], None),
        ("Oxidation: the visible minority", [
            "The residues that oxidise in a peptide are few and well known. Methionine becomes methionine sulfoxide and then sulfone, both colourless. Cysteine oxidises to cystine and to higher disulfides, colourless. Histidine forms 2-oxo-histidine, colourless. Tryptophan is the exception: photo-oxidation and metal-catalysed oxidation produce N-formylkynurenine, kynurenine and ring-opened products that absorb in the visible region and can turn a cake yellow or brown. Tyrosine coupling gives dityrosine, which is fluorescent and only faintly coloured.",
            "The mechanisms predict where the colour appears. Photolysis proceeds through radicals; Fenton chemistry needs a redox-active metal and a peroxide; thiol autoxidation is fastest at neutral to alkaline pH, where thiolate is present; and residual peroxides in excipients or packaging feed all three. Because oxygen and light reach the cake surface first, oxidation is often heterogeneous: a yellow layer over a white interior, or a gradient down the vial wall. The practical consequence is sensitivity. An assay can quantify an oxidised species at 0.1% that produces no visible colour, while a visible colour may need several percent conversion, so appearance is a late indicator that under-reports the colourless pathways.",
        ], None),
        ("Light, pH and temperature", [
            "Light exposure is a dose, not a state: the effect scales with irradiance multiplied by time. The ultraviolet band near 280 nm is the most damaging to tryptophan and tyrosine, but visible light also drives photo-oxidation when a sensitiser such as riboflavin or a porphyrin is present. Amber glass attenuates short wavelengths and some blue light, so it slows the reaction rather than stopping it; a carton does more. The standard photostability exposure is 1.2 million lux hours of visible light with at least 200 W·h/m² of near-ultraviolet, and an unexposed sample cannot be assumed to behave like an exposed one.",
            "pH changes the charge of the ionisable side chains and the metal speciation at the same time. Histidine titrates near pH 6, the N-terminus near 8, cysteine near 8.3 and tyrosine near 10, so a shift of one unit can change both the peptide conformation and its affinity for copper. Freeze-drying can move pH without adding acid or base: when a phosphate buffer crystallises during freezing, the remaining liquid becomes acidic, sometimes by two or three units, so a formulation neutral before freezing may be far from neutral while it dries. Alkaline conditions accelerate thiol oxidation and browning; near-neutral conditions keep copper soluble and redox-active.",
        ], None),
        ("Controlled visual inspection", [
            "Two observers looking at the same vial will disagree unless the conditions are fixed. Illuminance, spectrum, background, distance, angle, vial type and fill depth all change what is seen, and the eye adapts to all of them. Particulate inspection in pharmacopoeial practice specifies 2,000 to 3,750 lux at the inspection point and matte black and white backgrounds, because contrast decides whether a defect is seen at all. Powder colour has no equivalent compendial method, but the logic transfers: a white powder on a white tray is nearly invisible, and on black the same powder shows dark specks and a yellow cast.",
            "A workable station uses a light booth with a D65 or D50 source and a high colour-rendering index, a grey surround and no window daylight, which changes through the day and between seasons. The vial is held at a fixed distance, rotated through a full turn, and compared with a retained reference of the same product in the same vial type; a clear and an amber vial of the same lot can look like different products. Illuminance should be measured and logged, lamps replaced on schedule, and observers checked for normal colour vision, because about one man in twelve has a red-green deficiency.",
        ], """<table class="data-table">
<thead><tr><th>Condition</th><th>Setting</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Illuminance</td><td>2,000–3,750 lux</td><td>Contrast</td></tr>
<tr><td>Light quality</td><td>D65 or D50, high CRI</td><td>Colour</td></tr>
<tr><td>Background</td><td>Matte white and black</td><td>Tint vs particles</td></tr>
<tr><td>Presentation</td><td>Same vial type, rotated</td><td>Path length and tint</td></tr>
</tbody></table>"""),
        ("Colour standards and measurement", [
            "For clear liquids, compendial colour is still judged against reference solutions under diffuse daylight in matched path lengths, and reported as a category rather than a number. Industrial scales do the same job with different anchors: APHA or Hazen for water-white liquids, Gardner for resins and darker oils, Lovibond for transmitted colour. All are comparator-based, all depend on the light source and the observer, and all are ordinal. They are useful in a specification and weak for a trend, because the steps are coarse and uneven.",
            "For solids, use tristimulus colorimetry. The sample is illuminated, the reflected light is weighted by the CIE standard observer functions, and the result is expressed as L*, a* and b*: lightness from 0 to 100, red-green, and yellow-blue. The total difference is ΔE*ab, the Euclidean distance in that space, while ΔE00 weights lightness, chroma and hue. Near-white powders are better described by a whiteness or yellowness index, because a small b* shift is visually meaningful at the top of the lightness range. Geometry matters: a 45/0 instrument excludes the specular reflection and reads body colour, an integrating sphere reads total reflectance and is more forgiving of texture, and fill depth, compaction and particle size all move L* independently of chemistry. Calibration against white and black tiles and a repeatability check complete the loop.",
        ], None),
        ("Cake defects", [
            "A lyophilized cake is a porous matrix of solute left when ice sublimes, and its shape records the thermal history. Collapse or meltback appears as a shrunken, glossy or dense cake, often with a clear ring at the wall, and it results from a shelf temperature above the collapse temperature during primary drying, or from a frozen matrix that was not fully annealed. The cake may still contain the right mass of peptide, but it usually retains more water, reconstitutes more slowly, and can hold aggregates that a properly dried lot does not.",
            "Other defects carry different signatures. A skin forms when the surface dries faster than the interior, trapping solvent under a case-hardened layer. Cracking and chipping follow from a brittle cake, an oversized fill or rough handling, and generate particles that later appear as foreign matter. A ring without a cake points to foaming during filling or a meltback that ran down the wall. Blowout, where part of the cake is ejected, usually follows incomplete drying and fast vacuum release. Haze on the wall is sublimed solute, not contamination; flakes may be glass lamellae. Separate the finding from the disposition: a defect is evidence that the process left its validated envelope, and the analytical results then decide release. Record the class and extent in words a second person can check, for example a cake shrunk to 80% of fill height with no meltback or wall ring; link the photograph to the cycle data.",
        ], """<table class="data-table">
<thead><tr><th>Defect</th><th>Appearance</th><th>Usual cause</th></tr></thead>
<tbody>
<tr><td>Meltback</td><td>Shrunken, glossy cake</td><td>Shelf above Tc</td></tr>
<tr><td>Crust</td><td>Dense or glossy top</td><td>Fast surface drying</td></tr>
<tr><td>Wall ring</td><td>Product above fill line</td><td>Foaming or meltback</td></tr>
<tr><td>Blowout</td><td>Cake displaced</td><td>Incomplete drying</td></tr>
</tbody></table>"""),
        ("Photographic documentation", [
            "A photograph is a measurement only if the capture is controlled. Fix the camera position, focal length and distance; use a D65 continuous source rather than flash, or diffuse it and keep it identical between sessions; include a colour target and a scale in the frame; set white balance from a grey card and lock it; and shoot raw so the tone curve is not baked in. Cross-polarisation removes the specular highlight from the glass and reveals the cake surface underneath. The label, lot number and fill line should be in frame, and the log should carry the date, product, lot and observer.",
            "The limits are worth stating because a photograph is often treated as proof. Cameras apply tone curves, sharpen edges and map colours into a gamut; a saturated blue can shift measurably in a JPEG before anyone looks at it. Displays are uncalibrated, so one file looks different on two desks, and without the target in frame two photographs cannot be compared across sites or times. A photograph supplements the instrument reading and the retained sample; it replaces neither, and it cannot establish a difference the method did not define.",
        ], None),
        ("Acceptance criteria and trend", [
            "A defensible appearance specification has four parts: a controlled vocabulary, a method, an acceptance range and a disposition rule. The vocabulary should use words with a comparator behind them, such as white to off-white with no visible foreign matter and an intact cake, rather than slightly yellow, which means nothing without a reference. The method names the light source, the background, the vial type and whether the judgment is visual or instrumental. The range is categorical or numeric, and the disposition rule says what happens at the boundary and who decides.",
            "Numeric limits should come from the product's own history, not from a generic table. A b* limit of 8 is meaningless if qualified lots sit between 2 and 3, because a rise to 6 is a large change that still passes; an alert at the historical mean plus three standard deviations, and an action limit where the change has been shown to matter, will catch that shift. Distinguish out-of-specification from out-of-trend: the first is a release decision, the second an investigation trigger. For visual defects, sample size and acceptance number belong in the method, and critical defects such as glass lamellae are not sampled at all.",
        ], None),
        ("Worked lot comparison", [
            "The numbers below are invented to make the arithmetic visible; they are not measurements from any lot. Two vials of the same copper peptide, same fill, read on the same day on one instrument with one cell, D65 and a 10° observer. Lot A reads L* 94.2, a* -0.6 and b* 2.4; lot B reads 91.8, 0.4 and 6.6. The differences are -2.4, +1.0 and +4.2, so ΔE*ab is the square root of 5.76 + 1.00 + 17.64, which is 4.94. A difference near 5 is usually visible side by side; one below about 1 is not reliably visible.",
            "Read the direction before the size. Lot B is darker, yellower and slightly redder. More copper in the complex would deepen the blue, lowering b* and usually L*, so the direction is wrong for a copper increase and fits yellowing or moisture better. Suppose the same hypothetical records show water at 2.6% for A and 4.9% for B, with purity at 98.4% and 98.2% and no new impurity above the reporting limit. Appearance and water move together, purity does not, and the sensible next step is to inspect the cake, recheck water in duplicate, look for a +16 Da species by mass spectrometry, and hold both lots pending the investigation rather than rejecting B on colour.",
        ], """<table class="data-table">
<thead><tr><th>Attribute</th><th>Lot A</th><th>Lot B</th><th>Reading</th></tr></thead>
<tbody>
<tr><td>L*</td><td>94.2</td><td>91.8</td><td>Darker</td></tr>
<tr><td>b*</td><td>2.4</td><td>6.6</td><td>Yellower</td></tr>
<tr><td>ΔE*ab</td><td>—</td><td>4.9</td><td>Visible</td></tr>
<tr><td>Water</td><td>2.6%</td><td>4.9%</td><td>Higher</td></tr>
</tbody></table>"""),
        ("False positives and false negatives", [
            "A colour difference can be real and still say nothing about the product. Vial tint, fill depth, particle size and compaction all change the reading: a shallow cake passes more light and looks paler, and a micronised powder scatters more and looks whiter. Condensation on a cold vial, adhesive on the label, a coloured carton and an uncalibrated camera add their own cast. Observers differ too, and metamerism can make two samples match under one lamp and differ under another. Any of these produces a finding that a second measurement will not reproduce.",
            "The opposite error is more dangerous. A white, uniform cake can carry deamidated, isomerised, oxidised or scrambled material that no observer can see, a sub-potency fill, residual solvent, or a contamination that only microbiology will find. White powder describes the absence of a chromophore, not the presence of purity, and a supplier who offers it as a quality statement has offered a descriptor in place of a result. The correct use of appearance is as a trigger: it opens a specific question, and the question is answered by the method that can measure the species involved.",
        ], None),
        ("What to ask in the batch record", [
            "Ask for the appearance descriptor as it was recorded, the method behind it, and the reference lot used for comparison. If the result is numeric, ask for the instrument, geometry, illuminant and observer. Ask for photographs with a target in frame, the water content, a description of the cake, and the trend across recent lots. For a copper peptide, ask separately whether copper content is measured and by which method, because colour does not establish stoichiometry. For any peptide, ask what the appearance specification is meant to catch and what it explicitly does not cover. The answer is a fair test of the specification. None of this is a release specification for a product: the lot COA and the agreed specification govern.",
        ], None),
    ],
}
