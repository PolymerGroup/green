# -*- coding: utf-8 -*-
"""B5 supplement: deeper technical sections for the custom fill/finish note.

Content is data only; notes.py renders it. Kept in a separate module so the base
article (notes_batch2.py) is not modified. Each entry maps a note slug to a list
of (heading, paragraphs, table-or-None) tuples that are appended to the base
note's sections.
"""

EXTRA = {
    "custom-peptide-fill-finish": [
        ("Container and closure: three decisions, not one", [
            "A quotation usually names one thing, \"2 mL vial\", but the pack is three parts. The body is glass under ISO 8362-1 (tubing) or 8362-4 (moulded); the closure is an elastomeric stopper under ISO 8362-2 and USP &lt;381&gt;; the seal is an aluminium cap under ISO 8362-3. Any part can change while the others stay identical, so each needs its own specification line.",
            "For a lyophilized peptide the default body is Type I borosilicate glass under USP &lt;660&gt;. The powder sits against the wall for the whole shelf life, and leached alkali raises the reconstituted pH. Type II soda-lime relies on a surface treatment meant for products that wet the wall uniformly, a weaker fit for a dry cake. Closure choice follows the same logic: a film-coated butyl stopper reduces sorption, a two-leg design lets vapour escape in primary drying, and silicone oil can shed particles and adsorb peptide.",
        ], """<table class="data-table">
<thead><tr><th>Layer</th><th>Reference</th><th>Question to put in the spec</th></tr></thead>
<tbody>
<tr><td>Body</td><td>ISO 8362-1 / 8362-4; USP &lt;660&gt;</td><td>Which glass type and hydrolytic class?</td></tr>
<tr><td>Closure</td><td>ISO 8362-2; USP &lt;381&gt;</td><td>Which elastomer, filmed, one or two legs?</td></tr>
<tr><td>Seal</td><td>ISO 8362-3</td><td>Are crimp height and diameter recorded?</td></tr>
<tr><td>Lubricant</td><td>Supplier specification</td><td>Silicone present or absent, and why?</td></tr>
</tbody></table>"""),

        ("What a fill validation must actually prove", [
            "Fill weight and label claim are different numbers. The label states peptide mass; the weighed fill is the whole dry mass, bulking agent and lyoprotectant included. If a 5 mg vial holds a cake that is one fifth peptide, the checkweigh target is 25 mg, and a record reporting \"5 mg fill\" without the peptide fraction cannot be audited. Ask for the fraction so the two reconcile.",
            "Gravimetric control usually takes the tare from a sampled set of empty vials rather than weighing every vial twice, because extra handling exposes hygroscopic powder to room humidity. Resolution must suit the fill: 0.1 mg readability on a 25 mg target is 0.4% per division, while a 2 mg fill needs 0.01 mg and a draft shield. The plan should name the tolerance, the sample size and the statistic, and a ±5% limit checked by attributes under ISO 2859-1 is not the same control as a variables plan under ISO 3951-1, so ask for the mean and standard deviation across recent lots.",
            "Container closure integrity belongs with it: a correctly weighed vial in a leaking pack is a failed unit. USP &lt;1207&gt; describes deterministic methods, run on the crimped unit and again after shipping simulation.",
        ], """<table class="data-table">
<thead><tr><th>Attribute</th><th>Record</th><th>What the buyer should see</th></tr></thead>
<tbody>
<tr><td>Fill weight</td><td>Per-unit or sampled weights</td><td>Target, tolerance, sample size</td></tr>
<tr><td>Peptide fraction</td><td>Formulation record</td><td>mg peptide per mg of powder</td></tr>
<tr><td>Capability</td><td>Recent lots, mean and SD</td><td>Distribution, not one pass/fail</td></tr>
<tr><td>Integrity</td><td>Method and result</td><td>Deterministic method, when tested</td></tr>
</tbody></table>"""),

        ("Label and artwork as a batch record", [
            "Artwork is a controlled document, not an image file. The buyer should approve a numbered revision of the master at 100% scale, because small text that looks acceptable on a monitor is unreadable on a 2 mL vial. Wording, layout or stock changes create a new revision, and the superseded file should be withdrawn from the print queue.",
            "Variable data is the usual failure point. If lot and dates are printed during filling, the print sample belongs in the batch record. If the label is pre-printed with a blank field, a sheet of \"5 mg\" labels is physically identical to a sheet of \"10 mg\" labels and only reconciliation separates them. Count labels issued, used, damaged and destroyed, and document line clearance between lots. If the buyer's quality system needs a machine-readable code, specify the symbology, the encoded data and a print grade checked with a verifier, not a handheld scanner.",
            "Stock follows storage: freezer-grade synthetic labels suit vials held at −20 °C, because paper lifts at the edges after a freeze–thaw cycle.",
        ]),

        ("Kit assembly and the kit bill of materials", [
            "A kit is a new SKU built from component lots, and its traceability runs through the kit bill of materials. The BOM lists each component with its specification, lot and quantity per kit; the assembly record reconciles what was issued against what was packed. Without that pair, a kit lot number points to a carton, not the vials inside it.",
            "Two controls make it auditable. A final count against the BOM is the only direct evidence against a nine-vial kit, and a gross weight check on the carton is an independent second check, since one missing vial shifts the weight beyond the carton tolerance. Expiry is the other control: a kit expires with its earliest component, so a diluent or insert with a shorter life sets the kit date.",
        ], """<table class="data-table">
<thead><tr><th>BOM field</th><th>Example entry</th><th>Control point</th></tr></thead>
<tbody>
<tr><td>Component</td><td>2 mL Type I vial, 5 mg fill</td><td>Component lot recorded</td></tr>
<tr><td>Quantity</td><td>10 per kit</td><td>Count at packing</td></tr>
<tr><td>Diluent</td><td>Included or not, own lot</td><td>Shortest expiry governs</td></tr>
<tr><td>Insert</td><td>COA copy, SDS</td><td>Version matches lot</td></tr>
</tbody></table>"""),

        ("Lyophilization: attributes the buyer receives", [
            "The buyer does not buy a cycle, but the cycle sets attributes the buyer receives. The frozen concentrate has a glass transition temperature (Tg') and a collapse temperature (Tc); primary drying runs below Tc, commonly by 2–5 °C, at a chamber pressure near 50–150 mTorr, and secondary drying removes bound water at a higher shelf temperature. A shorter cycle is a process change with a moisture question attached.",
            "Three attributes belong in the specification. Residual moisture by Karl Fischer under USP &lt;921&gt;, because moisture drives hydrolysis and aggregation, and loss on drying is not the same measurement. Cake structure against a defined defect list, so a slightly shrunken cake is separated from collapse or meltback, which shows the batch exceeded Tc. Reconstitution time at a stated volume, because a cake that is hard to wet is a handling defect even when the certificate is clean.",
            "Scale is separate: a 2 mL and a 10 mL vial differ in cake thickness and heat transfer, so a transferred cycle is a change, not a copy.",
        ]),

        ("Change classification and comparability", [
            "Not every change deserves the same process. A workable classification separates administrative changes that never touch the product, minor documentation changes, major changes to container, closure, label stock, fill site or validated fill range, and critical changes to peptide source, synthesis route or a specification limit. Each class needs a notification window and a defined evidence set, agreed before the first order.",
            "For a major change, ask for a side-by-side comparison across identity, purity, peptide content, moisture, fill weight distribution and container closure integrity, on at least one lot before and after. One passing lot does not prove equivalence, but a supplier that cannot produce the comparison has no comparability record. The notice should state the first affected lot and whether released stock is affected.",
        ]),

        ("A worked specification: 5 mg per vial, ten vials per kit", [
            "The table below shows one illustrative configuration. The numbers are example acceptance criteria chosen to show the structure, not results from any lot, and each would be replaced by the buyer's own requirement.",
            "Read the fill line before the label line. If the cake is one fifth peptide, the label says 5.0 mg while the checkweigh target is 25.0 mg; a project that writes \"5 mg fill\" into the batch record and \"5 mg\" on the label has left the reconciling number unstated. The kit total follows from the count: ten vials at 5.0 mg is 50 mg per kit.",
        ], """<table class="data-table">
<thead><tr><th>Field</th><th>Example entry</th></tr></thead>
<tbody>
<tr><td>Label claim</td><td>5.0 mg peptide per vial</td></tr>
<tr><td>Dry mass</td><td>25.0 mg per vial, 20% peptide</td></tr>
<tr><td>Fill control</td><td>25.0 mg ±5%, 100% checkweigh</td></tr>
<tr><td>Container</td><td>2 mL Type I glass, 13 mm finish</td></tr>
<tr><td>Closure</td><td>Two-leg butyl stopper, aluminium seal</td></tr>
<tr><td>Moisture</td><td>Not more than 3.0%, Karl Fischer</td></tr>
<tr><td>Kit</td><td>10 vials, 50 mg peptide per kit</td></tr>
<tr><td>Label</td><td>Fill, lot, storage, research-use text; revision A</td></tr>
</tbody></table>"""),
    ],
}
