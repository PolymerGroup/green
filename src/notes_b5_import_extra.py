# -*- coding: utf-8 -*-
"""B5 extension: import-documentation-research-peptides.

The base article lives in notes_batch2.py (BATCH2), not notes_batch1.py.
Wire this module after BATCH2 is defined, for example:

    from notes_b5_import_extra import EXTRA as B5_IMPORT_EXTRA
    for _slug, _sections in B5_IMPORT_EXTRA.items():
        BATCH2[_slug]["sections"].extend(_sections)

The base article establishes the document chain, the pre-shipment checklist and
the broker's role. These sections add the line-level reconciliation a broker
performs, classification questions phrased for a written answer, the Incoterm
handover, a portable broker mandate, the boundary between COA and SDS, the
destination gaps that surface on arrival, and a worked packet with one mismatch.

Nothing here is legal, customs or tax advice, and no tariff code or national rule
is stated. It records questions a buyer can put in writing and documents a file
can hold.
"""

EXTRA = {
    "import-documentation-research-peptides": [
        ("Invoice and packing list: the reconciliation a broker performs", [
            "A broker reads the invoice and packing list line by line, not as totals. Lines can disagree while the totals agree: a sample vial added to a carton, a backordered item removed after the invoice was issued, or a discount applied to the total but not to the unit price. When a line changes, ask for a reissued invoice, not a credit note.",
            "The description should match the COA and label, including form and pack size. “Peptide, 5 mg” is weaker than “BPC-157, lyophilized powder, 5 mg per vial, lot number”. Value is separate from price: ask the broker whether freight, insurance or a discount must be shown separately.",
        ], """<table class="data-table">
<thead><tr><th>Invoice or packing-list field</th><th>Reconcile against</th><th>Question to ask</th></tr></thead>
<tbody>
<tr><td>Line description</td><td>COA and label</td><td>Is this the same identity?</td></tr>
<tr><td>Quantity</td><td>Packing list and PO</td><td>Was the order split or short-shipped?</td></tr>
<tr><td>Carton count</td><td>Air waybill</td><td>Which list is current?</td></tr>
<tr><td>Net and gross weight</td><td>Carrier booking</td><td>Does net exclude packaging?</td></tr>
</tbody></table>"""),

        ("HS classification: questions to put in writing", [
            "Classification depends on what the product is, what it contains, its form and purity, and the use declared at import. Two vials with the same peptide name can be treated differently when one is presented as a research reagent and the other as a cosmetic ingredient or a medicine. The supplier can describe the material; the destination decides how it is classified.",
            "Ask the broker four questions in writing. Which facts drive the heading? Does the salt, counter-ion or purity change it? Does the pack size or presentation matter? Is there a prior ruling or entry for the same product? Add a fifth: what would change the answer? A code printed by the supplier is a suggestion, not a classification.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Why it changes the answer</th><th>Who can answer</th></tr></thead>
<tbody>
<tr><td>Identity and sequence</td><td>Names the material</td><td>Supplier</td></tr>
<tr><td>Salt and counter-ion</td><td>Describes a different substance</td><td>Supplier / COA</td></tr>
<tr><td>Purity and grade</td><td>Separates reagent from other grades</td><td>Supplier / buyer</td></tr>
<tr><td>Declared use</td><td>Some systems classify by use</td><td>Buyer / broker</td></tr>
<tr><td>Prior ruling</td><td>Shows how the destination treated it</td><td>Broker / authority</td></tr>
</tbody></table>"""),

        ("Incoterms: where the handover changes the documents", [
            "An Incoterm names a point where risk and cost pass. EXW leaves the goods at the seller's premises and puts export and carriage on the buyer. FCA hands them to the buyer's carrier. CPT and CIP have the seller pay carriage, with risk passing at the first carrier; CIP adds an insurance obligation. DAP delivers at the named place with import clearance still on the buyer. DDP puts delivery and import clearance on the seller.",
            "The named place matters as much as the three letters. “DAP” alone is incomplete; “DAP, Chicago O'Hare” is a term. A DDP quote can fail at the border if the seller has no importer of record or tax registration in the destination, so ask how the seller will clear before accepting it. Write the term into the quotation, invoice and broker mandate.",
        ], """<table class="data-table">
<thead><tr><th>Term</th><th>Seller's main task</th><th>Buyer's main task</th><th>Document to expect</th></tr></thead>
<tbody>
<tr><td>EXW</td><td>Make goods available</td><td>Export, carriage, import</td><td>Collection receipt</td></tr>
<tr><td>FCA</td><td>Deliver to named carrier</td><td>Main carriage, import</td><td>Handover receipt</td></tr>
<tr><td>CIP</td><td>Pay carriage and insurance</td><td>Import clearance</td><td>Insurance certificate</td></tr>
<tr><td>DAP</td><td>Deliver at named place</td><td>Import clearance and duty</td><td>Arrival notice</td></tr>
<tr><td>DDP</td><td>Deliver cleared</td><td>Receive</td><td>Entry record</td></tr>
</tbody></table>"""),

        ("Broker instructions that survive a shift change", [
            "The broker acts for the importer, so the mandate should come from the importer and say so. Include the legal importer name and registration, the purchase order and invoice numbers, the description to be used, the value and currency, the country of origin, the Incoterm and named place, any permit reference, the declared use, and a named person who can answer within the clearance window.",
            "State what the broker must not do. Do not substitute a different description to obtain release, split an entry without asking, reuse a code from an earlier shipment, or release goods to a third party without written approval. These are boundaries that make the agent's work reviewable, not accusations.",
        ], """<table class="data-table">
<thead><tr><th>Mandate field</th><th>What to write</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Importer of record</td><td>Legal name and identifier</td><td>The broker acts for this party</td></tr>
<tr><td>Invoice and PO</td><td>Numbers, dates, values</td><td>Ties the entry to the order</td></tr>
<tr><td>Description</td><td>Exact wording</td><td>Prevents drift between documents</td></tr>
<tr><td>Permit</td><td>Number and expiry</td><td>Release may depend on it</td></tr>
<tr><td>Contacts</td><td>Named person and hours</td><td>A hold needs an answer</td></tr>
</tbody></table>"""),

        ("The COA and SDS file: what each document can answer", [
            "A broker usually needs the commercial documents, not the chromatogram. The COA belongs in the importer's technical file; the SDS also supports the carrier's acceptance check and any authority request. Keep a lot-specific COA and an SDS that names the same product, salt and form. An SDS for a different salt is a safety document for a different material.",
            "Check the SDS revision date and whether the destination expects a particular language. Check that the product identifier matches the invoice and that the transport information matches how the goods are packed and declared. If the SDS says the material is not regulated but the carrier asks for a dangerous-goods declaration, resolve the difference before booking. The COA answers identity and lot; the SDS answers handling; neither answers whether import is permitted.",
        ], """<table class="data-table">
<thead><tr><th>Document</th><th>Answers</th><th>Does not answer</th></tr></thead>
<tbody>
<tr><td>COA</td><td>Identity, lot, tested values</td><td>Import eligibility</td></tr>
<tr><td>SDS</td><td>Hazards, handling, transport</td><td>Product quality</td></tr>
<tr><td>Specification</td><td>What was ordered</td><td>What was shipped</td></tr>
<tr><td>Invoice</td><td>Value and sale terms</td><td>Technical identity</td></tr>
</tbody></table>"""),

        ("Destination gaps that appear after arrival", [
            "Most destination requirements can be found before booking if someone asks. The categories repeat even when the rules differ: a permit or licence for the product or the importer, a restricted or prohibited list, a labelling or language requirement, a tax or importer registration, an institutional authorisation for the receiving laboratory, and a carrier restriction on the material or pack.",
            "Put each category to the broker as a yes-or-no question and ask which document answers it. “Does this importer need a permit for this product?” is answerable. “Is this allowed?” is not. Record the date and the person who answered. If the answer depends on the declared use, put the use in the mandate so the answer and the entry describe the same thing.",
        ], """<table class="data-table">
<thead><tr><th>Gap</th><th>Question</th><th>Evidence to file</th></tr></thead>
<tbody>
<tr><td>Permit or licence</td><td>Does the product or importer need one?</td><td>Permit number and scope</td></tr>
<tr><td>Restricted list</td><td>Is the product or quantity restricted?</td><td>Written broker answer</td></tr>
<tr><td>Labelling</td><td>What must appear on the pack?</td><td>Approved label text</td></tr>
<tr><td>Registration</td><td>Must the importer be registered?</td><td>Registration record</td></tr>
<tr><td>Carrier</td><td>Will the carrier accept this pack?</td><td>Booking confirmation</td></tr>
</tbody></table>"""),

        ("A worked import packet: three vials and one mismatch", [
            "A laboratory orders three vials of a lyophilized peptide, 5 mg each, CIP to a named airport. The invoice shows three lines at the unit price. The packing list shows one carton, net 15 mg and gross 240 g. The COA names the lot and the acetate salt. The SDS names the same product but a different salt. The mandate names the importer, invoice, research use and CIP place.",
            "The mismatch is the salt on the SDS. It does not change the invoice value, but it changes the material described in the safety file. The importer asks for an SDS that matches the lot or a written statement that the SDS covers the salt as supplied. The supplier reissues it. The broker confirms the description and the classification facts in writing, and the entry proceeds on the corrected file.",
            "Index the packet: quote and order, invoice, packing list, air waybill, COA, SDS, broker mandate, the broker's classification note, any permit and the entry number. A colleague who did not build the file should answer four questions from it: what was bought, what was shipped, who cleared it and what was declared. If any answer needs an email, the file is not finished.",
        ], """<table class="data-table">
<thead><tr><th>Packet item</th><th>Present</th><th>Note</th></tr></thead>
<tbody>
<tr><td>Quote and order</td><td>Yes</td><td>CIP place named</td></tr>
<tr><td>Invoice and packing list</td><td>Yes</td><td>Three lines, one carton</td></tr>
<tr><td>COA</td><td>Yes</td><td>Lot and salt stated</td></tr>
<tr><td>SDS</td><td>Reissued</td><td>Matches the lot salt</td></tr>
<tr><td>Broker mandate</td><td>Yes</td><td>Importer and use stated</td></tr>
<tr><td>Entry record</td><td>After release</td><td>Filed with the batch</td></tr>
</tbody></table>"""),
    ],
}
