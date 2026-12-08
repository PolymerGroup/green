# -*- coding: utf-8 -*-
"""B8 extension: cosmetic-peptide-stability.

The base article lives in notes_extra.py (EXTRA_NOTES) and is deliberately
short: pH, preservatives, packaging and a one-line testing rule. These
sections supply the formulation science behind that skeleton, in the order a
formulator meets it: what stability measures, the pH and water chemistry that
breaks peptide bonds and side chains, oxidation and light, temperature and the
emulsion, preservative partitioning, metal and chelator balance, interfacial
loss, the pack, ingredient compatibility, protocol design, analytical methods,
trend and mass-balance reading, out-of-specification work, scale-up and the
record. The analytical section carries the mass-balance check because it is a
property of the assay, not a separate topic.

The base note is not marked "rich", so paragraph strings are escaped by the
renderer; keep them plain text. Tables are raw HTML and follow the site's
data-table markup.

No measurements from any lot are reported here. Numbers that appear are
public standards (ICH storage and photostability conditions) or chemical
constants (pKa values, mass shifts), not results from a study. Nothing here is
an efficacy claim or a finished-formulation stability claim.

Wiring (do not modify the base files from this module):

    from notes_b8_stability_extra import EXTRA as B8_STABILITY_EXTRA
    for _slug, _sections in B8_STABILITY_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "cosmetic-peptide-stability": [
        ("What stability measures", [
            "Stability is several properties measured together. A formula can fail chemically, with the peptide hydrolysed, oxidised or deamidated; physically, through a colour shift, a pH drift, a viscosity change or a separated emulsion; microbiologically, when the preservative stops controlling growth; and in the pack, when a closure leaks or a pump doses unevenly. A study that records only appearance answers one of those questions.",
            "The commercial distinction is between bulk material and finished formula. A supplier specification describes the material at release: identity, purity, water content, counter-ion, appearance and fill. It cannot describe what happens after the material is dissolved at a chosen pH, dispersed in an emulsion, preserved and filled into a tube. Those effects belong to the formulator, and they are measured, not inferred from a certificate.",
        ], """<table class="data-table">
