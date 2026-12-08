# -*- coding: utf-8 -*-
"""B6 extension: residual water in lyophilized peptides.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here.

The base note establishes that residual moisture affects stability and net mass
and that Karl Fischer titration is the usual measurement. These sections add the
method detail behind that statement: the chemistry and the two titration
variants, the difference between water and loss on drying, sample handling,
hygroscopicity, the freeze-dried cake and its glass transition, the conversion
from as-is content to net peptide, specification practice, stability, container
and desiccant choice, a worked mass balance and method transfer.

All numerical examples are explicitly hypothetical arithmetic. They are not
measurements from any lot and must not be quoted as analytical results.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, not in
BATCH1 or BATCH2):

    from notes_b6_water_extra import EXTRA as B6_WATER_EXTRA
    _EXTRA_NOTE_INDEX = {n["slug"]: n for n in EXTRA_NOTES}
    for _slug, _sections in B6_WATER_EXTRA.items():
        _EXTRA_NOTE_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "peptide-water-content": [
        ("What Karl Fischer measures, and what it does not", [
            "Karl Fischer titration measures water by a stoichiometric reaction with iodine in the presence of sulfur dioxide and a base, usually imidazole, in methanol. One mole of iodine is consumed per mole of water, and the endpoint is detected electrochemically when free iodine first persists. The result is a mass fraction of water in the sample as weighed: not a general measure of volatiles, not a proxy for purity, and not interchangeable with the appearance of the cake.",
            "The reaction is fast for free water but depends on the matrix. Water trapped inside a crystalline lattice or a dense cake can be released slowly, and the titration under-reads if the endpoint is taken too early. Conversely, iodine-consuming species give a positive bias: cysteine and other thiols reduce iodine directly, some sulfides and metal ions react, and aldehydes and ketones form acetals or ketals that consume or release water. USP <921> and Ph. Eur. 2.5.12 describe the technique rather than a universal limit, so a water value is interpretable only with the method, the sample mass and the endpoint criterion.",
        ], None),
        ("Coulometric and volumetric Karl Fischer", [
            "In volumetric Karl Fischer the titration vessel holds a methanol-based reagent with sulfur dioxide and a base, and the titrant supplies iodine at a known concentration. The titrant is standardised against a certified water standard, commonly sodium tartrate dihydrate at 15.66% water by theory, and the sample is added directly or dissolved in the vessel. Volumetric titration tolerates larger samples and is comfortable from a few tenths of a percent water upward.",
            "In coulometric Karl Fischer, iodine is generated electrochemically at the anode from iodide in the anolyte, and the amount follows Faraday's law: one mole of iodine needs two moles of electrons, so roughly 10.7 coulombs correspond to one milligram of water. The cell measures absolute water, typically from a few micrograms upward, which suits low-moisture powders and small fills. A diaphragm-free cell is simpler to maintain but more exposed to matrix effects; a cell with a diaphragm separates the catholyte and reduces side reactions at the counter electrode. Neither technique is ranked: the coulometric cell is easily overloaded by a large sample and has finite reagent capacity, while the volumetric method consumes titrant and depends on correct standardisation. Report the technique, reagent and standard with the result.",
        ], """<table class="data-table">
<thead><tr><th>Aspect</th><th>Volumetric</th><th>Coulometric</th></tr></thead>
<tbody>
<tr><td>Iodine source</td><td>Titrant of known concentration</td><td>Electrochemical generation at the anode</td></tr>
<tr><td>Calibration</td><td>Titrant standardised against a water standard</td><td>Charge measured; checked with a water standard</td></tr>
<tr><td>Water range, typical</td><td>Tenths of a percent upward</td><td>Tens of ppm to a few percent</td></tr>
<tr><td>Best fit</td><td>Higher moisture, larger masses</td><td>Low-moisture powder, small fills</td></tr>
</tbody></table>"""),
        ("Loss on drying measures more than water", [
            "Loss on drying is gravimetric: the sample is heated, sometimes under vacuum, for a defined time and the mass loss is reported as a percentage. It is simple and reagent-free, but not specific for water. Residual trifluoroacetic acid, acetonitrile, ethanol, methanol and acetic acid all contribute, and so does any decomposition that releases a volatile fragment. The result also depends on temperature, time, vacuum and sample geometry, so the method must travel with the number.",
            "For a peptide isolated as a trifluoroacetate salt, loss on drying can be substantially higher than the Karl Fischer water value, because trifluoroacetic acid is volatile and is driven off under the drying conditions. Comparing one supplier's loss-on-drying result with another supplier's Karl Fischer result compares two different quantities. Thermogravimetry resolves the loss into steps and shows where each occurs, but overlapping steps still limit interpretation. A defensible specification can carry both: water by Karl Fischer for the water value, and loss on drying as a process-control or residual-solvent screen, each with its own limit.",
        ], """<table class="data-table">
