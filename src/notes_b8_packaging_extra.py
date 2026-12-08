# -*- coding: utf-8 -*-
"""B8 extension: bulk powder packaging.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here.

The base note sets out the three opening concerns, moisture and headspace, static
and labelling. These sections expand each of them into the questions a buyer can
put to a bulk supplier: water activity against water content, headspace as a
specified volume, desiccant sizing, container and closure as one barrier system,
liners and seals, static control, fill weight against label claim, durable
labelling, distribution testing, sampling, material compatibility and the
receiving inspection. One table is a template, not a product specification.

All values quoted are standard references, standard test methods or qualitative
comparisons. No result is attributed to any lot, and no measurement is invented.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, not in
BATCH1 or BATCH2):

    from notes_b8_packaging_extra import EXTRA as B8_PACKAGING_EXTRA
    _EXTRA_NOTE_INDEX = {n["slug"]: n for n in EXTRA_NOTES}
    for _slug, _sections in B8_PACKAGING_EXTRA.items():
        _EXTRA_NOTE_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "bulk-powder-packaging": [
        ("Moisture: water content is not water activity", [
            "A certificate usually reports water content, the mass of water per mass of powder. The package has to control water activity, the relative humidity the powder would create in a sealed headspace at equilibrium. The two are related but not interchangeable. A crystalline solid and an amorphous solid can hold the same percentage of water at different activities, because one binds it in a lattice and the other absorbs it into a mobile phase. Water activity is the ratio of the water vapour pressure above the sample to that above pure water at the same temperature; times one hundred, it is the equilibrium relative humidity.",
            "For packaging, the useful number is the sorption isotherm: water content against water activity at a fixed temperature. It shows how much water the powder takes up when the headspace sits at a given humidity, and where the curve turns upward. A steep region marks a material that will cake or deliquesce after a small further gain. Ask for the isotherm, or at least the water activity at release and the storage humidity, rather than a single water-content figure. Measure activity by chilled-mirror dew point or a calibrated capacitive sensor, and water content by Karl Fischer under USP <921>.",
        ], """<table class="data-table">
<thead><tr><th>Quantity</th><th>What it expresses</th><th>Method</th><th>Use in packaging</th></tr></thead>
<tbody>
<tr><td>Water content</td><td>Mass of water per mass of powder</td><td>Karl Fischer; loss on drying as a screen</td><td>Release, mass balance</td></tr>
<tr><td>Water activity</td><td>Equilibrium relative humidity at the powder</td><td>Chilled mirror, capacitive sensor</td><td>Barrier and desiccant sizing</td></tr>
<tr><td>Sorption isotherm</td><td>Water content across a humidity range</td><td>Gravimetric or dynamic vapour sorption</td><td>Storage limit, caking risk</td></tr>
</tbody></table>"""),

        ("Headspace: the part of the pack that is not product", [
            "Headspace is the free volume above the powder. It carries the oxygen that drives oxidation, the water vapour that buffers the powder's moisture, and the air that moves when temperature or altitude changes. A nitrogen flush lowers oxygen, but it does not remove water adsorbed on the powder or the container wall. For an oxidation-sensitive material, specify the residual oxygen target and the method used to check it, because a flush that is not verified is only a gesture.",
            "Headspace volume follows from the fill and the container, so it belongs in the specification. A large headspace leaves room for settling, holds more moisture and collects more static dust; a very small one can compact the powder or stress the closure when the pack warms. Define the net fill weight and the nominal container size, then state whether the pack is filled by weight to a target headspace or by volume to a target weight. A headspace oxygen result, read against the fill target, also supports a container-closure integrity check.",
        ], None),

        ("Desiccants: capacity, placement and the unit problem", [
            "Silica gel, molecular sieve, clay and calcium chloride work by different mechanisms and have different capacity curves. Silica gel adsorbs physically and holds a useful share of its mass at moderate humidity; molecular sieve holds more at low humidity but can be more aggressive; clay is cheaper and less capacious; calcium chloride is deliquescent and should not sit in direct contact with a powder. Indicating grades change colour, but cobalt chloride indicators are restricted in some markets, so a cobalt-free indicator or a separate humidity card is safer.",
            "Capacity must be quoted at the humidity the pack will see, not at saturation. Sizing needs the water load: permeation through the container over the shelf life, water carried in the headspace, and a margin for opening and closing. A desiccant is a buffer, not a substitute for a good seal; once its capacity is used it stops helping. Ask for the datasheet, mass, dimensions, dust level, compliance statement and food-contact grade. Place it in the headspace, secured so it cannot abrade or spill.",
        ], """<table class="data-table">
