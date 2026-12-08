# -*- coding: utf-8 -*-
"""B7 extension: jurisdiction, import, labelling and responsibility questions.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here, and the companion
analytical sections live in notes_b7_cbd_a.py. This module carries the trade and
documentation half of the same note: how to frame a jurisdiction question
without answering it, what to ask a customs broker, where a label stops and a
claim begins, how responsibility splits between buyer and supplier, and a
constructed review of a document pack.

The note deliberately asserts no legal position. It does not state what any
country, state or region permits, requires or prohibits, and it names no statute,
authority or threshold. Its subject is the question a buyer has to put to local
advisers and the evidence a supplier can supply in support of that review.

The document review in the last sections is constructed. Names, identifiers,
quantities and figures are invented to make the method visible; they are not
records from any supplier, buyer or shipment. Nothing here is legal advice.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, so it
is already present in NOTE_BY_SLUG when the extension modules are imported):

    from notes_b7_cbd_b import EXTRA as B7_CBD_B_EXTRA
    for _slug, _sections in B7_CBD_B_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "cbd-isolate-jurisdiction": [
        ("Classification is the first jurisdiction question", [
            "Cannabidiol sits at the meeting point of several regulatory vocabularies, and the first jurisdiction question is which vocabulary the destination applies to a particular consignment. Is the material treated as a controlled substance, a medicine, a food or novel food ingredient, a cosmetic ingredient, a research chemical, or something else? The answer may depend on total THC content, the use stated by the consignor, the licence or registration status of the recipient, the pack size or the physical form. None of these can be settled from a catalogue page, and a statement about CBD in one country does not transfer to another.",
            "The discipline is to write the question rather than the answer. The buyer's adviser characterises the material for the destination; the supplier describes the material itself: identity, cannabinoid profile including total THC, origin, process and intended research use. A supplier who volunteers that a shipment is legal in the destination has moved beyond its evidence, and a buyer who asks a supplier to interpret a permit has asked the wrong party. The useful output is a list of questions with named owners, not a reassurance.",
        ], None),
        ("What a jurisdiction check has to produce", [
            "A jurisdiction check worth keeping produces four things. First, a written characterisation of the material for the destination, tied to the material and the stated use. Second, the permission, registration or notification the recipient needs before import, if any, and who issues it. Third, the document set the destination asks for at entry and which party issues each item. Fourth, any condition attached to possession, storage, labelling, reporting or disposal that the buyer would have to meet after delivery.",
            "Each output should be dated, attributable and specific to the destination, the importer and the intended use. A general email saying a material is fine is not a permit, and a screenshot of another company's authorisation is not the buyer's authorisation. Where an answer is conditional, the condition belongs in the record: \"permitted under an institutional licence\" is a different answer from \"permitted\", and only the first tells the buyer what to arrange before the shipment is booked.",
        ], None),
        ("Import, customs and the broker", [
            "The customs broker is the party most shipments depend on and the one most often asked the wrong question. Put the questions in writing and ask for written answers. Which tariff classification applies to this exact material and pack, and does it match the description on the commercial invoice? Which documents does the destination ask for at entry, in what form and from which issuer? Who is the importer of record, and who carries duty, tax, storage and demurrage if the consignment is held? What is the release, return or destruction process if an authority detains it, and who may speak to that authority?",
            "Two further questions expose gaps. Does the broker's engagement cover this material, or only general freight, since a broker who clears ordinary goods may decline a controlled or pharmaceutical consignment? Is the answer drawn from the destination's published tariff and authority guidance, or from experience with a similar shipment? Experience is a lead, not a determination. A broker classifies and clears; it does not replace legal advice, and an informal assurance is an opinion with a name and a date, not clearance.",
        ], None),
        ("Label and claim boundaries", [
            "The label on a research material carries a narrow set of statements: product identity, lot, fill or pack configuration, storage condition, a research-use-only statement, the supplier's identity and the hazard statements the safety data sheet explains. The boundaries are easiest to see in what a label should not do. It should not imply therapeutic benefit, consumer use or legality. A label that says food grade, asserts legality, or claims approval invites a claim the buyer cannot verify and the supplier may not be able to support with lot evidence.",
            "Label, certificate and safety data sheet have different jobs and should agree on identity and lot. A certificate of analysis is not a label, a label is not an import permit, and a safety data sheet describes hazards rather than permission. Before approving artwork, ask who wrote each claim, what evidence sits behind it, whether the stated use matches the invoice description and the research purpose, and which destination-specific fields the adviser has requested, such as an importer name, a local language or a permit reference. A research-use-only statement is a use statement; on its own it does not determine how the material is classified.",
        ], None),
        ("Buyer and supplier responsibilities", [
            "Responsibility divides more cleanly than the marketing suggests. The buyer owns the destination characterisation, the application for any permission, the role of importer of record, the end use, receipt inspection, storage after delivery and the instruction of local counsel. The supplier owns material identity, lot-specific analysis, truthful description, shipping documents that agree with the material, packing and custody up to the agreed delivery point, and disclosure of restrictions it knows apply to the product. Both own document consistency. Neither owns the other's legal determination.",
            "The difficult cases sit on the seam. If a consignment is held, the buyer instructs the broker and decides whether to contest, return or abandon; the supplier supplies records and does not guarantee release. If the buyer's adviser requests a label change, the buyer approves the local text while the supplier confirms that the underlying identity and use statements remain accurate. A supplier may say what it has seen at a destination; it should not present that experience as the buyer's permission.",
        ], """<table class="data-table">
