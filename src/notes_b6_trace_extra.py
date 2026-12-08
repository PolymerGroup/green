# -*- coding: utf-8 -*-
"""B6 extension: traceability mechanics for the peptide batch traceability note.

Content only; notes.py renders it. The base article for this slug lives in
EXTRA_NOTES (notes_extra.py), so that file is not modified. Each entry follows
the (heading, paragraphs, table-or-None) shape used by note_body(); the
paragraphs are plain text because the base note is not flagged rich, while the
optional table string is inserted as raw markup.

The worked trace, identifiers, dates and quantities below are constructed
illustrations chosen to make the arithmetic visible. They are not records from
any supplier or lot. Nothing here is legal advice, and no statement should be
read as a regulatory requirement.

Wiring, once the parent updates notes.py:

    from notes_b6_trace_extra import EXTRA as B6_TRACE_EXTRA
    for _slug, _sections in B6_TRACE_EXTRA.items():
        for _note in NOTES:
            if _note["slug"] == _slug:
                _note["sections"].extend(_sections)
"""

EXTRA = {
    "peptide-batch-traceability": [
        ("What a lot number has to answer", [
            "Traceability is often described as producing a certificate for a lot. A lot identifier should answer three questions: what the material is, where it came from and where it went. The first is identification, the second genealogy, the third distribution, and a supplier can satisfy one and fail the others.",
            "Backward trace follows a pack to its parents: fill lot, bulk lot, purification pool, synthesis lot and raw materials. Forward trace follows a lot to its children: packs, distributors and customers. Genealogy records the parent-child links; chain of custody records who held the material between events.",
            "The practical test is retrieval. Name a lot the supplier did not choose, ask for the complete record set, and measure the time and the gaps. A dossier assembled for a visit proves that someone can prepare a dossier; a system proves an unfamiliar clerk can find the same lot another day.",
        ], None),

        ("Lot genealogy is a graph, not a list", [
            "A lot code is an address: it must be unique and stable. Codes commonly combine a product abbreviation, a site code, a date fragment and a sequence. The date alone is not enough: two lots can be made in one day, and a code that rolls over at year end can be reused. The procedure should define the structure, who assigns the code, and what happens when a site or contract manufacturer changes.",
            "Genealogy records nodes and edges. Nodes are lots: raw material, synthesis, crude, pool, bulk, fill or kit. Edges are consumptions, and the quantity on the edge separates genealogy from an assertion. A link without an amount cannot be reconciled, and reconciliation is how a buyer knows the tree is complete.",
            "Splitting turns one bulk lot into several fill lots, so an upward trace branches. Pooling merges several pools into one bulk, so a downward trace reaches every contributing synthesis. A bulk record that hides a pool is the most common way genealogy is lost: the fill record looks clean while one parent disappears.",
        ], """<table class="data-table">
<thead><tr><th>Stage</th><th>Example identifier</th><th>Parent recorded</th><th>Quantity on the link</th></tr></thead>
<tbody>
<tr><td>Raw material</td><td>Vendor lot plus receipt</td><td>Supplier certificate</td><td>Mass or volume received</td></tr>
<tr><td>Synthesis</td><td>SYN-YYMM-NN</td><td>Resin and amino acid lots</td><td>Millimoles of scale</td></tr>
<tr><td>Crude</td><td>CR-YYMM-NN</td><td>Synthesis lot</td><td>Grams of crude</td></tr>
<tr><td>Pool</td><td>PUR-YYMM-NN</td><td>One or more crude lots</td><td>Grams loaded and recovered</td></tr>
<tr><td>Bulk</td><td>BULK-YYMM-NN</td><td>Pool or pools blended</td><td>Grams pooled</td></tr>
<tr><td>Fill</td><td>L-YYMM-X</td><td>Bulk lot</td><td>Grams dispensed and vials filled</td></tr>
</tbody></table>"""),

        ("Records along the chain: material, synthesis, purification, fill", [
            "The chain begins with raw materials. Resin grade and substitution, protected amino acid lots, coupling reagents, base, solvents, cleavage acid, and the vial, stopper, cap and label stock all enter the genealogy. A critical material list should name the materials whose variation could change identity, purity or fill, and those should be captured by lot at dispensing, not only at receipt.",
            "Each entry should show the vendor, vendor lot, receipt date, expiry or retest date, storage location, quantity dispensed, and the dispenser and verifier. The vendor certificate describes the vendor's lot; it does not prove that the drum in the warehouse is that lot. An identity check at receipt closes the gap.",
            "The synthesis record fixes the scale, resin loading, equivalents, coupling and deprotection times, wash protocol, temperature and program version. In-process checks are the evidence that the cycles behaved: a Kaiser or ninhydrin test for free amine, chloranil for difficult sequences, and a recorded decision to couple again, cap or proceed. Capping terminates failure sequences so they do not carry into the next cycle. Deviations belong in the same record: an abbreviated coupling, a temperature excursion or a batch split across two reactors changes how the lot should be read, and the disposition should name the decision maker.",
            "Cleavage, precipitation and drying produce the crude, whose mass and purity are the first quantitative bridge to purification. Purification is a fractionation: the record should name the column and its lot, the load, the gradient, the fraction analysis and the pooling rule. Lyophilization adds the cycle identifier, shelf temperature, vacuum, endpoint, appearance and residual moisture.",
            "The fill record converts bulk into units. It names the bulk lot, fill date, line, target fill, check weights, vial count, rejects and mass reconciliation. The target fill is usually above the label claim. Overage is not a substitute for a content assay, and the claim and the fill target should both appear in the record.",
        ], None),

        ("Label and certificate linkage", [
            "The label, the certificate and the batch record should agree on the same identifiers: product name and code, lot, fill mass, storage statement and research-use statement. The certificate should also name the specification revision it was released against. A certificate that is correct for the bulk lot but silent on the fill lot leaves the pack dependent on an inference.",
            "Revision control is part of the link. Certificates are reissued when a transcription error is corrected or a test is added, and the record should show which revision applied at release and what changed. A buyer holding revision 1 and receiving revision 2 without a change note cannot tell whether the result changed or only the paper.",
            "Labels are controlled documents. The artwork part number and revision, proof approval, printer identity and issuance log connect the physical label to the approved text. The damaging error is not a typo; it is a correct-looking label from the previous revision applied to a lot released under the new one.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Label</th><th>Certificate</th><th>Batch record</th></tr></thead>
<tbody>
<tr><td>Product and code</td><td>Printed</td><td>Header</td><td>Synthesis specification</td></tr>
<tr><td>Lot</td><td>Printed</td><td>Header</td><td>Lot assignment</td></tr>
<tr><td>Fill mass</td><td>Printed</td><td>Where stated</td><td>Target and check weights</td></tr>
<tr><td>Use statement</td><td>Printed</td><td>Where stated</td><td>Specification</td></tr>
<tr><td>Revision</td><td>Artwork revision</td><td>Certificate revision</td><td>Specification revision</td></tr>
</tbody></table>"""),

        ("Chain of custody from release to receipt", [
            "Chain of custody records possession: who held the material, where, when and in what condition. For a commercial lot the events are release, warehouse, pick and pack, courier, customs and receipt, each with a date, location, handler and condition check. The record need not be elaborate, but it should be continuous; a gap is a period in which the history is unknown.",
            "Tamper evidence makes the gap visible. A seal number recorded at packing and checked at receipt turns an assumption into an observation, and a broken seal is a custody break even when the vials look intact. Temperature data needs interpretation, not just collection: the logger shows the excursion, and the stability data shows whether it mattered. For a third-party sample, custody is the same problem at smaller scale: seal, accession, storage and who opened the container.",
        ], None),

        ("Supplier change restarts the trace", [
            "A supplier change is any change to inputs, process, equipment, site or method that could alter the lot: a new synthesis site or scale, resin or amino acid source, column chemistry, lyophilization cycle, fill line or contract filler, label printer, contract laboratory, specification or method. The change procedure should classify each as prior approval or notification, and an unclassifiable change should default to prior approval.",
            "Comparability is the evidence that the change did not alter the material, built from side-by-side lots: identity by mass, purity by the same method, impurity profile, water, counter-ion, appearance and fill weight. A method change needs a bridging study, and a site change restarts the equipment and personnel links. A supplier that reports only the post-change result has shown conformance, not comparability.",
            "Codes should make change visible. A new site, line or process step should generate a new lot code or a documented suffix, and codes should never be recycled. If the code does not encode the site, a cross-reference table should. Invisible changes do the most damage: a new certificate template, a method code that means a different column, a limit moved without a revision.",
        ], None),

        ("Recall and withdrawal: a constructed scenario", [
            "The scenario is constructed; it is not a record from any supplier. A distributor reports that vials labelled 10 mg arrived with a certificate that states 5 mg. The first step is containment: quarantine the packs in hand, retrieve the fill record, label issuance log and certificate history, and establish which document is wrong before deciding what the material is.",
            "Scope is a genealogy question. Every pack from the fill lot is in scope, as are adjacent fill lots that used the same label stock and any lot sharing the bulk parent. If the bulk was pooled, every fill lot from that bulk is in scope. The backward trace checks raw materials and synthesis for a second explanation; the forward trace lists every distributor, laboratory and direct customer.",
            "The assessment tests physical evidence: retained vials, fill weights, label reconciliation and certificate revision. If the label count closed and the retained vials match the label, the error may be confined to the certificate; if labels came from the wrong roll, the scope widens. That distinction changes the number of customers who must be contacted.",
            "Notification is a recorded transaction: who was contacted, when, by what channel and what they did. An effectiveness check measures how much of the distributed quantity was accounted for within a defined window. A recall that reaches every customer but recovers half the units has not finished, and a mock recall is the only way to measure retrieval before a real event.",
            "Systems often distinguish a recall, which addresses a defect, from a withdrawal, which addresses a commercial or non-defect reason, but usage varies. The record should state the reason and the action, not rely on the label. Nothing here is legal advice.",
        ], None),

        ("Distributor relabelling and repacking", [
            "A distributor that relabels, repacks or reassembles a kit creates a new identity event even when the material inside does not change. Relabelling replaces the label that carried the manufacturer's lot; repacking moves material into a new container; kit assembly can combine vials from different fill lots. Each should produce a record that connects the new identity to the old one.",
            "A relabel record should name the source lot, quantity relabelled, new label part number and revision, date, location, operator and label reconciliation. The original lot should remain retrievable on the new label, on an accompanying document or in a cross-reference table. The source certificate is retained because the results belong to the source lot.",
            "A repack needs a new lot number, container and closure lot, transfer record, quantity reconciliation, sampling and a retained sample. The new certificate should link to the source results and state what was tested after repacking. Extending an expiry date, changing a storage statement, translating a use restriction or removing the manufacturer's name are changes the buyer should see, not absorb into a new label.",
            "The buyer's checks are narrow: who performed the operation and where, under which procedure, whether the source lot is retrievable, whether a retained sample exists, and whether the record reconciles. A distributor that cannot show these is a custody node without a record.",
        ], None),

        ("Audit sampling: which records to read", [
            "A traceability audit starts with the lot register, not the batch record. The register is the population: every lot made or received in the review period, with product, date, quantity and disposition. If no register exists, that is the first finding.",
            "Select by event rather than at random: one lot in the buyer's hand for the pack-to-record match, one recent lot for current practice, one first commercial lot for the process at launch, one post-change lot for comparability, one deviation lot for the release logic. Two or three are enough for a small supplier. Record why each was chosen and what it tests.",
            "Ask for records live and by code during the audit rather than accepting a prepared package, and time the retrieval. Read one lot backward and one forward, then compare the physical pack with the record. A judgment sample of three lots proves that records exist; it does not prove a rate. If one fails, the finding is the system.",
        ], None),

        ("Traceability metrics that survive scrutiny", [
            "A metric is useful only if it has a numerator, a denominator and a data source. Retrieval time is the elapsed time from a lot request to a complete record set. Record completeness is the share of sampled lots with every required link. Genealogy completeness is the share of expected links that carry a quantity. Reconciliation closure is the share of lots whose mass balance closes within tolerance.",
            "Two metrics catch what documents hide. Label reconciliation closure is the share of fill lots whose issued, applied, damaged and destroyed counts agree. Mock recall recovery is the share of a lot's distributed quantity accounted for within the exercise window.",
            "Set targets from the supplier's own baseline, not from an unverifiable industry number. Scope each metric to a product family and a site, because a catalogue peptide and a custom conjugate do not carry the same record burden. Read the trend quarterly and the exceptions, not the average. A supplier reporting 100% completeness on two lots has reported a sample, not a system.",
        ], """<table class="data-table">
<thead><tr><th>Metric</th><th>Definition</th><th>What it can miss</th></tr></thead>
<tbody>
<tr><td>Retrieval time</td><td>Minutes to a complete record set</td><td>Whether the record is correct</td></tr>
<tr><td>Reconciliation closure</td><td>Mass balance within tolerance</td><td>Unexplained holds</td></tr>
<tr><td>Label reconciliation</td><td>Issued equals applied plus destroyed</td><td>Stock held offsite</td></tr>
<tr><td>Mock recall recovery</td><td>Share of quantity accounted for</td><td>Contact data accuracy</td></tr>
</tbody></table>"""),

        ("A worked trace of a hypothetical lot", [
            "The trace below is constructed. The identifiers, dates and quantities are invented to make the arithmetic visible and are not a record from any supplier or lot. A vial labelled SRB-BPC-10, lot L2411A, 10 mg, is traced backward and forward.",
            "Backward, the label record names fill record FR-2411-03 of 4 November 2024, which dispensed 1.20 g of bulk BULK-2410-07 into 100 vials at a 10.2 mg target: 1.02 g filled, 0.10 g retained for QC and 0.08 g line loss. The bulk record names pool PUR-2410-07, 2.31 g recovered from 4.00 g of the 9.84 g crude lot CR-2409-22, a 57.8% recovery. The crude record names synthesis SYN-2409-22 and records 9.84 g of crude from 12.50 g of resin at 0.40 mmol/g, a 5.00 mmol scale, with reagent lots and the program version.",
            "Forward, the fill lot produced 100 vials: 40 to a distributor, 30 to a laboratory, 10 to a direct customer, 10 retained and 10 consumed in QC. The label count is 110 printed, 100 applied, 3 damaged and 7 destroyed. The certificate is revision 2, issued 8 November 2024; revision 1 covered the bulk lot and both revisions remain retrievable.",
            "The trace proves that the identifiers link, the quantities reconcile and every unit has a recorded destination. It does not prove that the material is what the certificate says beyond the analytical record, that the vials are uniform, that the shipping temperature was acceptable or that the product is sterile. Its value is that a defect can be bounded: the same records that identify the affected units also identify the units that are not affected.",
        ], """<table class="data-table">
<thead><tr><th>Stage</th><th>Identifier</th><th>Date</th><th>In</th><th>Out</th></tr></thead>
<tbody>
<tr><td>Synthesis</td><td>SYN-2409-22</td><td>22 Sep 2024</td><td>12.50 g resin</td><td>9.84 g crude</td></tr>
<tr><td>Pool</td><td>PUR-2410-07</td><td>7 Oct 2024</td><td>4.00 g crude</td><td>2.31 g pool</td></tr>
<tr><td>Bulk</td><td>BULK-2410-07</td><td>9 Oct 2024</td><td>2.31 g pool</td><td>2.31 g bulk</td></tr>
<tr><td>Fill</td><td>L2411A / FR-2411-03</td><td>4 Nov 2024</td><td>1.20 g bulk</td><td>100 vials</td></tr>
</tbody></table>"""),

        ("Failure patterns and the questions to ask", [
            "The same failures recur: a label lot that does not appear in the certificate; a certificate issued for a bulk lot with no fill-lot link; a label reconciliation that does not close; a repack with no new lot number; a change with no comparability data; a distribution list that names companies but not quantities; a retained sample that cannot be found. None requires bad intent. Each is a link that was never designed.",
            "Ask the questions by lot: which lots were consumed, which were produced, what quantity moved at each step, who released the lot and on what date, and where the units went. A supplier that answers for one lot without preparation is describing a system. A supplier that answers only with a prepared dossier is describing a presentation. The difference is visible on the day a lot has to be found.",
        ], None),
    ],
}
