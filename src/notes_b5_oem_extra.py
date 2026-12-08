# -*- coding: utf-8 -*-
"""B5 extension: the operating detail behind an OEM/ODM qualification.

The base article (defined in notes_batch2.py, not notes_batch1.py) sets out the
capability boundary, the quality-system review, project control, the approval
decision and the agreement. These sections add the parts a buyer needs once a
partner has passed the first screen: a scored capability matrix, transfer
acceptance criteria, asset-by-asset IP and data terms, the schedule behind a
lead time, the quality agreement, change classification, exit planning and a
worked conditional approval.

Content is data only; notes.py renders it. Nothing here is legal advice. The
IP and exit sections describe questions for counsel and clauses for the
commercial agreement, not conclusions about any supplier.
"""

EXTRA = {
    "peptide-oem-odm-qualification": [
        ("Scoring the capability matrix", [
            "A capability list records what a partner offers. A capability matrix records who controls each step and how that control is evidenced. The second document is built from the step map, the site list and the release records, and it is the one an auditor can test.",
            "Score every step on three questions: who performs it, who releases it, and who can investigate and re-qualify it without calling a third party. Breadth matters less than depth at the steps that fix identity, fill and release. A subcontracted step is not disqualifying when a named control exists — incoming checks, a reviewed batch record, change notification and a release decision the partner owns. Mark any step with one qualified source as fragile, and spend verification effort there.",
        ], """<table class="data-table">
<thead><tr><th>Step</th><th>Performed by</th><th>Releases</th><th>Control evidence</th><th>Fragility</th></tr></thead>
<tbody>
<tr><td>Synthesis</td><td>Partner</td><td>Partner QC</td><td>Batch record and COA</td><td>Single site</td></tr>
<tr><td>Purification</td><td>Partner</td><td>Partner QC</td><td>Method and chromatogram</td><td>Single column train</td></tr>
<tr><td>Lyophilization</td><td>Subcontractor</td><td>Partner QA</td><td>Cycle record and transfer protocol</td><td>One qualified site</td></tr>
<tr><td>Fill/finish</td><td>Partner</td><td>Partner QA</td><td>Fill record and label reconciliation</td><td>Manual line</td></tr>
<tr><td>Release testing</td><td>External laboratory</td><td>Partner QA</td><td>Method and test report</td><td>One laboratory</td></tr>
</tbody></table>"""),

        ("Transfer readiness and acceptance criteria", [
            "The base note lists what a transfer contains. The question that decides approval is how the buyer knows the transfer worked. Use three gates: documentation, process and analytical. Documentation confirms that the specification, methods and pack drawings agree. Process confirms the partner can run the step on the intended equipment. Analytical confirms the partner's method and the buyer's method return comparable results on the same samples.",
            "Write the acceptance criteria before the first engineering run. They can be a signed specification, an approved first article and a method comparison within a stated tolerance. Name the signatory and the record for each gate, and keep the transfer protocol as a controlled document: it becomes the reference when a later batch drifts and both sides need to establish what changed.",
        ]),

        ("IP and data ownership: four asset classes", [
            "IP disputes usually begin with a category error: “the IP” is treated as one asset. Separate background IP (the partner's existing platform, methods and equipment design), foreground IP (what the project creates — a formulation, a modified process, a custom method), project data (chromatograms, spectra, batch records, deviation reports) and brand assets (artwork, names, labels). Each needs its own ownership and access term.",
            "Paying for a development batch does not by itself transfer any of them. Ask whether the agreement assigns ownership or grants a licence, and for a licence, its field, territory, duration and sublicensing rights. Data access needs separate wording: a COA is a summary, while the underlying chromatogram and method are what a later investigation requires. Agree the data pack, its format, retention and post-termination access. This is drafting for counsel, not a substitute for advice.",
        ], """<table class="data-table">
<thead><tr><th>Asset</th><th>Common default</th><th>Ask in the agreement</th></tr></thead>
<tbody>
<tr><td>Background IP</td><td>Partner retains it</td><td>Licence to use it for this project</td></tr>
<tr><td>Foreground IP</td><td>Depends on the contract</td><td>Assignment or exclusive licence</td></tr>
<tr><td>Project data</td><td>Partner holds the records</td><td>Copy, format, retention and access</td></tr>
<tr><td>Brand assets</td><td>Buyer supplies them</td><td>Use limited to the buyer's order</td></tr>
</tbody></table>"""),

        ("Capacity and lead time: reading the schedule", [
            "A quoted lead time is a sum of queues, not a property of the molecule. Ask the partner to break it into synthesis queue, purification, analytical release, fill, documentation and dispatch, and to say which steps run in parallel. Two partners can quote the same total while one waits for a synthesis slot and the other for a fill slot; the risk sits in a different place.",
            "Capacity is a booking. Ask when the slot is reserved, what deposit holds it, and what happens if the buyer's artwork or sample approval arrives late. Confirm which trigger starts the clock: order, deposit, artwork approval or sample sign-off. For repeat supply, ask how often the product is campaigned and for the planned dates in the first year: quarterly and annual campaigns carry different restock risk. Put the assumptions — start trigger, buyer dependencies and review points — into the quotation.",
        ]),

        ("The quality agreement: who does what, by when", [
            "A quality agreement assigns the tasks the specification leaves open: approval of the specification, batch release, deviation investigation, complaints, recall decisions, audit rights and frequency, record retention, and change notification. Each clause should name an owner, a trigger and a record.",
            "The test of a clause is that two readers would take the same action. “The parties will cooperate on investigations” fails that test. A clause naming the event, the notice period and the report passes it. If a clause cannot be tested, it is an adjective. Keep the agreement aligned with the specification and the change route, and state which version governs a batch in production.",
        ]),

        ("Change control: classification and notification", [
            "Change control is what keeps an approved project approved. Ask the partner to classify rather than announce. Administrative changes touch documents only. Minor changes are unlikely to affect identity, purity, fill or stability. Major or critical changes can affect the product or the record: a new subcontractor, container or closure supplier, a revised purification method, a moved fill line or site. The class decides who approves and whether a bridging batch is needed.",
            "Notification should arrive before implementation, not with the next certificate. Agree the notice window, the evidence that travels with a notice, and the buyer's right to approve, reject or require requalification. Review the change log at each batch review. Distinguish a planned change, which needs approval before effect, from a deviation, which is unplanned and needs an investigation.",
        ]),

        ("Exit and continuity: the end-of-partnership plan", [
            "Qualification should assume the relationship ends — by choice, acquisition, site closure or quality failure. Ask what notice the partner gives before stopping supply, the last-time-buy window, who owns tooling and buyer-supplied containers, and what transfer-out support is included. A notice period alone does not help if the only qualified site has closed.",
            "The documents that matter at exit are the ones that matter during the project: specification, methods, batch records, change history and contacts. Agree now how a copy is obtained, in what format and at what cost, and how long the partner will answer questions about a lot it made. Test the plan by asking what a new partner would receive, and when.",
        ]),

        ("Worked scenario: a conditional approval", [
            "An illustrative project: a buyer wants a custom-labelled lyophilized peptide in a small vial, a first run of a few thousand units and a repeat order expected. The partner presents a full-service deck. The matrix shows synthesis and purification in-house, fill and labelling in-house, lyophilization at a named subcontractor and release testing at an external laboratory.",
            "Documentation passes. Process is partial: the fill line is qualified, but the batch record does not show who approves the lyophilization cycle. Analytical fails as written: the partner's method has not been compared with the buyer's on the same sample. The IP discussion is silent on raw data, and the quality agreement does not name the release function for the subcontracted step.",
            "The decision is conditional, not a rejection. The buyer approves the first run with dated actions: name the release owner, run a method comparison, add the subcontractor to the change-notification list and define the data pack. The first article is approved only after those actions close, and the memo records scope, exclusions and a re-review date. Qualification is a scoped decision with evidence and dates, not a verdict on a company.",
        ], """<table class="data-table">
<thead><tr><th>Finding</th><th>Action</th><th>Owner</th><th>Closure evidence</th></tr></thead>
<tbody>
<tr><td>Lyophilization release unclear</td><td>Name the release owner in the quality agreement</td><td>Partner QA</td><td>Signed addendum</td></tr>
<tr><td>Method equivalence missing</td><td>Compare methods on one sample</td><td>Both QC functions</td><td>Comparison report</td></tr>
<tr><td>Subcontractor not in the change list</td><td>Add the step to the notification schedule</td><td>Partner QA</td><td>Updated change list</td></tr>
<tr><td>Raw-data access undefined</td><td>Specify the data pack and retention</td><td>Buyer and counsel</td><td>Signed clause</td></tr>
<tr><td>First article not yet approved</td><td>Hold the full run until sign-off</td><td>Buyer QA</td><td>Approved first article</td></tr>
</tbody></table>"""),
    ],
}
