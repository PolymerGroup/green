# -*- coding: utf-8 -*-
"""B7 extension, second set: water and counter-ion mass, storage and repack,
first-order sizing, supplier documents, a worked comparison and total cost of
ownership for the NAD+/NMN bulk-selection note.

Content only; notes.py renders it. The base article for this slug is defined in
notes_p1.py as P1 and is not modified here. notes_b7_nad_a.py supplies the
pack-unit and price-normalisation arithmetic; this module starts from the
denominator it leaves open, adds the handling and documentation around a first
order, and carries the comparison through to a running cost.

All prices here are dimensionless relative indices used for arithmetic only.
They are not catalogue prices, quotations or forecasts, and no currency is
implied. Replace them with the current quotation and the lot documents before
any purchase decision.

Wiring, once the parent updates notes.py (this slug is in P1, not in BATCH1,
BATCH2 or EXTRA_NOTES):

    from notes_b7_nad_b import EXTRA as B7_NAD_B_EXTRA
    _P1_INDEX = {n["slug"]: n for n in P1.values()}
    for _slug, _sections in B7_NAD_B_EXTRA.items():
        _P1_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "nad-plus-nmn-bulk-selection": [
        ("Water is part of the pack", [
            "NAD+ and NMN are hygroscopic, and water is part of the mass in every pack. A 10 g pack at 5% water contains 0.5 g of water and 9.5 g of powder, so a price per as-is gram buys about 5% less material than the label suggests. Some water is surface moisture, some is bound in the crystal or trapped in the drying residue; Karl Fischer reports the total, not the split.",
            "Water also drives hydrolysis. The glycosidic bond in both molecules and the pyrophosphate link in NAD+ are attacked by water, and the rate rises with temperature and available water. A powder that releases water slowly can still degrade at the surface, so the release specification, packaging and storage condition must be read together. The water result belongs on the certificate with its method and sample size.",
        ], None),

        ("Counter-ions and the mass balance", [
            "NAD+ is a dinucleotide with two phosphate groups, supplied as the free acid, CAS 53-84-9, or as a sodium salt. Two sodium atoms raise the formula mass from 663.43 to about 707.4 Da, so 1 g of the disodium salt contains about 0.938 g of free-acid equivalent. A quote that omits the form leaves a 6% denominator gap unstated. The form belongs on the quotation beside the pack size.",
            "NMN is listed as the free acid, CAS 1094-61-7, at 334.22 Da; the same correction applies to any salt. Purification can leave counter-ions: ammonium, potassium, chloride or acetate, none visible in an HPLC area percentage. Ion chromatography or ICP-OES for sodium, conductivity, residue on ignition and the pH of a standard solution are the practical checks. Assay, water, counter-ion, residual solvent and impurities should sum to about 100%.",
        ], None),

        ("Reading a water result", [
            "Karl Fischer titration is the water method to ask for. Coulometric titration suits low water levels and small samples; volumetric titration suits higher levels. Loss on drying is not the same measurement: it also counts residual solvents and other volatile material, so a drying result can exceed the water result and cannot substitute for it. Ask which method, sample size, and whether the sample was protected from air.",
            "Water activity is a different number. It describes how freely water is available; Karl Fischer describes how much is present. For a hygroscopic solid the useful control is usually a water-content limit at release plus packaging that keeps the pack dry in use. The release value is not a use value: a vial opened repeatedly in a humid room can gain water far above its certificate.",
        ], None),

        ("Storage that protects the powder", [
            "Store sealed at -20 °C, desiccated and protected from light. The cold slows hydrolysis, the desiccant limits the water available to it, and the dark limits photo-degradation. The practical failures are condensation and cycling. A vial taken from a freezer and opened immediately can collect liquid water; let the sealed container reach room temperature first. A frost-free freezer defrosts with heat and moisture, so use a stable freezer with a temperature record and an excursion plan.",
            "Desiccant has a capacity. Replace it when the indicator changes, do not leave the same sachet in a repeatedly opened container, and keep the primary container inside a sealed secondary bag. A stability statement applies to the package and condition tested, not to a vial that has been opened, warmed and refrozen.",
        ], None),

        ("Repack is a documented step", [
            "Repacking transfers the material but not automatically the documentation. If a bulk pack is split into working aliquots, do it in a glove box or low-humidity enclosure, using dry amber glass and PTFE-lined caps. Weigh by difference, record masses drawn and remaining, and label each aliquot with original lot, internal sub-lot, date, mass and operator. Keep the original pack, label and certificate; an aliquot without them is unidentified.",
            "Repacking adds moisture, static loss, cross-contamination and mislabelling risk, and may take the material outside the stability data the supplier holds. Ask whether the supplier offers aliquot packs under its quality system, and whether repacking affects the warranty or certificate. Reserve a retention sample, and do not return unused material to the bulk pack. Record the repack in the lot file as well as on the label.",
        ], None),

        ("Planning the first order", [
            "Size the first order from the work, not from the pack list. Write the number of experiments, replicates, mass per replicate and stock volume and concentration, then divide by a realistic recovery. Add quality-control samples, a retention sample and dead volume. An illustrative calculation: 40 incubations at 0.25 mg need 10 mg; at 85% recovery that is 11.8 mg; add 5 mg for QC and 20 mg for retention, and the order is about 37 mg.",
            "That quantity fits inside the smallest kit, the practical first unit despite its high price per gram. Check the balance: if its minimum weighable quantity is 20 mg, a 5 mg need is weighed as a larger aliquot and dissolved; the excess is not waste if the solution is used. Plan lead time in three parts: material, documentation and shipping.",
        ], None),

        ("Supplier documents for a bulk lot", [
            "Ask for the lot certificate, not the product specification. The specification says what the supplier intends to make; the certificate says what this lot was found to contain, with lot number, methods and results. It should name assay and its basis, purity and its method, water by Karl Fischer, counter-ion or sodium, residual solvents where relevant, elemental impurities, microbial results and appearance. A statement of 99% without a basis is a headline.",
            "Beyond the certificate, request the safety data sheet, certificate of origin, stability data at the labelled condition, packing list and, for a cold shipment, the logger record. Ask how specification changes are notified and whether a quality agreement covers deviations. Match the certificate lot to the pack and invoice. For a first lot, ask for the chromatogram and raw data; a number that cannot be traced to a method is not documentation.",
        ], None),

        ("A worked comparison on one denominator", [
            "Take three illustrative offers, with costs as a relative index, not a currency; the index is arithmetic only, not a price. Offer A is five 1 g kits at index 500. Offer B is a 10 g pack at 540. Offer C is a 50 g pack at 2,100. All are the free acid, with 4% water in A and 3% in B and C, and the study can use only 12 g of nucleotide equivalent within its storage window.",
            "As-is, A costs 100 per gram, B 54 and C 42, so C looks cheapest. On nucleotide equivalent, A is 104, B 56 and C 43 per gram, but C's unusable remainder lifts its cost to 175 per used gram. B is lowest only if the program can consume it; A is lowest for a small study. If B were the disodium salt, the counter-ion factor would lift it to about 59.",
        ], """<table class="data-table">
