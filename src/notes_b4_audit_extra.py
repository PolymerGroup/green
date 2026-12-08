# -*- coding: utf-8 -*-
"""B4 extension: audit mechanics for the peptide supplier audit checklist.

Content is data only; notes.py renders it. Kept in a separate module so the base
article in notes_batch1.py is not modified.

The base article sets out what an audit covers. These sections add the mechanics
it only names: choosing the lots to read, following one batch record in process
order, grading and closing CAPA, specific change scenarios, what each audit format
can prove, how a scorecard stays honest, a usable report template, and the habits
that quietly weaken an audit.

The examples are illustrative patterns, not findings from any named supplier,
and nothing here is legal advice.
"""

EXTRA = {
    "peptide-supplier-audit-checklist": [
        ("Sampling the lot population", [
            "An audit reads a sample of lots, and the sample is the argument. Start from a lot register or release log covering the review period and the lots the buyer received. If no list exists, that absence is the first finding.",
            "Select by purpose: the lot supplied, the first commercial lot, the most recent lot, a post-change lot and a deviation lot. Two to four are enough. Call it a judgment sample - four of four traced to a release record, never a rate - and record why each was chosen.",
            "Keep record sampling separate from physical sampling. The record tests the documentation system; the pack tests the release. Where a retained unit exists, compare its label with the COA.",
        ], """<table class="data-table">
<thead><tr><th>Lot selected</th><th>Purpose</th><th>What it tests</th></tr></thead>
<tbody>
<tr><td>Lot supplied to buyer</td><td>Material in hand</td><td>COA-to-pack match</td></tr>
<tr><td>First commercial lot</td><td>Process at launch</td><td>Specification fit</td></tr>
<tr><td>Most recent lot</td><td>Current practice</td><td>Drift since approval</td></tr>
<tr><td>Post-change lot</td><td>Change control</td><td>Comparability evidence</td></tr>
<tr><td>Deviation lot</td><td>Investigation</td><td>CAPA and release logic</td></tr>
</tbody></table>"""),

        ("Following a batch record end to end", [
            "Read in process order - dispensing, synthesis, cleavage, purification, lyophilization, fill, QC, release - and ask at each step what went in and what came out. Quantity balance is the most informative check: resin scale, crude mass, purified mass, fill count and the mass retained for testing should reconcile within the claimed yield. An unexplained gap is a question about where material went.",
            "Material and equipment links are the usual omissions. Resin, amino acids, solvents, vials and closures should carry a lot number and be in date at use; the synthesizer, column, lyophilizer cycle and fill line should be identified with calibration status. Without them, a result cannot be tied to the equipment.",
            "Release should be a separate, dated decision by a named function that saw the analytical data. Read one step against the procedure revision in force on the batch date; a record that follows today's version shows whether revision control works.",
        ], None),

        ("Grading CAPA and closing it", [
            "Correct the lot, then correct the system. A correction holds, reworks, re-tests or rejects the material; a corrective action removes the cause; a preventive action applies the fix elsewhere. Responses often offer the correction and call it CAPA.",
            "Grade by effect, not wording. Critical: the lot could be misidentified, mislabelled or released without a release decision. Major: a control was missed but the lot remains supportable, or a system control is missing. Minor: documentation quality. Raise one level for a repeat.",
            "The root cause should name a category and a mechanism - material, method, machine, measurement, person, environment. Human error describes an event; the cause is what made it possible.",
            "Closure needs a cause, an owned action with a date, evidence of implementation and an effectiveness check over a defined window: three conforming lots, or ten records with no missing revision. Without the check, closure is an intention, and a finding that reopens every year shows the action does not work.",
        ], None),

        ("Change-control scenarios", [
            "Test change control through scenarios. Give five changes and ask who decides, who is notified, what evidence follows and whether the buyer sees it before shipment.",
            "Two classes work: prior approval for identity, specification, release testing or site; batch notification for appearance, packaging or a validated parameter in range. Anything unclassifiable defaults to prior approval.",
            "Comparability is the evidence: identity by mass, purity by the same method, water, appearance and side-by-side chromatograms of pre- and post-change lots. A method change needs a bridging study; a site change restarts the trace.",
            "Quiet changes matter: a new COA template, a new method code, a shifted retention time, a new impurity, a limit moved without a revision. A pattern is a finding even when no single change is material.",
        ], """<table class="data-table">
<thead><tr><th>Change</th><th>Notification</th><th>Evidence</th><th>Buyer action</th></tr></thead>
<tbody>
<tr><td>Manufacturing or fill site</td><td>Prior</td><td>Comparability and batch record</td><td>Re-audit the interface</td></tr>
<tr><td>Analytical method or column</td><td>Prior</td><td>Bridging study on one lot</td><td>Accept or re-test</td></tr>
<tr><td>Specification limit</td><td>Prior</td><td>Revised limit and rationale</td><td>Check against intended use</td></tr>
<tr><td>Resin or critical raw material</td><td>Prior</td><td>Supplier qualification and lot data</td><td>Compare impurity profile</td></tr>
<tr><td>Vial, closure or label</td><td>Batch</td><td>Drawings and reconciliation</td><td>Receiving check</td></tr>
</tbody></table>"""),

        ("Remote, onsite and what each can prove", [
            "A remote audit is a document review with a live element. It shows that records exist and can be retrieved on request, and that staff can explain the release logic, but not what happens off camera.",
            "Make the live element real: request three records by lot code during the session, chosen by the auditor and not supplied in advance; ask for the batch record on screen, then the same lot in the release log; ask for a walking view of quarantine with door labels visible. A prepared screen share proves only that a presentation exists.",
            "Onsite adds segregation of released and quarantine stock, temperature records, dispensing, line clearance, label reconciliation at the line and how deviations are written at the bench. A clean file for a catalogue item supports a remote review; an open critical finding calls for a visit.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Remote</th><th>Onsite</th></tr></thead>
<tbody>
<tr><td>Can it be retrieved live?</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Is stock segregated by status?</td><td>Partial</td><td>Yes</td></tr>
<tr><td>Is the record written at the bench?</td><td>No</td><td>Yes</td></tr>
<tr><td>Is the pack the same as the COA?</td><td>Sample only</td><td>Yes</td></tr>
</tbody></table>"""),

        ("A scorecard that stays honest", [
            "A scorecard earns its place when it changes a decision, and creates false precision when it is too fine. Six dimensions are enough - documentation, lot conformance, change-notice compliance, complaints, delivery, responsiveness - each on a five-point scale with the raw count beside it.",
            "Weight documentation and lot conformance highest. Score documentation as the share of sampled lots with a complete record set; conformance as the share whose COA matched specification and pack. Count notices received against changes found, and keep delivery separate so a slow courier does not move the score.",
            "Use bands, not decimals: approved, conditional, probation, blocked. Set the rule in advance - an open critical finding blocks, two consecutive majors move a supplier to probation. Recalculate quarterly, scope each score to a product family and site, and review it with the supplier.",
        ], None),

        ("The report template", [
            "A report a second reader can act on has five parts: what was audited, how, what was found, what happens next and who approved. Keep observation and conclusion separate, one requirement per finding.",
            "Write findings so the supplier can respond without guessing: identifier, requirement, record reviewed, observation, grade and the evidence that would close it. Two of four records had no fill-weight entry is a finding; record keeping is poor is a judgement.",
            "The decision names status, conditions, owner and review date. A conditional approval without a date is an approval; a blocked status without a route to unblock is a dead end. Attach an evidence index and note what was redacted.",
        ], """<table class="data-table">
<thead><tr><th>Part</th><th>Content</th><th>Check</th></tr></thead>
<tbody>
<tr><td>Header</td><td>Product, site, scope, dates, auditor</td><td>Scope matches the request</td></tr>
<tr><td>Method</td><td>Records requested, lots sampled, format</td><td>Sample rationale stated</td></tr>
<tr><td>Findings</td><td>Identifier, requirement, evidence, grade</td><td>One issue per row</td></tr>
<tr><td>Actions</td><td>Owner, due date, closure evidence</td><td>Every finding has an action</td></tr>
<tr><td>Decision</td><td>Status, conditions, review date</td><td>Approval authority named</td></tr>
</tbody></table>"""),

        ("Traps that weaken an audit", [
            "Auditing the presentation is the most common trap: a polished deck and a pre-selected lot can be a rehearsal. Counter it with auditor-chosen retrieval and a lot the supplier did not offer.",
            "Grading to protect the relationship is the most damaging. Downgrading a traceability failure to a minor finding removes the only consequence.",
            "Accepting undated documents is the quietest. A specification without a revision, a procedure without an effective date or a COA without a lot is not controlled evidence; the absence is the finding. A certificate or a large catalogue is context, not lot evidence.",
            "Closing on assurance ends the trail: a note that the team has been reminded cannot be verified. If the action is not visible in a record, the finding stays open. Tie the next audit to triggers, not to the calendar.",
        ], None),
    ]
}