<thead><tr><th>Type</th><th>Behaviour</th><th>Caution</th></tr></thead>
<tbody>
<tr><td>Silica gel</td><td>Physical adsorption; useful at moderate humidity</td><td>Capacity falls as it loads</td></tr>
<tr><td>Molecular sieve</td><td>Strong uptake at low humidity</td><td>Can adsorb other volatiles</td></tr>
<tr><td>Clay</td><td>Low cost, lower capacity</td><td>Dust and lower efficiency</td></tr>
<tr><td>Calcium chloride</td><td>Deliquescent, high capacity</td><td>Liquid risk; not for direct contact</td></tr>
</tbody></table>"""),

        ("Container and closure: one system, several barriers", [
            "No container material is best on every axis. HDPE gives a good moisture barrier and resists impact, but it is a weak oxygen barrier and can adsorb odours. PET is stronger against oxygen and carbon dioxide and can be clear, at some cost in moisture performance. Glass is inert and an excellent barrier, but heavy and breakable. A foil laminate gives the best combination of moisture, oxygen and light protection when the seal is intact and the film is pinhole-free. A fibre drum with a sealed liner suits large packs but depends entirely on that liner.",
            "The closure is often the weakest part. A screw cap seals through a liner, and the liner, the application torque and the thread condition decide the result. An induction seal welds a foil-faced liner to the bottle rim and gives a tamper-evident, low-permeation barrier until it is peeled. With powders, dust on the rim can prevent a continuous weld, so the filler needs a clean rim and a seal check. Specify body, closure, liner and seal as four lines, each with the standard it is tested against, such as USP <671> for container performance.",
        ], """<table class="data-table">
<thead><tr><th>Body</th><th>Moisture</th><th>Oxygen</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>HDPE</td><td>Good</td><td>Weak</td><td>Impact resistant; can adsorb odours</td></tr>
<tr><td>PET</td><td>Moderate</td><td>Good</td><td>Clear; cost and moisture trade-off</td></tr>
<tr><td>Glass</td><td>Excellent</td><td>Excellent</td><td>Inert; heavy and breakable</td></tr>
<tr><td>Foil laminate</td><td>Excellent</td><td>Excellent</td><td>Depends on seal and pinholes</td></tr>
</tbody></table>"""),

        ("Liners, gaskets and the seal interface", [
            "The liner is the part of the closure that touches the product or the rim. PE foam and expanded PE are soft and conform to an uneven rim; PTFE-faced liners resist chemicals but are less resilient; foil and PE laminates combine a barrier with a heat-seal layer; pulpboard is a cheap backup for dry products. A liner that is chemically compatible with the powder can still fail if it is too hard for the rim or too thin for the torque.",
            "Seal performance is a process attribute. Application torque, removal torque, capping-head condition and rim finish all move the result, and a torque that is correct at the filler can relax in transit. Induction seals should be checked for continuity, seal strength and residue, and the check belongs in the batch record. For pails and drums, the gasket and the ring clamp are the seal; compression set and chemical compatibility matter more than the nominal material name.",
        ], """<table class="data-table">
<thead><tr><th>Liner</th><th>Best use</th><th>Limit</th></tr></thead>
<tbody>
<tr><td>PE foam</td><td>General dry powder</td><td>Moderate barrier</td></tr>
<tr><td>Foil and PE</td><td>Moisture-sensitive pack</td><td>Needs a clean, even rim</td></tr>
<tr><td>PTFE-faced</td><td>Chemical resistance</td><td>Less resilient</td></tr>
<tr><td>Pulpboard</td><td>Low-cost dry goods</td><td>Poor moisture barrier</td></tr>
</tbody></table>"""),

        ("Static: the loss you cannot see", [
            "Fine dry powders charge by contact and separation: pouring, grinding, sieving, pneumatic transfer and even walking across a floor. At low relative humidity the charge has nowhere to go, so particles cling to the container wall, the scoop and the balance pan. The visible result is a pack that looks short, a weigh boat that will not release, and dust that contaminates the next lot. The hidden result is a fill weight that drifts while the powder is dispensed.",
            "Controls are ordinary: control the filling-room humidity, ground the equipment, use ionising fans or bars at the weigh station, and choose a dissipative container or liner where the powder is handled. Pink antistatic bags are neither a moisture barrier nor a shield; a metallised bag is a shield only when it is closed. Measure rather than assume: a surface-resistivity test on the liner and a charge-decay check on the powder show whether the controls work.",
        ], None),

        ("Fill weight, bulk density and the label claim", [
            "A bulk pack is sold by net weight, not by volume. Bulk density changes with particle size, moisture and settling, so a scoop that fills a jar to the shoulder on one lot may leave a gap on the next. Fill by weight against a calibrated scale, record tare and gross weight, and state the tolerance and check frequency. The label claim, the fill target and the analytical sample must refer to the same basis; a net peptide figure and a powder weight are different numbers.",
            "Checkweighing is only as good as its reference. Verify the balance with certified weights at the start and end of the run, and check the tare on a sample of empty containers rather than assuming a nominal value. A fill trial at the start, middle and end of a batch catches drift and settling. If a pack is filled to a target volume, the net weight still has to be confirmed, because volume is a filling aid and weight is the release attribute.",
        ], """<table class="data-table">