<thead><tr><th>Method</th><th>What it measures</th><th>Main limitation</th></tr></thead>
<tbody>
<tr><td>Karl Fischer, coulometric</td><td>Water by iodine stoichiometry</td><td>Small capacity; matrix interferences</td></tr>
<tr><td>Karl Fischer, volumetric</td><td>Water by iodine stoichiometry</td><td>Needs titrant standardisation</td></tr>
<tr><td>Loss on drying</td><td>All mass lost under the conditions</td><td>Not specific for water</td></tr>
<tr><td>Thermogravimetry</td><td>Mass loss versus temperature</td><td>Overlapping steps; still not specific</td></tr>
</tbody></table>"""),
        ("Sample handling from the vial to the titration cell", [
            "A hygroscopic powder picks up water as soon as the container is opened, so shorten the exposure rather than rely on speed alone. Let a sealed vial equilibrate to room temperature first, because a cold vial can condense ambient moisture on the powder and the inner surface. Open it in a dry box, glove bag or low-humidity enclosure where one is available, and close it again before weighing the next portion. Pre-dried utensils, a consistent balance and an antistatic device remove three common sources of scatter.",
            "For a solid that dissolves poorly or traps water in the cake, an oven transfer is often better: the sample is heated in a sealed oven and the released water is carried by dry gas into the cell. The temperature must be high enough to release the water and low enough not to decompose the peptide or drive off a hydrate the method intends to count. Record the sample mass, replicate number, oven temperature and gas flow, reagent lot, starting drift and endpoint criterion. A drifting cell consumes iodine continuously and inflates small results, while a spiked recovery on the actual matrix shows whether a low number means a dry sample or an incomplete extraction.",
        ], None),
        ("Hygroscopicity and the sorption isotherm", [
            "Hygroscopicity describes how readily a material takes up water from the air. For a lyophilized peptide the uptake is mostly surface adsorption and capillary condensation at low relative humidity, followed by absorption into the amorphous solid as humidity rises. The cake has a high specific surface area and a porous structure, so it presents far more surface to the air than a dense crystalline solid of the same mass. A cake that looks intact can gain water quickly at the surface while the interior stays drier.",
            "Dynamic vapour sorption measures equilibrium water content across a series of humidities and produces the sorption isotherm; its shape and the hysteresis between absorption and desorption show how much water is held at a given storage humidity and how loosely it is bound. Water content is therefore a state, not an intrinsic constant: the same lot equilibrated at two humidities gives two different Karl Fischer results. Trifluoroacetate salts are often strongly hygroscopic and some deliquesce at high humidity, so sampling, weighing and packaging belong at a controlled humidity, and a low release value does not guarantee a low value after repeated opening.",
        ], None),
        ("The cake, collapse and the glass transition", [
            "Freeze-drying removes water in three stages: freezing, primary drying by sublimation, and secondary drying by desorption. During primary drying the product temperature must stay below the collapse temperature of the formulation, or below the eutectic temperature for a crystalline system, otherwise the frozen structure loses its shape and the cake collapses or melts back. The glass transition of the maximally freeze-concentrated phase, Tg-prime, and the collapse temperature Tc define that primary drying window.",
            "Water is a plasticiser. Residual water lowers the glass transition of the dried amorphous cake, so a cake that is glassy when dry can become rubbery at the same storage temperature once it has absorbed water; a few percent can move the transition by tens of degrees depending on the formulation. Storage below the transition, with a margin, is the physical-stability argument for keeping residual water low, and it is why a stability programme that ignores water can misread a temperature effect as a chemical one. The target after secondary drying is product-specific: very dry cakes can be friable and electrostatic, and an elegant cake is not a water specification.",
        ], None),
        ("Water and the net peptide mass", [
            "Three different numbers are often confused. Area purity is the main peak as a percentage of integrated peak area. Peptide content is the mass of peptide per mass of sample, measured against a standard. Water content is the mass of water per mass of sample. Only peptide content multiplied by the fill mass gives the net peptide in the vial; water reduces that net mass in direct proportion and dilutes every concentration calculated from the fill.",
            "The conversions need their basis stated. Content on an anhydrous basis is the as-is content divided by one minus the water fraction. Content on a salt-free and anhydrous basis also removes the counter-ion, so it is the as-is content divided by one minus water minus counter-ion. Neither conversion creates peptide: they re-express the same measured mass on a different denominator. A specification with an anhydrous limit and a certificate with an as-is result are not in conflict, but the two cannot be compared without converting.",
            "For weighing a solution, the as-is content is the correct divisor. A vial containing 10.00 mg of powder at 86.5% as-is peptide content holds 8.65 mg of peptide, so a 5.00 mg target requires 5.78 mg of powder. Using the anhydrous value of about 90.3% instead gives 5.54 mg of powder and only 4.79 mg of peptide, a shortfall of roughly 4%. The error grows with water content, so the water value belongs beside the content value.",
        ], None),
        ("A worked mass balance", [
            "The following numbers are hypothetical and chosen to make the arithmetic visible; they are not a lot result. A 10.00 mg fill is found to contain 86.5% peptide by assay, 4.2% water by Karl Fischer, 7.8% trifluoroacetate by ion chromatography, 0.4% residual solvent by gas chromatography and 1.1% unassigned mass. The fractions sum to 100.0%, and the unassigned mass is a finding to investigate rather than a rounding allowance: a remainder that grows between lots points to an unmeasured component, a biased assay or an unaccounted counter-ion.",
            "The absolute masses are 8.65 mg of peptide, 0.42 mg of water, 0.78 mg of trifluoroacetate, 0.04 mg of solvent and 0.11 mg unassigned, totalling 10.00 mg. The as-is peptide content is 86.5%; on an anhydrous basis it is 86.5 divided by 0.958, or about 90.3%; on a salt-free and anhydrous basis it is 86.5 divided by 0.880, or about 98.3%. The area purity is a separate figure and can be higher than either content value without contradicting them. Reconstituting the fill to 2.00 mL gives 4.33 mg/mL as-is; applying the anhydrous value to the fill mass would report 4.52 mg/mL, about 4% high. Water and counter-ion belong in the denominator only when the result is expressed on a dry or salt-free basis.",
        ], """<table class="data-table">
