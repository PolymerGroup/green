# -*- coding: utf-8 -*-
"""B7 extension: third-party testing note, part B.

Part A in notes_b7_third_a.py covers why an external result can matter, how to
scope a request, sampling, chain of custody and laboratory qualification. These
sections continue with the work that follows: reviewing the report as a
document, comparing methods that were not written to agree, the logic of
out-of-specification and out-of-trend results, blinded samples, the cost and
benefit of a testing programme, a worked plan for a small vial kit, the limits
of what a report proves, and correspondence with the laboratory and supplier.

The content is data only; notes.py renders it. No base file is modified.
Numbers that appear are buyer-set limits in an explicitly illustrative plan, not
measurements of any lot, and no laboratory, price or citation is asserted.
"""

EXTRA = {
    "peptide-third-party-testing": [
        ("Reading the report line by line", [
            "A report records an analytical event, not a verdict on a supplier. Check the sample as received and its accession, the method and version, each result with its unit and basis, the specification behind the conclusion, and the approver. A missing version means the number cannot be reproduced. A report that names only a catalogue specification, not the lot, has not been tied to the material in hand.",
            "Check the basis before the value. Area-normalised purity is a ratio without units; content is a mass fraction or a mass per vial; water and counter-ion share the balance with peptide and residue. A figure of 98% with no noun is not a result. Confirm as-is versus anhydrous and the denominator, and state the reporting limit, including whether a result below it is reported as less-than.",
            "Read the attachments before the summary: chromatogram scale, integration, baseline, peak purity, charge states and the suitability injection. Ask whether results are single injections or replicates. A final table is a summary; raw data is what can be audited.",
        ], None),

        ("When the methods do not match", [
            "Two valid methods can disagree without either being wrong. Column chemistry and age, gradient delay, wavelength, injection load, sample solvent and integration threshold all move a result. Column dimensions and particle size belong in that comparison. Compare the method summaries before treating a gap as a quality signal. If the external method is deliberately orthogonal, the numbers are not comparable by subtraction.",
            "For a dispute, ask the laboratory to run the supplier's method as written, or to show equivalence on a reference material: the same sample by both methods, within a tolerance agreed in advance. Equivalence belongs to a method pair on a defined matrix, not to a method in general. Record the referee method in the scope, not in a later email.",
            "A mismatch found afterwards is a reason to pause, not to discard. Keep both data sets, request the raw files, and decide which question is being asked: compliance by the supplier's method, or an impurity that method would miss. Ask whether the laboratory saw the supplier's certificate before analysis, because that changes how the result should be read.",
        ], None),

        ("Out-of-specification and out-of-trend", [
            "An out-of-specification result falls outside an approved limit. An out-of-trend result falls inside the limit but outside the pattern expected from earlier lots. The second is a signal to examine the process; the first opens an investigation that must end in a documented conclusion.",
            "Check the laboratory first: calculation, weighing, dilution, standards, system suitability and integration. Then the sample: identity, seal, storage and preparation. Only then the material. A laboratory cause can invalidate a result, but it must be demonstrated, not asserted because the value is inconvenient. Fix the retest plan and the averaging rule before any retest. For an out-of-trend result, plot the earlier lots first; a single point above the recent mean may be normal variation.",
            "A passing retest does not erase a failing first result. Report both, state which supports the decision and why, and record the investigation. Averaging one failure with one pass is usually indefensible. If the first result is invalidated, the evidence belongs in the file.",
        ], None),

        ("Blinded samples and what they change", [
            "Blinding removes expectation from the analyst. The buyer codes the samples, keeps the key, and sends only the code. The laboratory cannot favour a known supplier or integrate a peak towards an expected purity. Single blinding, with the analyst unaware, is usually enough for a discrepancy; double blinding, where the buyer also does not know the codes until results are fixed, is stronger.",
            "Blinding does not fix sampling. If the portion came from one vial, the report is unbiased about that vial only. Pair it with a written sample plan and, where recovery matters, with matrix-matched controls. Include a replicate under a different code to estimate within-laboratory precision. Decide who holds the key and when it is opened.",
            "The limits are practical: colour, fill or packaging can unblind a sample, and a known retention time identifies a peptide from the first injection. Record the code-to-vial map with the sample record. Blinding cannot make three samples represent a lot.",
        ], None),

        ("Cost, benefit and the decision", [
            "Testing competes with supplier qualification, incoming inspection, retain samples and contractual remedies. Compare the cost of the test with the cost of the decision being wrong, not with the price of the peptide. A test that cannot change a decision is a cost without a benefit.",
            "Budget the whole chain: sample value, packing and shipping, assays, method development for a new matrix, repeats, administration and the delay to release. List what a result can trigger: release, hold, a supplier claim, a change of supplier or a process fix. If none is plausible, do not test. A test that only confirms what the certificate already establishes buys documentation, not control.",
            "A tiered programme beats uniform testing. Screen every new supplier and first lot; test routine lots on a reduced panel; reserve the full scope for expensive or unfamiliar lots. Record cost and outcome in the supplier file.",
        ], None),

        ("A worked testing plan", [
            "The following plan is illustrative, not a template. A buyer receives a ten-vial kit of a lyophilised peptide at a 10 mg nominal fill. The certificate shows HPLC purity and an MS identity record but no water or content data. The concerns are identity, purity and the peptide mass present per vial. Nominal fill is not measured content; the content assay is what establishes mass per vial. Write the specification first: identity by mass within a stated tolerance, purity not less than 98.0% by area at 214 nm, water below a stated limit, and content within a stated range of label.",
            "Photograph the labels, weigh all ten vials and record the spread as a fill signal. Select three: one for the full panel, two for identity and purity. Three vials are a compromise between coverage and cost, not a statistical sample. Draw portions in a low-humidity enclosure, reseal the remainder, record the mass removed, and ship under separate codes with a chain-of-custody form.",
            "Fix the decision rule before the data arrive: release if all results meet the specification, hold if identity or purity fails, investigate if water or content alone misses. Ask for chromatograms and spectra with the report.",
        ], """<table class="data-table">
<thead><tr><th>Sample</th><th>Scope</th><th>Decision use</th></tr></thead>
<tbody>
<tr><td>Vial 1</td><td>Identity, purity, water, content</td><td>Full release check</td></tr>
<tr><td>Vials 2–3</td><td>Identity and purity</td><td>Replicate check</td></tr>
<tr><td>Retained portion</td><td>None</td><td>Referee sample</td></tr>
</tbody></table>"""),

        ("What a report can and cannot prove", [
            "A report can prove that a defined portion of a defined sample, prepared and analysed by a named method on a stated date, gave a stated result. That is enough to support an incoming decision, and no more. It cannot prove that every vial in the lot is the same, that the lot was made as the batch record says, or that the material is sterile or safe.",
            "It cannot prove intent. A result outside a limit is a fact about the sample; substitution or a false record is an inference needing a sequence check, traceability records or a second independent sample. A passing result removes one doubt; it does not certify a lot.",
        ], None),

        ("Talking to the laboratory and the supplier", [
            "With the laboratory, put the scope, methods, limits, handling, report content and turnaround in writing before shipping. Name one technical contact on each side and require written approval for a change to method or scope. Ask how a suspect injection or a result outside the calibration range will be reported, and put confidentiality and data retention in the same written agreement.",
            "With the supplier, state that an independent sample will be tested, and ask for the method summary and retain-sample policy. A confident supplier usually helps; a refusal to name the method is information. Share the result, not the accusation.",
            "If the results disagree, confirm sample identity and chain, compare methods, request raw data from both laboratories, then consider a referee sample. Record each step; the aim is a defensible decision about the lot.",
        ], None),
    ],
}
