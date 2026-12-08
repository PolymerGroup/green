# -*- coding: utf-8 -*-
"""B7 extension: third-party testing note, part A.

The base note in notes_extra.py explains why an independent result can matter.
These sections cover the operational questions that follow: when outsourcing is
worth its cost, how to turn a concern into a scoped request, how identity,
purity and content differ, which supporting tests belong in the mass balance,
when a method must match the supplier's and when it should be orthogonal, how
to sample a kit or a bulk pack, how to keep the chain of custody intact, how to
qualify the laboratory, and how to receive and act on the report.

The content is data only; notes.py renders it. No base file is modified.
Numbers that appear are method parameters or illustrative limits, not
measurements of any lot. Nothing here asserts a regulatory status for a method,
a laboratory or a material.
"""

EXTRA = {
    "peptide-third-party-testing": [
        ("What an external result establishes", [
            "A third-party test measures a defined attribute in a defined sample, at a laboratory that does not report to the supplier. It does not show that the sample represents the lot, that the lot was made as described, or that the material suits a particular use. Treating those claims as one is how a report gets over-read.",
            "Independence is procedural, not institutional. A laboratory paid by the supplier and given a supplier-prepared sample still produces a supplier-controlled result. Buyer control comes from selecting the laboratory, drawing and sealing the sample, commissioning the work, and receiving the report directly. If a link passes through the seller, the report is release data, not an independent check.",
        ], None),

        ("When outsourcing earns its cost", [
            "External testing pays at a few points: a new supplier or first lot; a lot whose value or use makes failure expensive; a release package with a gap, such as identity by retention time alone; an incoming discrepancy in label, fill or appearance; a blend whose ratio is the product; or a complaint needing a second measurement.",
            "It is poor value to re-test every release, to test without a written specification, or to test a sample that cannot be tied to material in hand. The specification must exist first. Without a stated analyte, method, limit and basis, the laboratory chooses them, and the answer may address a different question from the one the buyer asked.",
        ], """<table class="data-table">
<thead><tr><th>Trigger</th><th>Scope</th></tr></thead>
<tbody>
<tr><td>New supplier</td><td>Identity, purity, water</td></tr>
<tr><td>Certificate gap</td><td>Missing test</td></tr>
<tr><td>Incoming discrepancy</td><td>Identity, fill, purity</td></tr>
<tr><td>Blend or dispute</td><td>Components, ratio, method</td></tr>
</tbody></table>"""),

        ("From concern to testable scope", [
            "Scope is a sentence, not a technique list. It names the analyte, method, limit, basis and decision rule: a minimum purity by area normalisation at a stated wavelength, for example, or a minimum peptide content on an anhydrous basis. A request for full testing is not a scope, because it does not define failure.",
            "Decide in advance what each outcome will trigger: release, hold, supplier query, retest or rejection. A scope written after the result arrives invites the result to be rationalised. State the reporting limit and unit, and say whether the laboratory should conclude against the limit or only return a measurement for the buyer to judge.",
        ], None),

        ("Identity needs orthogonal evidence", [
            "Retention time on one HPLC method is a weak identity test. Many peptides and impurities elute close together, and a method can be adjusted until a peak appears where the analyst expects it. Mass spectrometry adds molecular mass and, through charge states and isotope spacing, a check on that assignment. Neither proves sequence order.",
            "Sequence questions need sequence-level methods. Amino acid analysis gives composition after hydrolysis and exposes a wrong residue count; peptide mapping with an enzymatic digest and tandem mass spectrometry localises substitutions and deletions. For a blend, identity covers each component and the ratio, not only the largest peak. Name the evidence the question requires.",
        ], None),

        ("Purity, content and mass balance", [
            "Chromatographic purity is a ratio of peak areas: how much UV-absorbing material elutes as the main peak. Peptide content is a mass fraction: how much peptide is in the vial. A lot can be almost entirely pure by area and still contain much less peptide by mass once water, counter-ion and inorganic residue are counted. Say which quantity is meant.",
            "Area normalisation assumes equal response for every species at the detection wavelength, which is rarely true for deletion sequences, oxidised forms and fragments. A purity figure without chromatogram, integration rules and a disregard limit cannot be audited. Where one impurity is the concern, name it and ask for a limit of detection or quantification, not a purity number.",
        ], None),

        ("Water, counter-ion and residuals", [
            "Lyophilised peptide carries water, and a synthetic peptide carries the counter-ion of its basic residues, usually trifluoroacetate or acetate. Both belong in the mass balance and both change the peptide present. Water is measured by Karl Fischer titration, which is specific for water, not by loss on drying, which also removes solvent.",
            "Counter-ion is measured by ion chromatography or a suitable spectroscopic method and reported as a mass fraction. Residual solvents from synthesis and elemental impurities from catalysts matter most for cosmetic ingredients and for routes using palladium or copper. These tests are easy to omit and hard to reconstruct, so decide the scope once.",
        ], None),

        ("Comparable or orthogonal methods", [
            "For a dispute, the external method should match the supplier's closely enough that the numbers are comparable: column chemistry and dimensions, mobile phase, gradient, flow, temperature, wavelength, injection volume and integration rules. A different method can be a better method and still be the wrong tool for judging a certificate.",
            "For confirmation, the opposite holds. An orthogonal method, such as ion exchange, size exclusion or capillary electrophoresis, can expose an impurity that co-elutes in the supplier's reversed-phase run. State the purpose. Purity results from different methods should not be subtracted, and a small gap between two valid methods is not evidence of a bad lot.",
        ], None),

        ("Sampling decides what the result describes", [
            "A laboratory can report only on what it receives. If the supplier drew the sample from a retained reference vial, the report describes that vial, not the carton in the buyer's warehouse. Sample the containers that will be used, record how many were opened, and keep the remainder under the same conditions as the lot.",
            "In a small vial kit, weigh every vial, record the fill, then test one or two vials over the full scope. Fill-weight spread is itself a homogeneity signal, and one vial cannot represent ten. For bulk powder, sample across the container rather than from the surface, and sample containers separately instead of pooling into one composite.",
            "Write the plan before sampling: containers, portion from each, tools, minimum mass and retained portion. Identity and purity need little material; water, counter-ion and replicate assays consume more. Sample in a controlled order, clean tools between containers, reseal hygroscopic powder quickly, and record any deviation from the plan and why.",
        ], None),

        ("Chain of custody", [
            "Chain of custody links the lot to the laboratory accession. It begins with a unique sample identifier that never changes, a tamper-evident seal, and a record of who drew the sample, when, from which container and under what conditions. Photographs of the label, seal and container close settle most later arguments.",
            "Shipping adds temperature, transit time, tracking and receipt condition. The laboratory should record the seal and package on arrival, assign its own accession number, and state where and how long the sample was stored. A break in the chain does not prove tampering, but the result can no longer be tied to the lot.",
        ], None),

        ("Qualifying the laboratory", [
            "Accreditation is a starting point, not a conclusion. The scope must cover the specific method, and the certificate should be read for exclusions. Ask for the method summary, validation data for the matrix, recent proficiency-testing results for the technique, calibration and system-suitability records, and a sample report in the format the buyer will receive.",
            "Ask also who performs the work, whether any part is subcontracted, how raw data and audit trails are retained, and how a suspect result is investigated. A laboratory that cannot describe its out-of-specification procedure is not ready for dispute work. For repeat use, a questionnaire plus one trial sample teaches more about capability than a logo.",
        ], None),

        ("Request, report and decision", [
            "The request should be a short written protocol: sample identity, scope, methods, limits, basis, decision rule, report content, turnaround and cost. Ask for chromatograms and spectra with the report, not afterwards, and confirm that the laboratory will report the result as received instead of repeating until a passing value appears.",
            "A usable report states the sample as received, the accession, the method, each result with unit and limit, the conclusion against the specification, any deviation, and the approver's name and role. When a result fails, compare it with the supplier's certificate and investigate sampling, method and laboratory variation before rejecting. Record the decision in the supplier file.",
        ], None),
    ],
}