<thead><tr><th>Attribute</th><th>Method</th><th>What a change indicates</th></tr></thead>
<tbody>
<tr><td>Peptide content</td><td>HPLC, external standard</td><td>Loss of active or loss to pack</td></tr>
<tr><td>Purity profile</td><td>HPLC, area normalisation</td><td>New degradant peaks</td></tr>
<tr><td>Colour</td><td>Visual, CIELAB, absorbance</td><td>Oxidation, metal change, dye fade</td></tr>
<tr><td>pH</td><td>Calibrated meter</td><td>Hydrolysis, drift, actives</td></tr>
<tr><td>Viscosity</td><td>Rotational rheometer</td><td>Polymer or emulsion change</td></tr>
<tr><td>Preservation</td><td>Challenge test, assay</td><td>Loss of protection</td></tr>
<tr><td>Phase</td><td>Visual, droplet size</td><td>Creaming, coalescence, inversion</td></tr>
</tbody></table>"""),

        ("pH, charge and hydrolysis", [
            "The peptide bond is hydrolysed by acid and by base, and the rate passes through a minimum that depends on the sequence rather than on a universal value. Bonds next to aspartic acid, and especially Asp-Pro, are unusually acid-labile, while asparagine and glutamine side chains are lost faster as pH rises. A formulator needs a pH window with a measured justification, not a target value copied from a supplier note, and it should be narrow enough to survive pH drift.",
            "pH also sets charge, and charge governs solubility, adsorption to surfaces, and interaction with anionic polymers and surfactants. Raising or lowering pH to force a peptide into solution can succeed visually while moving the molecule into a regime where hydrolysis or deamidation is faster; the solution is then clear and less stable. Because pH drifts through alkaline release from glass, acidic actives, dissolved carbon dioxide and preservative hydrolysis, it belongs at every timepoint.",
        ], None),

        ("Deamidation and terminal conversion", [
            "Asparagine deamidation proceeds through a cyclic succinimide intermediate and is base-catalysed, so it accelerates as pH and temperature rise. The products are aspartate and isoaspartate, which differ in the backbone, not in mass. Glutamine reacts more slowly by the same route. Because the mass change is under one dalton, an identity test by mass spectrometry still passes, and because isoaspartate and aspartate can co-elute, a chromatogram can look unchanged while the peptide has altered.",
            "Terminal residues add two routes. An N-terminal glutamine cyclises to pyroglutamate, a reaction favoured by acid and heat, which removes the free amine and changes the charge profile; a C-terminal amide can hydrolyse to the free acid. Neither is visible as a colour change, and neither is caught by a release specification written only for identity and purity. A stability-indicating method has to resolve these species, which is why forced degradation comes before the timepoint study.",
        ], None),

        ("Oxidation", [
            "Methionine, cysteine, histidine, tryptophan and tyrosine are the residues most often oxidised. Methionine forms a sulfoxide and then a sulfone; cysteine forms disulfides, sulfenic and sulfonic acids; histidine and tryptophan give ring-oxidised products; tyrosine can cross-link to dityrosine. The changes are small in mass, multiple in number and often invisible, so oxidation is found by chromatography or mass spectrometry rather than by looking at the sample.",
            "The oxidant is rarely added on purpose. Dissolved oxygen and headspace air are the obvious sources, but peroxide impurities in ethoxylated surfactants and polyethylene glycols, trace iron and copper from water or equipment, and light-driven singlet oxygen all contribute, and heat increases every rate. A formula that is chemically clean but filled with a large headspace into a permeable tube is exposed continuously, and the exposure continues after the pack is opened.",
            "Control is a hierarchy rather than an ingredient. Remove the metal with a chelator, reduce the oxygen with a nitrogen blanket and a low-permeability pack, then choose an antioxidant for the phase where oxidation occurs. Tocopherol and BHT suit an oil phase; ascorbate can reduce a metal and later act as a pro-oxidant; sulfite reacts with disulfides and aldehydes. Each choice needs a formula-specific test, because an antioxidant that protects one peptide can modify another.",
        ], None),

        ("Light and photo-oxidation", [
            "Photostability is a dose-response question, and the standard exposure is ICH Q1B: 1.2 million lux hours of visible light with at least 200 watt-hours per square metre of near ultraviolet. Tryptophan, tyrosine, histidine and phenylalanine absorb in the ultraviolet, and any dye, pigment or fragrance can absorb visible light and start a radical chain. In a copper peptide, light can also photoreduce the metal, which removes the colour while leaving the peptide intact.",
            "Protection is therefore a property of the pack. Amber glass attenuates short wavelengths but passes much of the visible range; an opaque tube, an airless container or a carton blocks more. The control sample has to be wrapped like the test sample, or the comparison measures the wrapping. A clear-glass arm is still useful, because it shows how large the effect would be if the pack changed, and ordinary laboratory lighting over months is a dose like any other.",
        ], None),

        ("Temperature, thermal history and the emulsion", [
            "Accelerated testing assumes that raising the temperature speeds up the same reaction without changing its mechanism. That assumption fails often in emulsions. At 40 °C a wax can melt, a lamellar gel can invert, droplets can cream and coalesce, and a polymer can hydrolyse; the formula then fails for reasons that would never occur at 25 °C. A programme runs long-term, intermediate and accelerated conditions and reads the accelerated arm as a screen.",
            "Thermal history starts in manufacturing. An emulsion is usually made near 70–80 °C, cooled, and only then receives heat-sensitive ingredients; a peptide added before cooling sees an exposure that one added at 35 °C does not. Freeze-thaw cycling tests the transport route rather than the shelf, typically three cycles between about −10 °C and room temperature, and a refrigerated sample can crystallise a surfactant or thickener in a way an ambient sample never does.",
        ], None),

        ("Preservative systems and the pH conflict", [
            "Organic acid preservatives work through the undissociated molecule, so their effectiveness collapses as pH rises past the pKa: benzoic acid near 4.2, sorbic acid near 4.8, levulinic acid near 4.6. A peptide that needs a higher pH for stability and an acid preservative that needs a lower one for activity are in direct conflict, and one requirement has to change. Phenoxyethanol, benzyl alcohol and the parabens are less pH-dependent, but they partition, adsorb and hydrolyse in their own ways.",
            "In an emulsion the concentration printed in the formula is not the concentration available in the water phase, because it also dissolves in the oil and in the emulsifier's micelles. Adsorption to plastic and elastomer removes more. The evidence for a system is a challenge test on the finished formula, at the beginning and end of its life, plus a preservative assay at each timepoint; a challenge test on a gel is a starting hypothesis for an emulsion, not a result.",
        ], None),

        ("Chelators, trace metals and antioxidants", [
            "Chelators are usually added to protect a formula from trace iron and copper that catalyse oxidation, and the habit is easy to carry into a copper peptide. The same equilibrium that holds a contaminant also competes for the copper that is the ingredient, so dose and intent decide whether the chelator protects or strips. EDTA also changes preservative efficacy, usually helpfully, and changes the availability of metals a pigment, a clay or a fragrance may bring in.",
            "Metal control begins upstream, with the water, raw materials, tank and pump. A stainless line, a pigmented package and a metal oxide sunscreen each contribute a different trace load, and a chelator is a downstream answer to an upstream problem. Antioxidants split into primary and secondary types: a hindered phenol scavenges radicals, a phosphite or thioester decomposes peroxides, and the pair works better than either alone when the oxidation pathway is known.",
        ], None),

        ("Emulsion partitioning and the interface", [
            "A peptide is not automatically water-phase material. A palmitoyl peptide is designed to sit in oil, and even a hydrophilic sequence with aromatic or charged residues adsorbs at the oil-water interface. The consequence is an apparent loss that is not a synthesis problem: the assay of the aqueous phase falls while the total in the vessel is unchanged. Assaying both phases after centrifugation or dialysis is the only way to tell partitioning from degradation.",
            "Charge adds a second mechanism. A cationic peptide and an anionic emulsifier, thickener or surfactant can form a coacervate that appears as haze, a viscosity drop or a grainy texture, and the peptide is then unavailable without having degraded. Nonionic emulsifiers reduce the risk but do not remove interfacial adsorption. Homogenisation increases the interfacial area, so a finer emulsion can also hold a larger fraction of peptide at the interface.",
        ], None),

        ("Container, closure and delivery", [
            "The container is part of the formulation. Glass is effectively impermeable to oxygen and moisture but can release alkali and trace metals from its surface; polypropylene and polyethylene are inert but pass oxygen slowly, and thin walls pass more. An airless pack reduces headspace and recontamination but adds an elastomer, a spring and a dip tube, each of which can adsorb peptide or release a leachable.",
            "Delivery behaviour belongs in the study as well. A pump that doses unevenly, a tube that retains product, an orifice that clogs with a polymer, or a closure that fails after repeated opening are stability findings even when the chemistry is perfect. Test the market pack, in the orientations it will travel and stand in, and include an in-use arm that simulates opening, dispensing and closing; a bulk sample in a glass jar represents none of that.",
        ], None),

        ("Compatibility with other ingredients", [
            "Most incompatibilities fall into a few classes: charge interaction with anionic polymers and surfactants, pH conflict with acids and with actives that need a different window, redox interaction with ascorbic acid or metal ions, and competition for water in a formula already close to its solubility limit. Niacinamide, retinol, salicylic acid, alpha hydroxy acids and vitamin C each bring one of those mechanisms rather than a unique one.",
            "Screening is usually a binary mixture at an exaggerated ratio and temperature, useful for ranking but not for release. A binary pass says the pair does not react at that ratio; the formula uses a different ratio, pH, water activity and order of addition. Confirm every promising pair in the real base, at the real concentration, in the real pack, and record the order of addition, because a peptide added to a warm emulsifier meets a different environment.",
        ], """<table class="data-table">
