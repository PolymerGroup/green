# -*- coding: utf-8 -*-
"""B6 extension: deep technical sections for the peptide COA red-flag note.

Content is data only; notes.py renders it. Kept in a separate module so the
base article in notes_extra.py is not modified.

The base note gives twelve triage checks. These sections answer the questions
that come after triage: what each field is for, how a lot code joins paper to
vial, how a specification limit differs from a measured result, what the HPLC
and MS attachments have to contain, how water and counter-ions change the mass
balance, what an assay basis means arithmetically, how signatures and dates
sequence, which template artefacts indicate a copied document, why method
mismatch makes purity incomparable, and how a review becomes a release, hold or
reject decision.

Examples that carry numbers are plainly labelled as hypothetical or
illustrative. They show the order of checks and the arithmetic; they are not
measurements of any lot, and no regulatory status is asserted for any method or
document named here.
"""

EXTRA = {
    "peptide-coa-red-flags": [
        ("The certificate as a document type", [
            "A certificate of analysis is a lot-specific summary of testing, issued by the laboratory that released the material. It is not a specification, which states what must be true before testing begins, and not a batch record, which shows how the lot was made. The specification asks what the material must meet, the certificate what this lot met, and the raw data whether the report can be reproduced.",
            "The word certificate carries no universal legal force. What the document is worth depends on the issuing laboratory's quality system, the traceability of its methods and whether the numbers can be tied to the pack in front of you. A certificate that cannot be tied to a lot is a brochure. The review below is administrative before it is analytical: a document that fails at the header cannot be rescued by good chemistry.",
        ], None),

        ("The field inventory: reading a certificate as a form", [
            "Every certificate reads in three blocks. The administrative header identifies product, lot, specification version, fill, issue date and page count. The results block lists each test with method, limit, result, unit and verdict. The authorisation block names who released the document and when. A form missing a block is not a shorter certificate; it is a different document.",
            "Read the header first, because a defect there cannot be repaired by good results. A certificate with excellent chromatography and no lot code is unusable, while a complete header with one weak test can still be worked with. Then read the results as a table: every row should be judgeable without asking what the unit means or which method produced the number.",
        ], """<table class="data-table">
<thead><tr><th>Block</th><th>Fields that must be present</th><th>What fails when absent</th></tr></thead>
<tbody>
<tr><td>Header</td><td>Product, lot, specification version, fill, issue date, page count</td><td>The document cannot be tied to the pack or to a revision</td></tr>
<tr><td>Results</td><td>Test, method, limit, result, unit, verdict</td><td>The number cannot be judged or repeated</td></tr>
<tr><td>Authorisation</td><td>Name, role, signature, release date</td><td>No accountable person and no release event</td></tr>
</tbody></table>"""),

        ("Lot identity: the code that ties the paper to the vial", [
            "The lot code is the join key. It should appear identically on the vial label, the certificate, the chromatogram sample name, the invoice and the packing list. Four-way agreement is the minimum, and disagreement anywhere means at least one document describes a different object. Codes often encode a date, a sequence and a line or site, but the convention belongs to the supplier and should be explained rather than guessed.",
            "A code reused across pack sizes is not automatically wrong, because one bulk lot can be filled into several presentations; what must differ is the fill record. A code that never changes across years, or carries no date at all, removes the ability to establish when the material was made, which matters as soon as an expiry or retest date is claimed.",
        ], """<table class="data-table">
<thead><tr><th>Observation</th><th>Likely meaning</th><th>Request</th></tr></thead>
<tbody>
<tr><td>Label code differs from certificate code</td><td>Different fill or a reused template</td><td>Certificate for the shipped code, plus fill record</td></tr>
<tr><td>Same code for several pack sizes</td><td>One bulk lot, several fills</td><td>Fill record naming each presentation</td></tr>
<tr><td>No date element in the code</td><td>Code is a catalogue number</td><td>Written code convention and manufacture date</td></tr>
</tbody></table>"""),

        ("Specification versus result: the limit column decides meaning", [
            "A result has meaning only against a limit. A purity of 98.5% is neither pass nor fail until the specification says not less than 98.0% by the stated method. The limit also fixes the basis: 98.0% by area normalisation at 214 nm differs from 98.0% peptide content on an anhydrous basis. Certificates that print results without limits, or limits without methods, move the judgement to the reader.",
            "Watch four line types. A result equal to the limit is conforming and also a stability signal. A result given as greater than 98% is a bound, not a measurement. Not detected is meaningful only with a detection limit. A verdict of pass with no number is an assertion, and a unit that changes between lots changes the meaning even when the digits do not.",
        ], None),

        ("Attachments: the chromatogram and spectrum as evidence", [
            "A purity figure is a conclusion drawn from an attachment. The chromatogram should carry a method header naming column chemistry and dimensions, mobile phase, gradient, flow, temperature, wavelength, injection volume and run time, plus a peak table with retention time, area, area percentage and symmetry. Sample name and injection date should match the certificate lot, and integration parameters should be referenced.",
            "The spectrum should label charge states, show isotope spacing consistent with the assigned charge, report a deconvoluted mass against a calculated mass with a stated tolerance, and identify adducts rather than counting them as impurities. Sodium, potassium and trifluoroacetate adducts are ordinary. The decisive question is whether the spectrum belongs to the same injection as the chromatogram; if the records cannot be linked, identity and purity are separate claims that happen to share a page.",
        ], None),

        ("Water, counter-ions and the mass that is not peptide", [
            "A lyophilised peptide is not pure peptide. It is peptide plus residual water, the counter-ion left by protonated basic residues, residual solvent, inorganic salts and the impurities the chromatogram shows. Water is measured by Karl Fischer titration, as described in pharmacopoeial general chapters such as USP 921, while loss on drying, USP 731, also captures volatile solvents and can report a higher figure.",
            "The counter-ion is stoichiometric. Each protonated basic site carries one anion: trifluoroacetate near 113 Da, acetate near 59 Da, chloride near 35.5 Da. A peptide with two basic residues isolated as the trifluoroacetate salt carries roughly 228 Da of anion per molecule, about 14% of the salt mass on a 1,400 Da peptide. That fraction belongs in any peptide-per-vial calculation and is invisible in a purity percentage.",
        ], None),

        ("Assay basis: as-is, anhydrous and the arithmetic of conversion", [
            "Certificates use several denominators and rarely define them. As is means the material as received, water and counter-ion included. Anhydrous basis corrects for water only. Dried basis corrects for whatever the drying method removed, which may include solvent. Peptide content usually means the peptide molecule alone, while purity normally means a chromatographic area percentage. They are not interchangeable, and comparisons that mix them can differ by several points.",
            "The conversion is simple and worth doing on every certificate. An as-is result of 88.0% with 5.0% water is 88.0 divided by 0.95, or 92.6%, on an anhydrous basis. Area percentage cannot be converted this way: it is a ratio of detector responses, not a mass fraction, and assumes equal response for every species.",
        ], None),

        ("Net peptide per vial: an illustrative calculation", [
            "The numbers here are illustrative and are not a measured lot. Take a nominal 5.0 mg fill, an as-is peptide content of 88.0% and water at 5.0%. The peptide is 5.0 x 0.88 = 4.40 mg, water is 5.0 x 0.05 = 0.25 mg, and the remainder, about 0.35 mg, is counter-ion, residual solvent and impurities. On an anhydrous basis the same material reports 92.6% peptide.",
            "Two mistakes are common. The first treats the fill weight as peptide mass, overstating the amount by the water and counter-ion fraction. The second uses the salt molecular weight for molar calculations: moles are set by the free-base mass, while the weighed mass includes the anion. For a peptide of 1,400 Da as a bis-trifluoroacetate salt, one micromole weighs about 1.63 mg as the salt but contains 1.40 mg of peptide.",
        ], """<table class="data-table">
<thead><tr><th>Item</th><th>Calculation</th><th>Result</th></tr></thead>
<tbody>
<tr><td>Nominal fill</td><td>Stated on the label</td><td>5.00 mg</td></tr>
<tr><td>Peptide as is</td><td>5.00 x 0.880</td><td>4.40 mg</td></tr>
<tr><td>Water</td><td>5.00 x 0.050</td><td>0.25 mg</td></tr>
<tr><td>Counter-ion, solvent, impurity</td><td>Remainder</td><td>about 0.35 mg</td></tr>
<tr><td>Peptide anhydrous</td><td>0.880 / 0.950</td><td>92.6%</td></tr>
</tbody></table>"""),

        ("Signatures, dates and revision control", [
            "A certificate should be attributable. A printed name without a signature, a signature image pasted into a template, or a department stamp attributed to nobody leaves no accountable person. Where the document is electronic, the signature should be linked to an identity and an audit trail, which is why regulated laboratories ask about controlled records.",
            "Dates need a sequence. Manufacture precedes testing, testing precedes release, and expiry or retest is calculated from a stated date. Once the sequence is written out, anomalies are easy to spot: a release date before the last test date, an expiry computed from a manufacture date absent from the document, a test date before the lot existed, or an ambiguous 03/04/2026. The format should be unambiguous throughout.",
        ], None),

        ("Template fingerprints and copy-paste artefacts", [
            "A single certificate can be checked for internal consistency; a series can be checked for independence. Real measurements move: retention time drifts with column age and temperature, water varies with the lyophilisation cycle, and area percentages rarely repeat to the second decimal across lots. When five lots report the same 98.62%, the same 4.7% water and the same 15.82 minutes, the pattern fits a template better than a laboratory.",
            "Copy-paste leaves other marks: placeholder strings such as XXX or a blank lot field, document properties naming another product, a test row belonging to another molecule's specification, mismatched fonts or table borders, page numbering that claims one page while referring to attachments, and a PDF creation timestamp preceding the analysis it reports. None proves the numbers wrong; all mean the document was assembled rather than issued, which is the finding to record.",
        ], """<table class="data-table">
<thead><tr><th>Fingerprint</th><th>What it suggests</th><th>How to test</th></tr></thead>
<tbody>
<tr><td>Identical values to two decimals</td><td>Reused template</td><td>Compare five consecutive lots</td></tr>
<tr><td>Placeholder or blank lot field</td><td>Unfinished document</td><td>Read the field, not the PDF</td></tr>
<tr><td>Foreign product name in properties</td><td>Copied source file</td><td>Inspect document metadata</td></tr>
<tr><td>Timestamp before test dates</td><td>Prepared in advance</td><td>Check creation and test dates</td></tr>
</tbody></table>"""),

        ("Method mismatch: the certificate that cannot be reproduced", [
            "Purity numbers are comparable only within a method. A 5-95% acetonitrile gradient over 20 minutes on a 4.6 x 250 mm column at 214 nm reports a different percentage from a 2.1 x 100 mm column at 220 nm with a steeper gradient, because the shorter run resolves fewer species and the longer wavelength responds differently. Neither result is dishonest; they answer different questions with the same word.",
            "The same test name can hide a different calculation. Area normalisation, normalisation with a disregard limit, external standard against a reference peptide and assay by nitrogen content all produce a number a certificate may call purity or content. When a supplier reports 99.1% for one lot and 97.8% for the next, first ask whether the method changed, then whether the integration rules changed, and only then whether the material changed.",
        ], None),

        ("Worked review of a hypothetical lot file", [
            "The file below is hypothetical and shows the order of review, not any supplier: a ten-vial kit of a 5 mg fill. The label reads lot A-2405-03; the certificate reads lot A-2405-02. Purity is reported as 99.1% with the method cell blank. Water is reported as 0.4% with no method or basis. Assay is 99.2% as is. The spectrum shows one ion at m/z 742.6 with no charge label. The release date is nine days before the last test date.",
            "The lot mismatch comes first because it defeats the rest: the certificate may be valid for a different fill. The blank method cell makes purity unrepeatable. An assay of 99.2% as is with 0.4% water leaves no room for counter-ion in a peptide that must carry one, so either the basis is not as stated or the number is not an assay. The unassigned ion leaves identity resting on an uncharged mass, and the date inversion suggests release preceded the end of testing. The conclusion is a hold with numbered requests, not a rejection.",
        ], """<table class="data-table">
<thead><tr><th>Finding</th><th>Category</th><th>Request</th></tr></thead>
<tbody>
<tr><td>Lot on label differs from certificate</td><td>Identity</td><td>Certificate for the shipped lot and fill record</td></tr>
<tr><td>Purity without method</td><td>Method</td><td>Method summary and chromatogram</td></tr>
<tr><td>Water without method or basis</td><td>Basis</td><td>Karl Fischer result with sample basis</td></tr>
<tr><td>Assay and water leave no counter-ion</td><td>Arithmetic</td><td>Assay basis and counter-ion statement</td></tr>
<tr><td>Unassigned ion in spectrum</td><td>Identity</td><td>Full spectrum with charge states</td></tr>
<tr><td>Release before test completion</td><td>Dates</td><td>Corrected release date and explanation</td></tr>
</tbody></table>"""),

        ("Asking the supplier: what a usable reply contains", [
            "A request should be written, numbered and specific, and should ask for documents rather than reassurance. A question naming the lot, the field, the attachment and the format can be answered; a question asking for confirmation of quality cannot. Keep the list short enough to answer in one pass, and send it to a named person, because silence is easier to maintain than a refusal.",
            "A usable reply acknowledges each point, explains the cause, states whether other lots are affected, and issues a controlled revision with a revision number and a reason. A reply that reissues the certificate with a corrected number and no explanation has answered the question and created a new one. A reply that cites certification, offers a discount or stops answering is evidence about the quality system, and should be recorded rather than argued with.",
        ], None),

        ("Release, hold and reject: turning findings into a decision", [
            "Three outcomes are enough. Release requires every mandatory field present, the lot matching across documents, results inside limits and arithmetic that is consistent. Hold covers defects that are administrative or explicable: a missing method, a date error, a transposed digit, an attachment filed under another code. Reject covers a result outside specification, a failed identity, or a lot that cannot be tied to the pack after a reasonable attempt.",
            "Holds are common and rejections are rare, and treating a hold as a rejection wastes a lot. A hold should name the condition that closes it, the person who may close it and a date by which the material will be released or returned. While it is open, segregate the material and do not use it for the intended work. Record the decision with reasons; the next reviewer will need them.",
        ], """<table class="data-table">
<thead><tr><th>Decision</th><th>Trigger</th><th>Action</th></tr></thead>
<tbody>
<tr><td>Release</td><td>Fields complete, lot matches, results in limit</td><td>File the document set and release the pack</td></tr>
<tr><td>Hold</td><td>Missing or inconsistent field with a plausible cause</td><td>Segregate, request documents, set a close date</td></tr>
<tr><td>Reject</td><td>Result outside limit, failed identity, untraceable lot</td><td>Return or quarantine, notify purchasing</td></tr>
</tbody></table>"""),

        ("Recording the review so it survives an audit", [
            "A review that is not recorded did not happen. The record can be one page: date, reviewer, the document identifiers and revisions examined, the checks performed, findings with severity, requests sent and replies received, the decision and the condition that would change it. Store documents as received, not only the corrected versions: the difference is the finding and the history is the evidence.",
            "The record becomes the baseline for repeat orders. When the second lot arrives, comparison is against the first review rather than memory: same method, same limits, same supplier statements. A change without a change note begins the next review; a trend across three lots is more useful than any single certificate.",
        ], None),

        ("Where these checks sit in the buying sequence", [
            "Document review works best before money moves. At the request stage, ask for a certificate from a recent lot and read it as a sample of the documentation system. At quotation, confirm the specification version, fill and pack, and ask that the quoted lot be reserved. At purchase order, make the lot-specific certificate, chromatogram, spectrum and method summary deliverables.",
            "At receipt, match the four identifiers and file the documents with the goods. The sequence costs a few emails; skipping it costs material that cannot be released and a file that cannot be reconstructed. Resistance at quotation is cheaper to discover then than after customs clearance.",
        ], None),

        ("What the document cannot establish", [
            "A certificate speaks to the tests it reports. It does not establish sterility, endotoxin content, viral safety, country of origin, chain of custody or long-term stability, unless those tests appear with methods and limits. Nor can it establish that the vial contains the material tested; only the lot link, retain samples and an audit can approach that question.",
            "The review described here tests internal consistency, not truth. It catches documents assembled carelessly or copied, and forces the questions a laboratory should be able to answer. It is a purchasing and quality-control practice, not a regulatory determination and not legal advice; the requirements that apply depend on jurisdiction, intended use and the buyer's own quality system.",
        ], None),
    ],
}