<thead><tr><th>Component</th><th>Hypothetical result</th><th>Mass in 10.00 mg fill</th></tr></thead>
<tbody>
<tr><td>Peptide, as-is</td><td>86.5%</td><td>8.65 mg</td></tr>
<tr><td>Water, Karl Fischer</td><td>4.2%</td><td>0.42 mg</td></tr>
<tr><td>Trifluoroacetate</td><td>7.8%</td><td>0.78 mg</td></tr>
<tr><td>Residual solvent</td><td>0.4%</td><td>0.04 mg</td></tr>
<tr><td>Unassigned</td><td>1.1%</td><td>0.11 mg</td></tr>
<tr><td>Total</td><td>100.0%</td><td>10.00 mg</td></tr>
</tbody></table>"""),
        ("Setting and reading a specification limit", [
            "There is no universal water limit for peptides. A limit is a product decision derived from the stability data, the container closure, the manufacturing capability and the intended use. A formulation that is stable at one water content may fail at a higher one, and another may be stable across a wider range but difficult to dry reproducibly. The specification should be traceable to data, and the method used to generate the result should be the method named in the specification.",
            "The limit also has to be practical. A limit set close to the method's repeatability will generate out-of-specification results that are method artefacts rather than product failures, so laboratories replicate the determination, report the mean and spread, and apply a guard band so that a result near the limit is not decided by a single injection. Trending release and stability results is more informative than treating each certificate in isolation, because a slow drift across lots can precede a failure. A buyer should ask which method was used, whether it was volumetric or coulometric, the sample mass and replicate number, the limit and the basis, and whether the container matched the one supplied. A certificate that reports only a pass against an unnamed limit answers none of these; a missing water result is not evidence of low water.",
        ], None),
        ("Water in stability studies", [
            "Water participates in the main chemical degradation routes of peptides. It is a reactant in hydrolysis, including the acid-labile Asp-Pro bond, and it enables the succinimide-mediated deamidation of asparagine. It mobilises reactive species and supports oxidation, and it changes the solid-state mobility that allows aggregation and particle formation. Because water is both reactant and plasticiser, its effect is not linear and cannot be summarised as one percentage safe for every peptide.",
            "Accelerated studies expose the product to elevated temperature and relative humidity, commonly 40 degrees Celsius and 75% relative humidity, and compare the results with real-time data at the intended storage condition. For a lyophilized product the accelerated condition may take the cake above its glass transition, so a failure there does not automatically predict a failure at the intended temperature, and a pass does not prove real-time stability. Water should be measured at each timepoint, not only at release, because chemical change and moisture change can occur together. A well-designed study uses the same Karl Fischer method throughout and records the container: moisture migration from a stopper, ingress through a permeable package and uptake during sampling all appear as stability findings. Reversible water uptake should be separated from irreversible chemical change.",
        ], None),
        ("Containers, stoppers and desiccants", [
            "The container is part of the moisture-control strategy. Type I borosilicate glass is chemically inert and has very low water-vapour transmission, so the vial itself is rarely the source of ingress. The elastomer stopper is the more active component: it can hold residual moisture from manufacture, adsorb and later release water, and the seal formed by the crimp or thread is the actual barrier. A lyophilization stopper pushed home after drying, and a correctly set crimp, matter more than the nominal glass specification.",
            "Desiccant in the secondary package controls the humidity around the vial, not inside it. Silica gel or a molecular sieve in a foil pouch keeps the pouch headspace dry and protects the stopper and label during storage and shipping, and a humidity indicator card shows whether the pouch has been compromised. Capacity is finite and is consumed over time and with each opening, so a pouch opened repeatedly for sampling loses its protection. Desiccant inside the vial is unusual for a research lyophilizate and would need justification against particulate risk. Container closure integrity is what actually keeps water out, demonstrated by dye ingress, vacuum decay or headspace analysis, not inferred from a desiccant. A cold vial entering a warm, humid room also condenses surface water that can be drawn into the seal.",
        ], """<table class="data-table">