<thead><tr><th>Ingredient class</th><th>Mechanism</th><th>What to look for</th></tr></thead>
<tbody>
<tr><td>Anionic polymer</td><td>Charge complexation</td><td>Haze, viscosity loss</td></tr>
<tr><td>Anionic surfactant</td><td>Coacervation</td><td>Cloud, phase split</td></tr>
<tr><td>Alpha hydroxy acid</td><td>pH shift</td><td>Faster hydrolysis</td></tr>
<tr><td>Ascorbic acid</td><td>Redox cycling with metals</td><td>Colour, oxidation</td></tr>
<tr><td>Retinol</td><td>Oxidation, isomerisation</td><td>Yellowing, potency loss</td></tr>
<tr><td>Electrolyte</td><td>Screening of charge</td><td>Precipitation, gelling</td></tr>
<tr><td>Chelator</td><td>Competition for metals</td><td>Colour loss, peptide change</td></tr>
</tbody></table>"""),

        ("Designing the stability protocol", [
            "A protocol states the batches, conditions, timepoints, units per pull, orientation and methods before the first sample is placed. Two or three batches are usual, at least one at pilot or commercial scale, because a beaker batch has a different thermal and shear history. The container must be the market pack or a justified equivalent, since the pack is one of the variables under test.",
            "Conditions follow the intended market. A temperate market is served by 25 °C and 60% relative humidity long-term, with 40 °C and 75% accelerated; a hot, humid market needs 30 °C and 75% long-term. Timepoints of 0, 3, 6, 12, 24 and 36 months cover a typical claim, with 1, 2 and 3 months added on the accelerated arm. Bracketing and matrixing reduce the number of units without losing the comparison, provided the design is justified in advance.",
        ], """<table class="data-table">