<thead><tr><th>Fill record</th><th>Why it is needed</th></tr></thead>
<tbody>
<tr><td>Balance and calibration</td><td>Traceable weight and daily check</td></tr>
<tr><td>Tare basis</td><td>Net weight is gross minus tare</td></tr>
<tr><td>Target and tolerance</td><td>Defines a conforming pack</td></tr>
<tr><td>Sample and frequency</td><td>Shows drift across the run</td></tr>
<tr><td>Rejects and rework</td><td>Accounts for every unit</td></tr>
</tbody></table>"""),

        ("Labelling: the pack's memory", [
            "The label is the only part of the record that travels with the pack. It should carry the product name and catalogue number, the lot, the net weight, the storage condition, the research-use statement, the supplier and a contact route, and, where the material is classified, the hazard information required by the destination. A retest date is not an expiry date; use the term the stability data supports, and say which one applies.",
            "Durability is a specification. A paper label lifts at the edge after a cold cycle, a laser print fades under abrasion, and a label applied over a closure can hide a seal. Use a synthetic stock and a resin ribbon where the pack will be frozen or handled, verify the print grade, and place the label so the closure and seal stay visible. Variable data, especially lot and weight, should be checked against the batch record and not only against the artwork.",
        ], """<table class="data-table">
<thead><tr><th>Label field</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Product and catalogue</td><td>Matches the order and COA</td></tr>
<tr><td>Lot and date</td><td>Variable data checked</td></tr>
<tr><td>Net weight</td><td>Reconciles with fill record</td></tr>
<tr><td>Storage and retest</td><td>Supported by stability data</td></tr>
<tr><td>Research-use statement</td><td>Same wording on pack and page</td></tr>
</tbody></table>"""),

        ("Transport: the package as a distribution system", [
            "A pack that passes a bench test can still fail in a lorry, a cargo hold or a courier hub. Distribution hazards are drop, vibration, compression, altitude and temperature, and they act together. A sealed pouch taken to altitude can inflate and stress its seals; a cold pack brought into a warm warehouse can condense water on its surface and draw it toward the closure. Package qualification follows a distribution cycle, commonly ASTM D4169 or an ISTA series, and should use the real pack rather than a surrogate.",
            "Temperature control is a design question. Gel packs and phase-change materials hold a range for a defined payload and duration; dry ice holds about minus 78 degrees Celsius but is a dangerous good, vents carbon dioxide and must not be in a sealed, unvented container. A data logger with a calibration certificate is evidence only if it travels with the payload and its position is representative. Review excursions against the product's stability data, not against a generic rule.",
            "Documentation travels with the pack. The invoice, packing list, certificate of analysis and safety data sheet should agree on product, lot, quantity and net weight, and the carton should carry a recorded tamper-evident seal. A carrier that cannot keep the pack upright or shaded should be told why it matters.",
        ], None),

        ("Sampling: what a sample can prove", [
            "A sample is evidence about a lot, not a guarantee. The plan should state the number of increments, the mass of each, the tool, the depth, and whether increments are tested individually or composited. A powder thief samples across the bed; a scoop samples the surface; sampling from the stream during filling is often more representative than either. Segregation of fines, moisture gradients and settling mean that the top of a drum is not the middle.",
            "The sample container is part of the sample. Use a clean, moisture-tight container, fill it as full as practical to limit headspace, label it with the lot, date, sampler and container identity, and keep a chain of custody. Sample in a controlled environment and minimise the time the bulk pack is open. Retain a portion for investigation. The analytical result and the sampling error are separate uncertainties, and a dispute is often about the sample, not the assay.",
        ], None),

        ("Compatibility: contact, adsorption and extractables", [
            "Compatibility is not only chemical resistance. A powder can adsorb to a polymer surface, especially where the material is soft or the powder is fine and charged; the loss is small per gram but can matter for a low-dose active and for appearance. The container can also release volatiles, oligomers, antioxidants, slip agents or ink components into the headspace, and those can migrate into the powder. For a dry product the risk is lower than for a liquid, but it is not zero.",
            "The evidence follows a risk-based sequence. Start with the material composition and the compliance statement, then run a storage test in the candidate container at accelerated and real-time conditions, testing assay, purity, water, appearance and container integrity. USP <1663> and <1664> describe extractables and leachables assessment for pharmaceutical packaging; food-contact compliance under EU 10/2011 or FDA regulations covers the plastic. A supplier who cannot name the resin and the liner should not be assumed compatible.",
        ], """<table class="data-table">