<thead><tr><th>Task</th><th>Buyer</th><th>Supplier</th></tr></thead>
<tbody>
<tr><td>Destination classification</td><td>Obtains advice</td><td>Supplies material facts</td></tr>
<tr><td>Import permission</td><td>Applies where required</td><td>Provides supporting documents</td></tr>
<tr><td>Importer of record</td><td>Named or appointed</td><td>Ships to that importer</td></tr>
<tr><td>Hold or detention</td><td>Instructs the broker</td><td>Provides records</td></tr>
</tbody></table>"""),
        ("A worked document review, constructed", [
            "The review below is constructed. The names, identifiers and figures are invented and are not a record from any supplier, buyer or real shipment. A buyer in a fictional destination receives a quotation for 25 g of CBD isolate and requests the document pack: invoice, packing list, certificate of analysis, safety data sheet, certificate of origin and the broker's email.",
            "Identity is checked first. The invoice describes CBD isolate at 99 percent; the certificate reports cannabidiol at 99.1 percent by area; the label states the same product and lot but no purity figure. They are compatible, but the purity figure has no stated basis, so the buyer asks whether it is area percent or potency by mass. Quantity is the second check: the invoice declares 25.0 g and the packing list 24.8 g net, a difference of 0.2 g, or 0.8 percent of the invoiced mass. The buyer asks which figure will govern receipt. The packing list has no lot number, although the certificate and label carry CBD-2411-14.",
            "The certificate reports total THC at 0.08 percent without saying whether the figure includes the acid form or is calculated on a dry basis, so the method is requested. The certificate of origin names a consignor different from the invoice seller, so the exporter is queried. The quotation and the broker's note show different tariff classifications, and the broker is asked to reconcile them.",
            "The label carries no importer name or destination-language text, although the buyer's adviser asked for both; those are returned as buyer requirements rather than supplier defects. The pack contains no end-use statement, and whether one is needed is a question for the broker. The review ends with a written query list, not a rejection: the documents describe the material adequately and are incomplete for entry.",
        ], None),
        ("Recording questions and answers", [
            "Keep a jurisdiction file per destination. For each question record what was asked, who answered, the date, the document or guidance relied on, whether the answer was consignment-specific or general, and what remains open. Keep written answers in the version current at the shipment, because requirements change and last year's file is evidence of last year's answer. When the adviser, the broker and an authority disagree, the buyer decides which answer governs and records that decision with its reasoning.",
            "This note supplies the questions; it does not answer them for any destination. Nothing here is legal advice, and no statement describes what any country permits, requires or prohibits. A supplier can support the review with facts, lot documents and consistent paperwork. It cannot supply the buyer's legal position, and a document pack should never be read as though it did.",
        ], None),
    ]
}