<thead><tr><th>Element</th><th>Role in moisture control</th><th>Typical failure mode</th></tr></thead>
<tbody>
<tr><td>Type I glass vial</td><td>Low-permeation primary container</td><td>Chipped finish; poor crimp</td></tr>
<tr><td>Elastomer stopper</td><td>Seal and moisture reservoir</td><td>Residual water release; adsorption</td></tr>
<tr><td>Desiccant in pouch</td><td>Keeps secondary headspace dry</td><td>Capacity exhausted after opening</td></tr>
<tr><td>Foil pouch</td><td>Vapour barrier and physical protection</td><td>Pinhole; incomplete seal</td></tr>
</tbody></table>"""),
        ("Transferring a water method without moving the number", [
            "A method transfer moves a procedure, not a number. Before the receiving laboratory's results can be compared with the sending laboratory's, it must reproduce the sample preparation, reagent chemistry, endpoint criterion and suitability check. For Karl Fischer that means the same technique or a justified bridge between techniques, the same oven temperature and carrier-gas flow where an oven is used, the same sample mass range and the same number of replicates. Volumetric and coulometric methods can both be valid and still differ on the same powder if the extraction conditions differ.",
            "The protocol should be written before any sample is analysed. It names the lots to compare, the certified water standard and spiked recovery test, the acceptance criteria for repeatability and for the difference between laboratories, and the action if a criterion fails. Sodium tartrate dihydrate is a convenient stoichiometric check, but it does not prove that the peptide matrix releases its water; a spiked sample does. If the criterion is not met, investigate the preparation and the instrument rather than adjust the sample size until the result matches. Reagent lot, cell condition, drift, oven calibration and the balance are legitimate causes. A method change, including a switch between volumetric and coulometric titration, is a change control, and results from before and after should not be plotted as one series without a bridging study.",
        ], None),
    ]
}