<thead><tr><th>Offer</th><th>As-is mass</th><th>Water</th><th>Nucleotide equivalent</th><th>Index</th><th>Per gram</th></tr></thead>
<tbody>
<tr><td>A, five 1 g kits</td><td>5,000 mg</td><td>4%</td><td>4,800 mg</td><td>500</td><td>104</td></tr>
<tr><td>B, 10 g pack</td><td>10,000 mg</td><td>3%</td><td>9,700 mg</td><td>540</td><td>56</td></tr>
<tr><td>C, 50 g pack</td><td>50,000 mg</td><td>3%</td><td>48,500 mg</td><td>2,100</td><td>43 (175 used)</td></tr>
</tbody></table>"""),

        ("Total cost of ownership", [
            "Total cost of ownership is the purchase price plus everything needed to make the pack usable and documented. Add freight, insurance, duty and brokerage; documents and third-party testing; receipt QC for water and identity; freezer space, monitoring, desiccant and insurance; repack labour and consumables; re-testing and stability samples; capital tied up in stock; disposal of expired material; and the cost of a quality failure, mostly delay rather than replacement.",
            "Divide the total by the nucleotide-equivalent mass actually consumed, not by the mass purchased. That denominator shows the trade-off: a large pack lowers the price per gram and raises the cost of the grams that expire. The cheapest quote can lose on freight, a test the buyer must repeat, or a storage window shorter than the study. Keep assumptions beside the result and update them when quotation, water result or study plan changes. It is a planning aid, not an accounting result.",
        ], None),
    ],
}
