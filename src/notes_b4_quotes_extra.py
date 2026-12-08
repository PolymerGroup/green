# -*- coding: utf-8 -*-
"""B4 extension: cost and comparison method for the peptide-quote note.

Content is data only; notes.py renders it. Kept in a separate module so the base
article in notes_batch1.py is not modified.

The base article establishes that quotes must be normalised and scoped. These
sections add the arithmetic the base article only names: unit conversion to a
peptide basis, a landed-cost build-up, the price of testing and documentation,
MOQ and fill effects, currency and Incoterm mechanics, expected cost rather than
a risk label, and the fields of an award record.

Every figure is an arithmetic illustration with the assumptions stated, not a
market price, and nothing here is customs, tax or legal advice.
"""

EXTRA = {
    "compare-peptide-quotes": [
        ("The unit is not the price basis", [
            "A quote price attaches to the unit invoiced: a vial, a ten-vial kit, a gram of powder or a bulk pack. None of those is a peptide basis. A comparison needs a denominator that survives a change of fill, salt form or water content, and the two that survive are price per milligram of net peptide and price per millimole.",
            "Build it in a fixed order and write each step down. Divide the pack price by the container count, read the fill per container, multiply back to the as-is mass, then apply the net peptide content from the lot COA. A 5 mg fill at 82% content holds 4.1 mg of peptide, so a price per milligram of fill understates the peptide price by about a fifth. For a molar basis, divide peptide mass by molecular weight and multiply by 1,000. A salt changes the weighed mass, not the number of moles, so a molar basis avoids the counter-ion question that a mass basis cannot.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Input</th><th>Output</th></tr></thead>
<tbody>
<tr><td>Pack price</td><td>Quotation line</td><td>Price per pack</td></tr>
<tr><td>Fill and count</td><td>Quote and label</td><td>As-is mass</td></tr>
<tr><td>Net peptide content</td><td>Lot COA assay</td><td>Peptide mass</td></tr>
<tr><td>Molecular weight</td><td>Sequence or COA</td><td>Micromoles</td></tr>
</tbody></table>"""),
        ("A worked landed-cost calculation", [
            "Landed cost is built in a fixed order: goods value, freight, insurance, duty, brokerage and handling, then bank charges. Start from the Incoterm, because it decides which lines the seller has already included. The term should name the place and the ICC version; the duty base is a broker question, not an assumption.",
            "Normalise the goods value to 1,000 currency units, then apply the quoted adders. Quote A is EXW: freight 8%, insurance 1% of goods, duty 6% of the CIF value, brokerage 20. Quote B is DAP at 1,080 delivered, duty 6% of the delivered value, brokerage 20. A lands at 1,175 and B at 1,165, although B's headline is 80 higher, so the ranking already depends on which lines are counted. On the peptide basis, A's ten 5 mg vials at 82% content hold 41 mg and B's at 90% hold 45 mg. That puts A at 28.7 per milligram of peptide and B at 25.9, so the delivered quote that looked more expensive is about 10% cheaper per milligram. The figures are an arithmetic example, not a price list.",
        ], """<table class="data-table">
<thead><tr><th>Line</th><th>Quote A (EXW)</th><th>Quote B (DAP)</th></tr></thead>
<tbody>
<tr><td>Goods value</td><td>1,000</td><td>1,080</td></tr>
<tr><td>Freight, 8%</td><td>80</td><td>Included</td></tr>
<tr><td>Insurance, 1%</td><td>10</td><td>Included</td></tr>
<tr><td>Duty, 6%</td><td>65.4</td><td>64.8</td></tr>
<tr><td>Brokerage and handling</td><td>20</td><td>20</td></tr>
<tr><td>Landed cost</td><td>1,175.4</td><td>1,164.8</td></tr>
<tr><td>Peptide per pack</td><td>41 mg</td><td>45 mg</td></tr>
<tr><td>Landed per mg peptide</td><td>28.7</td><td>25.9</td></tr>
</tbody></table>"""),
        ("Pricing the testing and documentation scope", [
            "Testing included in a standard COA is not the same scope as a third-party report, and the difference is a cost line. An HPLC purity check, an MS identity confirmation, a water determination or an endotoxin result each consumes sample, laboratory time and calendar time, and each is normally priced per lot. Cost therefore scales with the number of lots, not vials: a ten-vial kit is one lot, while ten single vials may be one lot or ten.",
            "Two buyer-side costs are easy to miss. A sample drawn for testing is material already paid for, so a 5 mg vial consumed from a 5 mg x 10 pack removes a tenth of the pack. A documentation gap closed after delivery costs a repeat test, a second shipment or a delayed study, usually more than the test price. The quotation should state which documents are lot-specific, who performs each test and whether the sample is included.",
        ], """<table class="data-table">
<thead><tr><th>Scope item</th><th>Who performs</th><th>What it consumes</th><th>Quote appearance</th></tr></thead>
<tbody>
<tr><td>Lot COA</td><td>Supplier release</td><td>Release sample</td><td>Included</td></tr>
<tr><td>HPLC and MS recheck</td><td>Third party</td><td>Vial and lead time</td><td>Optional line</td></tr>
<tr><td>Water or assay</td><td>Either</td><td>Sample and analyst time</td><td>Optional line</td></tr>
<tr><td>Method transfer</td><td>Both</td><td>Development time</td><td>Project cost</td></tr>
</tbody></table>"""),
        ("MOQ, fill size and material you cannot use", [
            "MOQ is usually set by synthesis scale, not packing convenience: a resin batch has a minimum, and a small order is priced as a share of that batch. The comparison that matters is the cost of the material the program cannot use. A 10 mg fill against a monthly need of 3 mg leaves 7 mg per vial to store, re-test and eventually discard, so the effective cost per used milligram is the pack price divided by the used fraction, not by the fill.",
            "Fill size also changes handling. Very small fills are harder to weigh and lose a larger share to vial walls and filtration; very large fills force aliquoting, which adds a transfer and a freeze-thaw. Overfill is not free peptide but a tolerance that protects the labelled amount, and a supplier that overfills by 10% is selling 10% more mass under the same label. Match the fill to the experiment unit and state the tolerance in the quotation.",
        ], """<table class="data-table">
<thead><tr><th>Decision</th><th>Cost effect</th><th>Question to ask</th></tr></thead>
<tbody>
<tr><td>MOQ above need</td><td>Unused stock</td><td>Can the batch be split?</td></tr>
<tr><td>Fill above need</td><td>Storage and discard</td><td>What is the fill tolerance?</td></tr>
<tr><td>Fill below need</td><td>Weighing loss</td><td>What is the minimum fill?</td></tr>
<tr><td>Overfill</td><td>More mass, same label</td><td>Is overfill charged?</td></tr>
</tbody></table>"""),
        ("Currency, Incoterm and payment terms", [
            "A price is a number in a currency on a date under a term. Quote currency and validity belong in the comparison. Convert different currencies at one stated rate and record it; ask whether the price is fixed or revisable, because a 30-day validity is a different offer from a 90-day one when approval slips. Payment terms carry a cost too: a letter of credit adds bank charges and documentary work, prepayment ties up cash, and open credit is a risk the seller has priced somewhere. This is not legal advice; confirm the term with the broker and finance team.",
            "Write the Incoterm with a named place, for example DAP followed by the destination, and repeat the same term on the quotation, the invoice and the packing list.",
        ], """<table class="data-table">
<thead><tr><th>Term</th><th>Seller arranges</th><th>Buyer arranges</th><th>Risk passes</th></tr></thead>
<tbody>
<tr><td>EXW</td><td>Making goods available</td><td>Export, freight, import</td><td>At seller premises</td></tr>
<tr><td>FOB</td><td>Export clearance, loading</td><td>Freight, insurance, import</td><td>On board vessel</td></tr>
<tr><td>CIF</td><td>Freight and insurance to port</td><td>Import clearance, duty</td><td>On board vessel</td></tr>
<tr><td>DAP</td><td>Delivery to named place</td><td>Import clearance, duty</td><td>At destination</td></tr>
<tr><td>DDP</td><td>Delivery and import</td><td>Nothing</td><td>At destination</td></tr>
</tbody></table>"""),
        ("Expected cost rather than a risk score", [
            "A three-level risk rating is awkward to compare with a price. Convert it into an expected cost: landed cost per milligram of peptide plus the probability of a defined failure multiplied by the cost of that failure. The failure should be specific, such as a repeat test, a replacement shipment or a two-week delay, and the probability should be a judgement recorded with its reason. If a quote lacks a lot HPLC and MS record, the failure is the cost of obtaining them; if the lot is not confirmed, the failure is a re-order.",
            "The output is a range, not a false precision. At a 50% chance of needing the test, Quote B's expected cost per milligram is level with Quote A; above roughly 49% A is cheaper, below it B is. The assumption that drives the answer is then visible in the table.",
        ], """<table class="data-table">
<thead><tr><th>Item</th><th>Quote A</th><th>Quote B</th></tr></thead>
<tbody>
<tr><td>Landed cost</td><td>1,175</td><td>1,165</td></tr>
<tr><td>Open scope</td><td>None</td><td>Test and sample</td></tr>
<tr><td>Allowance</td><td>0</td><td>140 test + 116 vial</td></tr>
<tr><td>Probability</td><td>Not applicable</td><td>50%</td></tr>
<tr><td>Expected cost</td><td>1,175</td><td>1,293</td></tr>
<tr><td>Per mg peptide</td><td>28.7</td><td>28.7</td></tr>
</tbody></table>"""),
        ("The award record", [
            "The award record lets a later reviewer reconstruct the decision without reopening every quotation. It should carry the comparison basis (fill, net peptide content, currency and rate used, Incoterm), the landed cost per milligram, the scope each quote included and excluded, the risk items with their status, the selected quote, the reason, the approver, the date and the next review trigger. If the selected quote is not the lowest headline, the record should say so and point to the line that changed the ranking.",
            "Keep it with the quotations and lot documents, and update it at repeat order instead of rebuilding it. A page that lists only the winner and the price cannot explain why the other quotes lost.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>What it records</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Basis</td><td>Fill, content, currency, Incoterm</td><td>Reproducibility</td></tr>
<tr><td>Landed cost</td><td>Per mg of peptide</td><td>Comparability</td></tr>
<tr><td>Scope</td><td>Included and excluded items</td><td>Like-for-like</td></tr>
<tr><td>Risk and status</td><td>Open, closed, accepted</td><td>Defensible choice</td></tr>
<tr><td>Decision</td><td>Quote, reason, approver, date</td><td>Audit trail</td></tr>
</tbody></table>"""),
    ]
}