<thead><tr><th>Test</th><th>Question answered</th></tr></thead>
<tbody>
<tr><td>Material composition</td><td>What is in contact with the powder?</td></tr>
<tr><td>Accelerated storage</td><td>Does the product change in the pack?</td></tr>
<tr><td>Container integrity</td><td>Does the seal hold?</td></tr>
<tr><td>Leachables screen</td><td>What can migrate into the product?</td></tr>
</tbody></table>"""),

        ("Receiving: the first inspection is a control", [
            "Receiving is where the supplier's pack becomes the buyer's inventory, and the inspection should be recorded before the pack is put away. Check the outer carton, tamper seals, label, lot and quantity against the order and the COA. Look for staining, dampness, powder in the carton, crushed corners or a loose closure. A desiccant indicator or temperature indicator, where fitted, should be read and photographed before the pack is opened.",
            "Quarantine the pack until identity is confirmed and the documentation is complete. Weigh or count a sample of units, compare net weight with the label within the stated tolerance, and reconcile any shortage before the pack is opened. Store at the labelled condition, off the floor and away from light and moisture. A damaged, wet or excursed pack is a deviation: keep it segregated, notify the supplier, and do not release it on the assumption that the powder inside is unaffected.",
        ], """<table class="data-table">
<thead><tr><th>Check</th><th>Record</th></tr></thead>
<tbody>
<tr><td>Outer condition</td><td>Damage, stains, powder leaks</td></tr>
<tr><td>Seals and closure</td><td>Intact, tamper evident</td></tr>
<tr><td>Label and lot</td><td>Match order and COA</td></tr>
<tr><td>Weight or count</td><td>Within stated tolerance</td></tr>
<tr><td>Indicators</td><td>Read before opening</td></tr>
</tbody></table>"""),

        ("A packaging specification that can be checked", [
            "The table is a template, not a product specification. It shows the fields a bulk pack specification should carry so that buyer, filler and carrier work from one document. Each entry needs a value, a method or reference, and an acceptance rule. Read the fill and the label together: the label claim is net peptide or net material, while the fill target is the weighed powder, and the two are reconciled by assay and water content.",
            "A specification that states only the label claim cannot be verified at the filling line; one that states only the fill weight cannot be compared with the certificate. Add the change-control route: a new liner, desiccant, filling site or label revision can alter moisture, static or compatibility without touching the powder. Ask which changes require notification and what evidence accompanies them, and make the answer part of the supplier qualification.",
        ], """<table class="data-table">
<thead><tr><th>Specification line</th><th>Example field</th></tr></thead>
<tbody>
<tr><td>Product</td><td>Name, catalogue number, lot</td></tr>
<tr><td>Fill</td><td>Net weight, tolerance, check method</td></tr>
<tr><td>Body</td><td>Material, grade, nominal size</td></tr>
<tr><td>Closure</td><td>Type, liner, application torque</td></tr>
<tr><td>Seal</td><td>Induction or heat seal, integrity check</td></tr>
<tr><td>Headspace</td><td>Target volume or fill rule, oxygen target</td></tr>
<tr><td>Desiccant</td><td>Type, mass, placement, indicator</td></tr>
<tr><td>Label</td><td>Fields, stock, revision, print grade</td></tr>
<tr><td>Transport</td><td>Distribution test, temperature range</td></tr>
<tr><td>Receiving</td><td>Inspection, sampling, quarantine</td></tr>
</tbody></table>"""),
    ]
}
