# -*- coding: utf-8 -*-
"""B4 extension: additional due-diligence sections for the supplier verification note.

Content is data only; notes.py renders it. Kept in a separate module so the base
article in notes_batch1.py is not modified.

The base article answers "what should a supplier be able to show?". These sections
answer the next questions: how to read the file that actually arrives, how much
weight each record carries, how entity and brand can differ, how to follow a COA
back to its chromatogram and spectrum, what to do when a supplier changes process,
which reassuring signals are false positives, and how first-order review differs
from ongoing monitoring.
"""

EXTRA = {
    "verify-research-peptide-supplier": [
        ("Reading the vendor file you actually receive", [
            "A vendor file is the set of records that arrives before a first order: an entity document, a specification, a lot COA, a chromatogram, a spectrum, an SDS, a label image and a quotation. Reviewing it is a comparison exercise. Every record has to agree with the others and with the material offered, and the work is to find where it does not.",
            "A plausible case: a buyer requests a 5 mg ten-vial kit and receives a registration extract, a specification, a COA, a chromatogram, a spectrum screenshot, an SDS and a quotation. Side by side, four problems appear. The COA lot code is not the code on the label image. The chromatogram carries a peak table and no method header. The spectrum shows one ion with no charge label. The SDS names a salt form the specification does not.",
            "No single finding proves the material is wrong; each one limits what the file can support. A lot mismatch may mean the COA describes another fill. A missing method makes the purity figure unrepeatable. An unassigned ion leaves identity resting on a number. A salt difference leaves net peptide per vial undefined. The reply is a numbered request: the lot code convention, the method table, the full spectrum with charge states, one salt form named on both documents, and written confirmation that the quoted lot is reserved.",
        ], None),

        ("How much weight each record carries", [
            "Documents are not equal. Rank them by proximity to the lot and by whether a second reviewer could re-read them. A chromatogram with method and injection data is stronger than a summary line. A summary is stronger than a policy. A policy is stronger than a verbal assurance. A management-system certificate belongs in another column entirely: it says how a site is organized, not what is in the vial.",
            "A workable rule gives weight only when a record is lot-specific, method-bearing, internally consistent and attributable to a named entity. A file that fails the lot link cannot score highly on presentation. Keep two scores, system evidence and lot evidence, and let a failed mandatory item cap the total. A five-step scale is enough: absent, asserted, partial, complete, complete and independently checkable. A conditional pass needs every mandatory item at partial or better, with a dated action to close each gap.",
        ], """<table class="data-table">
<thead><tr><th>Evidence class</th><th>Can establish</th><th>Cannot establish</th></tr></thead>
<tbody>
<tr><td>Lot chromatogram with method</td><td>Purity under one stated method</td><td>Another method or identity</td></tr>
<tr><td>Lot COA summary</td><td>Results as reported</td><td>Whether they are repeatable</td></tr>
<tr><td>Management certificate</td><td>Process discipline at a site</td><td>Contents of a vial</td></tr>
<tr><td>Catalogue or web page</td><td>Commercial intent</td><td>Any link to a batch</td></tr>
</tbody></table>"""),

        ("Brand, legal entity and the site behind them", [
            "Three configurations recur. In the simplest, the brand is the manufacturer's trading name and one entity appears on the quotation, invoice, COA and SDS. In the second, the brand is an independent trading company: the COA is issued by the manufacturer while the invoice comes from the trader. In the third, the brand presents as a manufacturer and contracts a third-party site, so the COA carries the brand's specification while the batch was made elsewhere.",
            "Each configuration changes what the file must contain. A trader needs a written link to the maker: a letter of authorization, a named release agent, or a statement of who signs the COA and who answers a complaint. A contract-made brand needs the site named on the COA and a change-notice commitment. Ask who owns the specification, who releases the batch and where the record sits. A trader that cannot answer a complaint about a batch it never made is not automatically disqualifying, but the buyer should know before the first order.",
        ], """<table class="data-table">
<thead><tr><th>Configuration</th><th>Contracts with buyer</th><th>Issues the COA</th><th>Extra record</th></tr></thead>
<tbody>
<tr><td>Manufacturer brand</td><td>Manufacturer</td><td>Manufacturer</td><td>None</td></tr>
<tr><td>Independent trader</td><td>Trader</td><td>Manufacturer</td><td>Written link to maker</td></tr>
<tr><td>Contract-made brand</td><td>Brand owner</td><td>Brand or site</td><td>Site name, change notice</td></tr>
</tbody></table>"""),

        ("Following the COA, HPLC and MS chain", [
            "A COA is a summary; the chromatogram and the spectrum are measurements. Follow the chain from pack to raw data in one direction: vial label lot, COA lot, chromatogram sample name and injection, spectrum at the peak apex. A break at any link leaves the reported numbers unsupported for that pack.",
            "Chromatogram checks: time and signal axes with units; a method header naming column, mobile phase, gradient, flow, temperature, wavelength and injection volume; an integration table whose areas and percentages agree; a visible baseline. A page image of one peak with a percentage typed beneath it is a claim. A 214 nm trace with no minor peaks is a reason to ask about detector gain and integration threshold.",
            "Spectrum checks: charge states labeled; isotope spacing consistent with the assigned charge; deconvoluted mass against the calculated mass within tolerance; adducts identified rather than counted as impurities; and the spectrum tied to the same injection as the chromatogram. Sodium near 22 Da, potassium near 38 Da and trifluoroacetate near 113 Da are ordinary, not synthesis failures. A file that offers only a COA with a purity figure and the word confirmed has summarized the work without exposing it. See the <a href=\"/researchnotes/peptide-coa-red-flags\">COA red-flag reference</a> and <a href=\"/researchnotes/peptide-batch-traceability\">batch traceability</a>.",
        ], None),

        ("Change control after approval", [
            "A supplier's process is not frozen when the file is approved. Change control decides which later differences must be reported. Typical triggers: a different synthesis site or scale, a new resin or amino acid source, a revised purification or lyophilization cycle, a different fill site, a new vial or closure, a new column or method, a changed specification limit and a subcontractor.",
            "Ask for a written commitment before the first order: prior notice for site, method and specification changes; batch notice for anything that touches release testing; and a re-qualification package for a site change. Define the buyer's response in advance. A notified change may need identity, purity and water on the first affected lot. A site change should restart the deeper review. Unnotified change appears as drift: a retention time outside the historical window, a new impurity, a different water content, a COA revision carrying a new method code. Each is a question, not proof of substitution.",
        ], None),

        ("Common false positives", [
            "Several signals feel like verification without being evidence about a lot. An ISO 9001 certificate describes a management system and does not identify a vial. A third-party report is strong only when the sample can be traced through a sample identifier and the laboratory's report number. A local warehouse or telephone number is logistics, useful for returns and not for batch control. A large catalogue reflects a business model rather than a quality system.",
            "Others are quieter. A fast, detailed reply shows sales capability. A long-standing domain shows continuity. Escrow or card payment protects the transaction, not the material. A GMP or USP claim on a research-use product usually borrows language from another context, because each comes with documentation the supplier would have to show. A COA that reproduces the catalogue specification exactly on every lot is a target copied into a result. The answer to each signal is the same: turn it into a question about the lot.",
        ], """<table class="data-table">
<thead><tr><th>Signal</th><th>Actually shows</th><th>Better question</th></tr></thead>
<tbody>
<tr><td>ISO 9001 certificate</td><td>Site management system</td><td>Which lot record does it cover?</td></tr>
<tr><td>Third-party report</td><td>A sample result</td><td>What sample ID ties it to the lot?</td></tr>
<tr><td>Local warehouse</td><td>Logistics only</td><td>Who releases the batch?</td></tr>
<tr><td>GMP or USP wording</td><td>A claim from another context</td><td>Which certificate supports it?</td></tr>
</tbody></table>"""),

        ("First-order review versus ongoing monitoring", [
            "A first-order review is deep and one-off; ongoing monitoring is thin and repeated, and the two use different instruments. The first examines the entity, the specification, the full record chain, one method-level conversation and a physical check of the pack. The second checks the lot match, the COA revision, appearance, the label and, where the buyer runs its own analysis, retention time and water content.",
            "Record a few counts per supplier: shipments that arrived with a lot-specific COA, shipments where the label lot matched the COA, days to close a documentation query, change notices received in a year, repeat deviations. These are counts rather than statistics, and the trend is the useful part. Re-verify annually or on a trigger such as a site change, an ownership change, a complaint or a new product family. A pass is scoped to a product, pack, lot and date.",
        ], None),
    ]
}
