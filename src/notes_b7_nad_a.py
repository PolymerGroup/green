# -*- coding: utf-8 -*-
"""B7 extension: pack units, normalisation and fill arithmetic for the
NAD+/NMN bulk-selection note.

Content only; notes.py renders it. The base article for this slug is defined in
notes_p1.py as P1 and is not modified here.

The base note says that a kit cannot be compared with a bulk pack until the
price is normalised, and it names MOQ for both materials. These sections supply
the arithmetic and the definitions behind those statements: what the catalogue
label multiplies out to, how to convert a pack price to a price per gram or per
milligram, which mass the denominator should use, how MOQ differs from a pack
size and from a lot, how fill tolerance moves a ranking, and why an assay and a
purity percentage are not the same claim about the powder.

Every figure is an arithmetic illustration with its assumptions stated. None is
a catalogue price, a measured fill or a lot result, and no price should be
inferred from the neutral units used here. Check the current quoted price and
the lot COA for the SKU being ordered.

Wiring, once the parent updates notes.py (this slug is in P1, not in BATCH1,
BATCH2 or EXTRA_NOTES):

    from notes_b7_nad_a import EXTRA as B7_NAD_A_EXTRA
    _P1_INDEX = {n["slug"]: n for n in P1.values()}
    for _slug, _sections in B7_NAD_A_EXTRA.items():
        _P1_INDEX[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "nad-plus-nmn-bulk-selection": [
        ("Pack unit before pack price", [
            "Two listings can both call themselves bulk and still be priced on different objects. A vial kit is priced per kit, a powder pack per pack, and neither price is comparable until the quantity behind it is written down. The first normalisation is definitional rather than arithmetical: what does one unit actually contain?",
            "For a kit the unit is a container count multiplied by a fill. For a bulk pack the unit is a net mass. A quotation that names only a product and a price leaves the buyer to assume both, and that assumption is where comparisons quietly go wrong.",
        ], None),

        ("The label is a multiplication", [
            "The catalogue label for NAD+ reads 100 mg, 500 mg and 1000 mg, each in a ten-vial kit with the fill stated per vial. Read that way, those kits hold 1 g, 5 g and 10 g, not 100 mg, 500 mg and 1000 mg. The smallest kit is already a gram of material.",
            "NMN is listed differently, as single packs of 10 g, 50 g, 100 g and 1 kg. Before normalising anything, write the multiplication out and have the supplier confirm it on the quotation. A headline that is per vial rather than per kit changes a price per gram by a factor of ten.",
        ], None),

        ("Price per gram and per milligram", [
            "Normalisation is one division: pack price divided by the mass in the pack. Report the result per gram or per milligram, and report the unit with it, because 0.10 per milligram and 100 per gram are the same quantity written two ways and a reader can mistake one for the other.",
            "Convert milligrams to grams by dividing by 1,000, and carry three significant figures until the end. Four decimals imply a precision that a fill tolerance cannot support. Currency, validity and delivery term belong beside the number, not in a footnote.",
        ], None),

        ("A worked normalisation", [
            "Take two illustrative quotes in round numbers, arithmetic only and not catalogue prices. Quote A is a ten-vial kit of 100 mg fills at 100 units; quote B is a 10 g pack at 600 units. A holds 1,000 mg, which is 0.100 units per milligram and 100 units per gram. B is 0.060 per milligram and 60 per gram.",
            "The kit looks cheaper per pack and is 67% more expensive per milligram. That inversion is the case for normalisation. The comparison is still incomplete, though, because the two materials differ and nothing yet corrects for assay or fill tolerance.",
        ], """<table class="data-table">
