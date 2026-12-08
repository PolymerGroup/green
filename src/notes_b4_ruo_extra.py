# -*- coding: utf-8 -*-
"""B4 extension: label, claim and responsibility sections for the RUO note.

Content is data only; notes.py renders it. Kept in a separate module so the
research-use-only article in notes_batch1.py is not modified.

The base article establishes that research-use-only is a use restriction, where
the statement should appear and how a buyer can review it. These sections add
the parts the base article only names: a matrix that scores every surface a claim
appears on, a division of obligation between buyer and supplier, the categories
in which destinations differ without naming any national rule, the boundary
between research use and cosmetic, food or medicinal use, the documentary red
flags specific to a use restriction, and the distributor and marketplace chain.

Nothing here is legal, customs or regulatory advice. It describes questions a
buyer can put in writing and records it can keep.
"""

EXTRA = {
    "research-use-only-compliance": [
        ("A label and claim audit matrix", [
            "A claims review is easier to defend as a matrix than as a reading. List every surface that carries a statement about the product: the page title, the meta description, an image caption or alt text, a downloadable leaflet, a social post, the quotation line, the invoice description and the label. Score each surface against the same five tests: one claim can appear in six places and be acceptable in only two.",
            "The tests are presence, specificity, substantiation, consistency and placement. Presence asks whether the restriction is on that surface at all. Specificity asks whether it names a restriction rather than a vague 'for research'. Substantiation asks whether a quality claim is tied to a lot document. Consistency asks whether every surface says the same thing. Placement asks whether a reader meets the restriction before the claim. A surface that passes four tests and fails consistency is still a finding.",
        ], """<table class="data-table">
<thead><tr><th>Surface</th><th>What to capture</th><th>Fail signal</th><th>Action</th></tr></thead>
<tbody>
<tr><td>Page title and meta</td><td>Search and sharing wording</td><td>A benefit claim</td><td>New title</td></tr>
<tr><td>Product copy</td><td>Claims and hedges</td><td>Dosing or outcome language</td><td>Compliance review</td></tr>
<tr><td>Alt text and captions</td><td>Text on the image</td><td>Claim the copy avoided</td><td>Correct the source</td></tr>
<tr><td>Leaflet or PDF</td><td>The file and its date</td><td>Undated or superseded</td><td>Current file</td></tr>
<tr><td>Quotation and invoice</td><td>The line description</td><td>No use restriction</td><td>Written terms</td></tr>
<tr><td>Label</td><td>The pack as received</td><td>Missing or unreadable</td><td>Hold pack</td></tr>
</tbody></table>"""),

        ("Who carries which obligation", [
            "The use statement is shared language, but the obligations behind it are not. The supplier controls what it publishes and what it puts on the pack: wording, product description, lot documents and the claims in its own marketing. The buyer controls the intended use, the destination, the approvals, storage after receipt and every statement it makes downstream. A supplier cannot authorise a use the destination prohibits, and a buyer cannot cure a misleading label by accepting terms of sale.",
            "The shared zone is where most disputes start. Both parties repeat the restriction, and both are responsible for the version the buyer relies on. If the purchase order says research use and the invoice says nothing, the file rests on an omission. Write the restriction into both documents and keep the acknowledgement with the order.",
        ], """<table class="data-table">
<thead><tr><th>Item</th><th>Supplier</th><th>Buyer</th></tr></thead>
<tbody>
<tr><td>Statement on the pack</td><td>Sets and prints it</td><td>Checks it on receipt</td></tr>
<tr><td>Claims in marketing</td><td>Owns the wording</td><td>Does not repeat them</td></tr>
<tr><td>Destination legality</td><td>No authority</td><td>Confirms with broker</td></tr>
<tr><td>Permit or licence</td><td>Provides product data</td><td>Applies for and holds it</td></tr>
<tr><td>Institutional approval</td><td>Not involved</td><td>Obtains and records it</td></tr>
<tr><td>Storage after receipt</td><td>States the condition</td><td>Maintains and logs it</td></tr>
<tr><td>Resale or relabelling</td><td>Not authorised by the sale</td><td>Owns the new label and claim</td></tr>
</tbody></table>"""),

        ("Jurisdiction differences, at a high level", [
            "The same vial can be an ordinary laboratory reagent in one destination and a controlled import in another. What changes is not the research-use statement but the classification the destination applies. Some systems classify by ingredient or molecular family, some by the claim made for the product, some by the end use declared at import, and some by a combination of the three. A label that says research-use-only does not settle that classification, and it neither grants nor removes permission to import.",
            "Three questions expose most of the difference. Does the destination require a permit, licence or prior authorisation for this material, and who applies for it? Does it regulate the claim separately from the product, so that the same vial is described one way in an advertisement and another way in a customs declaration? Does the purchaser need an institutional or professional authorisation to hold it? The answers come from the importer of record and the broker, not from the supplier's website.",
            "A supplier that ships to many countries is not evidence that a particular shipment will clear. Ask for the invoice description, the customs code, the SDS and the lot record, then have the broker confirm the destination's requirements before ordering. The <a href=\"/researchnotes/import-documentation-research-peptides\">import documentation note</a> covers the paperwork in more detail.",
        ]),

        ("The cosmetic, food and drug boundary", [
            "The boundary is set by intended use and by the claim, not by the molecule's name. A peptide evaluated in a prototype is a research material; once the prototype is offered for sale as a cosmetic, the obligations that attach to a cosmetic apply to the product and its claims, and the research-use label on the raw material does not travel with it. A use restriction cannot substitute for the approvals the finished category requires.",
            "Three signals move a product across a boundary: a claim about appearance or the body, a claim about ingestion or nutrition, and a claim about treating, preventing or curing a condition. An appearance claim points toward cosmetic use, an ingestion claim toward food, and a therapeutic claim toward a medicine. A page that mixes them has left the research framing.",
            "The buyer's practical question is which category the buyer's output will belong to, not which category the raw material belongs to. That answer decides the safety file, the ingredient review, the labelling and the claims the buyer must support. For a cosmetic prototype the buyer needs the formulation and safety work a cosmetic requires; for a food or a medicine, the research material is the wrong starting point.",
        ]),

        ("Documentation red flags", [
            "Some research-use files are complete on paper but weak in the same few places. The statement appears only in the site footer and never on the pack. The label says not for human consumption while the page says not for human use: the two are different scopes. The invoice description omits the use restriction. Each is a wording problem with a documentary consequence: it becomes unclear which statement the buyer accepted.",
            "A second group concerns where a document came from rather than what it says. A certificate that reproduces the catalogue specification exactly on every lot, a label image with no visible lot code, an SDS that names a different salt or product, and a page whose claims change between visits all suggest a file assembled for the sale rather than recorded from the batch. Ask for the record tied to the lot and keep a dated copy.",
        ], """<table class="data-table">
<thead><tr><th>Red flag</th><th>Why it matters</th><th>Request</th></tr></thead>
<tbody>
<tr><td>Statement only in the footer</td><td>It may not bind the pack</td><td>Label artwork and pack photo</td></tr>
<tr><td>Two different use statements</td><td>The scope is ambiguous</td><td>One governing wording</td></tr>
<tr><td>Grade on the quote, not the COA</td><td>A borrowed claim</td><td>Lot specification and result</td></tr>
<tr><td>Invoice omits the restriction</td><td>The record is silent</td><td>Corrected invoice or order term</td></tr>
<tr><td>SDS names another product</td><td>The safety file may be wrong</td><td>SDS matched to lot and salt</td></tr>
</tbody></table>"""),

        ("Distributors, marketplaces and resellers", [
            "In a marketplace sale, the entity that answers the compliance question is often not the entity that made the material. The listing may be run by a reseller, the label printed by a distributor, and the COA issued by a third party. The use statement can survive that chain or be dropped at the first relabel. Before ordering, establish three facts: who prints the label, who holds the batch record, and who answers a complaint about the lot.",
            "Relabelling and repacking are where traceability is most often lost. A distributor that splits a kit into single vials, or relabels over the manufacturer's, creates a new container identity. If the lot code is not carried across and the use statement is not reproduced, the pack no longer matches the COA. Ask for written confirmation that the pack lot code is the manufacturer's, and for the artwork the reseller will apply.",
            "Listings also drift. The same brand can be sold through several storefronts with different copy, one of which makes a claim the others avoid. Save the listing as it appeared on the order date, and treat one that cannot be tied to a named seller, a lot and documents as a lead rather than a supplier. Ask a reseller whether it holds written authority to sell the material and can pass a complaint to the party that released the lot.",
        ]),
    ],
}