<thead><tr><th>Condition</th><th>Purpose</th><th>Timepoints</th></tr></thead>
<tbody>
<tr><td>25 °C / 60% RH</td><td>Temperate long-term</td><td>0, 3, 6, 12, 24, 36 months</td></tr>
<tr><td>30 °C / 75% RH</td><td>Hot, humid long-term</td><td>0, 3, 6, 12, 24, 36 months</td></tr>
<tr><td>40 °C / 75% RH</td><td>Accelerated screen</td><td>0, 1, 2, 3, 6 months</td></tr>
<tr><td>5 °C</td><td>Refrigerated control</td><td>0, 6, 12 months</td></tr>
<tr><td>Freeze-thaw</td><td>Transport and handling</td><td>Three cycles</td></tr>
<tr><td>ICH Q1B light</td><td>Photostability</td><td>One exposure, dark control</td></tr>
</tbody></table>"""),

        ("Analytical methods and the stability-indicating assay", [
            "The central method is a chromatographic assay that separates the peptide from its degradants and from the excipients. A gradient reversed-phase method with detection at 214 nm sees the peptide backbone; 280 nm adds selectivity for aromatic residues; mass spectrometry confirms identity and assigns the small mass shifts of oxidation and deamidation. Area percentage describes the purity profile, while an external standard describes content; the two are not interchangeable.",
            "A method is stability-indicating only if it has been shown to resolve the products of forced degradation: acid, base, oxidation, heat and light, each in a separate stressed sample. If a degradant co-elutes with the main peak, the chromatogram reports a stable purity while the content falls, and the discrepancy surfaces only when a mass balance fails. Supporting methods cover pH, viscosity, colour, droplet size, water content, preservative assay and microbiological challenge.",
            "A fall in content without a rise in impurities points to adsorption, filtration or sampling rather than hydrolysis, and a container rinse shows whether the loss sits on the wall.",
        ], None),

        ("Out-of-specification and out-of-trend", [
            "An out-of-specification result, a value outside a limit, starts a phased investigation rather than a decision. The first phase is laboratory: standard preparation, instrument suitability, column performance, sample handling, dilution and calculation. Only when the laboratory is excluded does the investigation move to the formula, the process, the packaging and the sampling plan. Repeating the test until a passing result appears is not an investigation, and averaging a failing replicate with a passing one is testing into compliance.",
            "An out-of-trend result sits inside the limit but outside the expected pattern, and it is the earlier warning. Control charts, or a rule that any change larger than the method variability is investigated, catch a pH drift or a colour shift before it becomes a failure. Either route ends in a documented root cause, an impact assessment covering other batches and released stock, and a corrective action; a supplier certificate cannot substitute for that record.",
        ], None),

        ("Scale-up and process transfer", [
            "Scale changes the exposure. A larger batch is heated and cooled more slowly, mixed with a different energy input and held for longer before filling; a homogeniser adds shear and heat, and a transfer pump adds air. The peptide and the preservative are usually added after the emulsion has cooled, and pH is adjusted at a temperature at which the reading is meaningful. Bulk hold time before filling is a stability exposure and belongs in the protocol.",
            "Filling brings its own risks: oxygen pickup in an open bowl, foaming that traps air, adsorption to a filter membrane, and a fill weight that changes the headspace-to-product ratio. A first commercial batch should be compared with the pilot data at the same timepoints, and any change of scale, site or equipment should trigger a bridging study rather than an assumption. The questions are always the same: what changed, by how much, and which attribute would detect it?",
        ], None),

        ("Documentation and the closing rule", [
            "The record is what makes a stability programme usable. It should name the formula version, the batch, the container and closure, the protocol, the methods and their versions, the results table, the deviations and the reviewer. It should link each batch to the raw material lot and its certificate, and keep reserve samples under the same conditions for as long as the claim lasts.",
            "The boundary is worth restating. SR Biotek supplies a research material with a lot-specific certificate, and that document supports the identity, purity and handling of the bulk. It does not establish the stability of a finished cosmetic formula, and no certificate becomes a shelf life by argument. The formula's stability is demonstrated by a designed study on the formula in its pack, and the study is only as good as the methods that read it.",
        ], None),
    ],
}