<thead><tr><th>Quote</th><th>Mass</th><th>Price</th><th>Per milligram</th></tr></thead>
<tbody>
<tr><td>A, kit</td><td>1,000 mg</td><td>100 units</td><td>0.100</td></tr>
<tr><td>B, pack</td><td>10,000 mg</td><td>600 units</td><td>0.060</td></tr>
</tbody></table>"""),

        ("Which mass the denominator uses", [
            "A gram is not a gram of the same thing. As-is mass includes residual water and any counter-ion; anhydrous mass removes water; nucleotide content removes both. For hygroscopic materials such as NAD+ and NMN the water term is not decorative, and a price per gram as-is can flatter a damp lot.",
            "State which denominator a quote uses and convert every contender to the same one before ranking. If the certificate reports assay on a dried basis, ask what the drying removed; if it reports water separately, the conversion is a subtraction, not a guess.",
        ], None),

        ("MOQ belongs to the lot", [
            "MOQ is the smallest quantity a supplier will release, and it is usually set by the smallest lot that can be made and tested economically, not by packing convenience. For NAD+ the catalogue MOQ is one kit of ten vials; for NMN it is 10 g.",
            "Ask three questions the phrase hides: whether the MOQ applies per SKU, per order or per shipment; whether a partial pack is available; and whether two pack sizes can be drawn from one lot. The last matters because one lot means one document set and one fill record.",
        ], None),

        ("MOQ against usable quantity", [
            "The relevant cost is not the pack price but the price divided by the fraction of the pack the study will consume. A 10 g pack against a 3 g need carries an effective unit cost about 3.3 times the quoted one once storage, re-testing and eventual discard are counted.",
            "That multiplier is a planning number, not an argument for the smallest pack. If the program will use the material inside its storage window the larger pack is cheaper; if not, a second order against a fresh lot is usually cheaper than holding stock you cannot release.",
        ], None),

        ("Fill accuracy and fill precision", [
            "Fill accuracy describes how close the mass in each vial is to the labelled fill. A nominal 100 mg fill with a plus or minus 5% tolerance accepts 95 to 105 mg, so a ten-vial kit labelled 1 g may contain 950 mg to 1,050 mg. Overfill protects the labelled amount; it is a tolerance choice, not material to rely on.",
            "Fill precision, the spread between vials, is a separate figure from fill accuracy, the distance from the target. A supplier can be accurate on average and imprecise vial to vial, or precise around a biased value. Ask for both and for the method; gravimetric fill by difference is the usual check.",
        ], None),

        ("Fill tolerance and ranking", [
            "Two quotes that differ by three percent can be ranked in the wrong order by a five percent fill tolerance. Normalise on the measured mass where a fill certificate exists, or on the lower tolerance bound where it does not, and say which you used.",
            "Ask whether the price attaches to the labelled fill or to the mass delivered, and whether overfill is charged. If the price is per kit, the tolerance is already inside it; if the price is per gram, the invoiced mass should be the delivered mass.",
        ], None),

        ("Assay is not purity", [
            "Purity is a separation result: the area of the main peak as a percentage of total detected area, at a stated wavelength with a stated column and gradient. Assay is a content result: the mass of the molecule in the sample against a reference standard, on a stated basis. The two need not agree.",
            "For NAD+ and NMN, purity usually comes from HPLC with ultraviolet detection near 260 nm, where the adenine ring absorbs, while assay is calculated against an external standard. Neither number describes water, and neither describes the counter-ion.",
        ], None),

        ("Purity, content and the missing mass", [
            "Area normalisation counts only what the detector sees. Water, inorganic salts and many counter-ions do not appear as peaks, so a lot can be 99% pure by area and still carry ten percent non-nucleotide mass. The purity figure is a statement about the chromatogram, not about the powder.",
            "This is why a content specification has to name its basis. An as-is assay of 88% with 5% water corresponds to about 92.6% anhydrous; the same lot described two ways looks like two qualities. Report the basis and the water result together or the number is uninterpretable.",
        ], None),

        ("Price, fill and assay in one number", [
            "Divide the pack price by the mass of the molecule, not the mass in the container. For a 1 g kit assaying 88% as-is, the material is 880 mg, so a 100-unit price is 0.114 per milligram rather than 0.100. Correct for water only if the assay basis did not already do so.",
            "Do the correction once. Multiplying by content and then by one minus water double-counts when the assay is as-is, and the error runs in the direction that makes a damp or partly hydrolysed lot look expensive rather than cheap.",
        ], None),

        ("A quotation that can be checked", [
            "Ask for the SKU, lot reference, fill per vial, container count, total mass, assay value and basis, purity method, MOQ, price basis, currency, validity, Incoterm and lead time. A supplier who answers in one pass has priced the same object you are comparing; one who does not has left the normalisation to you.",
            "Keep the answer with the lot documents. At repeat order, compare against the recorded basis rather than the headline, because a change in fill, assay basis or pack count can move the real price without moving the quoted one.",
        ], None),
    ],
}

EXTRA["nad-plus-nmn-bulk-selection"] = [s for s in EXTRA["nad-plus-nmn-bulk-selection"] if s[0] not in ("A quotation that can be checked", "Fill tolerance and ranking")]
