# -*- coding: utf-8 -*-
"""Additional sections for the peptide RFQ template Research Note.

The tuples follow the shape used by the "sections" entries in notes_batch1.py:

    (heading, [paragraph, ...], table_html_or_None)

The note sets "rich": True, so paragraph strings may carry inline HTML such as
product links; tables are inserted inside a ".table-wrap" container.

Scope note: every product fact below is a catalogue description. Commercial
values appear only as bracketed placeholders, because price, allocated lot and
lead time are the supplier's to state. The scoring weights and the price formula
are templates to be fixed by the buyer before replies are opened. Nothing here
is legal, customs or regulatory advice; Incoterms responsibilities are summarised
so that a quotation can be read, and the governing version and named place should
be confirmed with the parties and the freight forwarder.
"""

EXTRA = {
    "peptide-rfq-template": [
        ("A filled RFQ, field by field", [
            "A blank template does not show where the ambiguity sits. A filled specimen does: the lines below are catalogue descriptions, and every commercial value is a bracketed placeholder, because price, lot and lead time are the supplier's to state.",
            "Read the specimen as a division of labour. The buyer fixes what is knowable before a price exists: identity, pack, quantity, documents, destination, delivery term and deadline. The supplier adds only what it alone can know: SKU, allocated lot, results and price.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Specimen entry</th></tr></thead>
<tbody>
<tr><td>Legal buyer</td><td>[registered entity], tax ID on file, billing country [country]</td></tr>
<tr><td>Line 1</td><td><a href="/products/bpc-157">BPC-157</a>, CAS 137525-51-0, lyophilized powder, 5 mg vial in a 10-vial kit, 3 kits</td></tr>
<tr><td>Line 2</td><td><a href="/products/glow">GLOW</a>, 70 mg per vial (GHK-Cu 50, BPC-157 10, TB-500 10 mg), 10-vial kit</td></tr>
<tr><td>Line 3</td><td><a href="/products/nmn">NMN</a>, CAS 1094-61-7, crystalline powder, 100 g pack, 2 packs</td></tr>
<tr><td>Specification</td><td>At least 99.0 percent by HPLC, water reported, counter-ion identified</td></tr>
<tr><td>Documents</td><td>Lot COA, HPLC chromatogram with method, MS with charge states, SDS</td></tr>
<tr><td>Destination</td><td>[site address, postcode, country]; receiving hours [window]</td></tr>
<tr><td>Incoterm</td><td>DAP [city, country], Incoterms 2020, import clearance by buyer</td></tr>
<tr><td>Timing</td><td>Within [x] weeks of order; partial shipment [acceptable or not]</td></tr>
<tr><td>Validity</td><td>Quote valid to [date], USD, payment [terms]</td></tr>
</tbody></table>"""),
        ("Category-specific fields: peptide is only one case", [
            "The fourteen fields assume the commonest case in this catalogue, a lyophilized peptide in a vial. When the product is something else, the list needs additions that decide whether two replies describe the same material.",
            "NMN and NAD+ show why. Chromatographic purity and assay are different measurements, and a certificate that reports one is not reporting the other.",
        ], """<table class="data-table">
<thead><tr><th>Category</th><th>Add these fields</th><th>Why the field changes the quote</th></tr></thead>
<tbody>
<tr><td>Peptide powder</td><td>Sequence and modification state, counter-ion, water, net peptide content</td><td>Purity is chromatographic; content is what the vial holds</td></tr>
<tr><td>Non-peptide raw material</td><td>Assay by named method, residual solvents, heavy metals, particle size</td><td>Purity and assay are not interchangeable</td></tr>
<tr><td>Blend</td><td>Total fill, component ratio, per-component assay, uniformity result</td><td>Total milligrams say nothing about the ratio</td></tr>
<tr><td>Liquid</td><td>Concentration, volume, buffer and pH, preservative, cold-chain plan</td><td>Mass and volume are different quotations</td></tr>
<tr><td>Bulk</td><td>Net weight per container, container and liner, sampling plan, retest date</td><td>A summary weight hides container variation</td></tr>
</tbody></table>"""),
        ("Liquid, blend and bulk: three formats that break the template", [
            "A liquid quotation is a concentration quotation. A stated mass means nothing without volume and vehicle: a 2 mL vial at 10 mg/mL holds 20 mg before fill tolerance, a 5 mL vial at the same concentration holds 50 mg. Ask for concentration, volume, fill range, buffer, pH, preservative and the cold-chain plan, since packaging, freight and delivery window change with it.",
            "Bulk is a container question as much as a weight question. Two replies can both say one kilogram and differ in whether that is one container or ten, what liner and desiccant sit inside, and whether a retention sample is held. Bulk also moves release testing: a 10 g pack can be sampled once, while a 1 kg pack may need a sampling plan and a homogeneity statement.",
            "A blend is the format most often mis-compared, because the total fill is printed largest. GLOW carries 70 mg per vial, of which GHK-Cu contributes 50 mg and BPC-157 and TB-500 contribute 10 mg each, so a 50 mg GHK-Cu kit and a 70 mg GLOW kit hold the same GHK-Cu but are different products. Compare blends on the component that matters, and ask whether they are dry-blended or co-lyophilized.",
        ], None),
        ("Incoterm, lead time and validity", [
            "Three commercial fields decide whether a quotation can be acted on. EXW leaves export clearance and carriage with the buyer; FCA is the safer general-purpose term, because the seller clears the goods for export and hands them to the buyer's carrier; FOB and CIF are written for sea freight and sit awkwardly on an air shipment; DAP leaves import clearance with the buyer, who must be importer of record; DDP moves clearance and duty to the seller, who then becomes importer of record. The named place must be exact.",
            "Lead time is comparable only when its starting event is named. “Two weeks” can mean from order, cleared payment, lot allocation or quality release, and those dates can sit a month apart. Ask for order-to-dispatch and dispatch-to-delivery separately, and whether the figure assumes an existing lot. A quote without a validity date cannot pass a signature workflow.",
        ], """<table class="data-table">
<thead><tr><th>Term</th><th>Seller delivers</th><th>Buyer handles</th><th>Watch for</th></tr></thead>
<tbody>
<tr><td>EXW</td><td>At the premises, not loaded</td><td>Export clearance, carriage, import</td><td>Buyer files the export declaration</td></tr>
<tr><td>FCA</td><td>Cleared for export to the buyer's carrier</td><td>Main carriage, import</td><td>Named place must be a real handover point</td></tr>
<tr><td>CIP</td><td>To the carrier, freight paid to destination</td><td>Import and duty</td><td>Cover to ICC(A); suits air freight</td></tr>
<tr><td>DAP</td><td>At the named place, ready for unloading</td><td>Import clearance and duty</td><td>Buyer must be importer of record</td></tr>
<tr><td>DPU</td><td>At the named place, unloaded</td><td>Import clearance and duty</td><td>Replaced DAT in 2020</td></tr>
<tr><td>DDP</td><td>At the named place, duty paid</td><td>Unloading only</td><td>Seller is importer of record</td></tr>
</tbody></table>"""),
        ("A documentation checklist for the reply", [
            "Documentation is the part of a quotation most often asserted and least often specified. “COA included” can mean a lot-specific certificate or a catalogue sheet, and that difference is the point of asking.",
            "Tie every document to the lot and the pack, because a record that cannot be tied to the vial is not evidence about the vial; then ask for files, not links, with the revision named.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Must contain</th><th>Frequent gap</th></tr></thead>
<tbody>
<tr><td>Lot COA</td><td>Product, lot, pack, specification against result, method, release date, signatory</td><td>A result with no method</td></tr>
<tr><td>HPLC record</td><td>Column, gradient, wavelength, integration, peak table</td><td>Area percent, no wavelength</td></tr>
<tr><td>MS record</td><td>Ionisation, m/z with charge states, deconvoluted mass, calibrant</td><td>One nominal mass, no spectrum</td></tr>
<tr><td>SDS</td><td>Revision date, composition, transport classification</td><td>Outdated revision</td></tr>
<tr><td>Packing list and invoice</td><td>Pack count, net weight per pack, lot references</td><td>Net weight as a total only</td></tr>
<tr><td>Certificate of origin</td><td>Consignor, consignee, goods description</td><td>Description does not match the invoice</td></tr>
</tbody></table>"""),
        ("Clarification questions that force a specific answer", [
            "A clarification is not a complaint. It is a second, narrower round of the same RFQ, and it works when the questions are numbered and identical across suppliers, so replies can be checked line by line.",
            "Ask for answers in writing and set a reply date. A supplier that answers five of eight questions has named the three it cannot document.",
        ], """<table class="data-table">
<thead><tr><th>Vague reply</th><th>Ask this</th><th>A usable answer states</th></tr></thead>
<tbody>
<tr><td>“Purity 99 percent”</td><td>Which method, wavelength and integration; area percent or content?</td><td>Method identifier and a peak table</td></tr>
<tr><td>“In stock”</td><td>Which lot, which retest date, allocated to this order?</td><td>A lot number and an allocation</td></tr>
<tr><td>“Fast delivery”</td><td>Counted from which event, and does it include quality release?</td><td>Two intervals: dispatch and delivery</td></tr>
<tr><td>“COA included”</td><td>Lot-specific or representative, and does it cover the annex?</td><td>A named document list</td></tr>
<tr><td>“Price per kit”</td><td>Per kit or per vial, how many vials, what fill?</td><td>The pack basis in the same sentence</td></tr>
<tr><td>“Bulk available”</td><td>Net weight per container, container and liner, sampling plan?</td><td>Container-level detail</td></tr>
</tbody></table>"""),
        ("How to score the responses", [
            "Scoring is a second pass over the same replies, in two stages. The first is a gate: identity, pack, documentation, delivery term and validity must each be answered, and a failure is an exclusion, not a low score. Gate the replies before any price is opened.",
            "The second stage is weighted. A workable weighting is technical compliance 30, documentation 25, delivery 20 and commercial terms 25, each scored zero to five and converted to points as weight times score divided by five. Price enters after normalisation, as five times the lowest normalised price divided by the quoted price, with kits normalised per milligram of fill and blends per component.",
            "Record the score, the evidence reference and the reason for every exclusion, and compare totals only within equal scope. Fix the weights before replies are opened: changing one afterwards turns a score into a justification. If the top two are close, break the tie on documentation and lead time, not on price.",
        ], """<table class="data-table">
<thead><tr><th>Criterion</th><th>Weight</th><th>Full marks when</th></tr></thead>
<tbody>
<tr><td>Technical compliance</td><td>30</td><td>Identity, form, pack and specification confirmed in writing</td></tr>
<tr><td>Documentation</td><td>25</td><td>Annex answered document by document, lot-specific</td></tr>
<tr><td>Delivery</td><td>20</td><td>Both intervals stated; release queue addressed</td></tr>
<tr><td>Commercial</td><td>25</td><td>Delivered, normalised, valid to a date, currency stated</td></tr>
<tr><td>Total</td><td>100</td><td>All gates passed</td></tr>
</tbody></table>"""),
    ],
}
