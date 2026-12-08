# -*- coding: utf-8 -*-
"""Additional chromatogram sections for BATCH2["read-peptide-hplc-chromatogram"].

Kept in a separate module so the base article in notes_batch2.py stays readable.
Each entry mirrors the (heading, paragraphs, table-or-None) shape used by the
note renderer: the heading is escaped, the paragraphs are rendered as HTML when
the note is rich, and the optional table string is inserted as raw markup.
"""

EXTRA = {
    "read-peptide-hplc-chromatogram": [
        ("Peak shape: asymmetry, overload and secondary retention", [
            "A peak is more than a position and an area. The USP tailing factor, taken at 5% of peak height, is T = W0.05 / (2f), where W0.05 is the full width there and f is the distance from the leading edge to the apex. A value of 1.0 is symmetrical; 1.2 means the trailing half-width is 40% greater than the leading half-width, which corresponds to an asymmetry factor of roughly 1.4 at 10% of height.",
            "Direction identifies the cause. Fronting with a steep leading edge usually means overload: too much peptide on the column, or a sample dissolved in a stronger solvent than the mobile phase. Tailing with a long rear edge points to secondary retention, from residual silanols above pH 4, metal chelation on histidine- or cysteine-rich sequences, or a blocked frit. A shoulder is usually a co-eluting impurity.",
        ], None),
        ("Plate count and resolution: a square-root lever", [
            "Efficiency is calculated from the peak: N = 16 x (tR / W)^2 with the tangent width, or 5.54 x (tR / W0.5)^2 at half height. Because the width grows with retention, N is not a fixed property of a column; it belongs to a column, a method and a peak. In gradient elution the band is compressed on-column, so the plate count is an apparent value set mainly by gradient slope, flow and injection volume.",
            "Resolution is Rs = 2 x (tR2 - tR1) / (W1 + W2), with 1.5 as baseline and 2.0 as a working target. The Purnell form, Rs = (sqrt(N)/4) x (alpha - 1) x (k2/(1 + k2)), shows why plate count is a weak lever: efficiency enters as a square root, so doubling N buys about 41%, while selectivity moving from 1.05 to 1.10 roughly doubles its term. A pair at Rs 1.2 is fixed through pH, ion-pair, gradient slope or chemistry, not a longer column.",
        ], """<table class="data-table">
<thead><tr><th>Metric</th><th>Formula</th><th>What it depends on</th><th>Common misuse</th></tr></thead>
<tbody>
<tr><td>Theoretical plates</td><td>16(tR/W)^2</td><td>Column, method, retention</td><td>Compared across methods</td></tr>
<tr><td>Resolution</td><td>2(tR2-tR1)/(W1+W2)</td><td>Selectivity and efficiency</td><td>Quoted without the pair</td></tr>
<tr><td>Selectivity</td><td>alpha = k2/k1</td><td>Chemistry, pH, gradient</td><td>Ignored for plate count</td></tr>
</tbody></table>"""),
        ("Gradient artifacts that are not sample peaks", [
            "A gradient read at 214 nm is never a flat line. The mobile phase absorbs at that wavelength: trifluoroacetic acid has a strong low-UV absorbance, and the background it produces changes with solvent composition, so the baseline drifts and bends where the gradient changes slope. Peaks that appear at the same retention time in a blank gradient injection belong to the method, not to the sample, and counting them as impurities overstates the profile of every lot.",
            "Dwell volume is the artifact most often lost in transfer. The gradient forms at the pump but reaches the column after the dwell volume divided by the flow, so a 0.5 mL and a 2.5 mL system differ by two minutes at 1.0 mL/min. The opening of the run is effectively isocratic, which is why an early peptide shifts by more than a minute between instruments while the later peaks move with it. System peaks near the solvent front and ghost peaks share that fixed-time signature; a blank after the top standard separates them from analyte.",
        ], None),
        ("Integration: baseline mode and the denominator", [
            "Area percentage is the main peak area divided by the sum of the integrated areas. Every term in that sentence is a decision: where the main peak starts and ends, which baseline is drawn, whether a shoulder counts as one peak or two, and the disregard limit below which peaks are not reported. Two analysts can report 97.8% and 98.4% from the same raw file without either being careless, so the integration method should be fixed before the first lot is released.",
            "Baseline mode changes small-peak recovery. Valley-to-valley integration is forgiving and can absorb a 0.2% impurity into the tail of the main peak; a perpendicular drop is stricter and can recover more impurity while under-reporting the main peak; tangent skim is the mode most sensitive to judgement. The method should name the mode, the slope sensitivity and the minimum area, and apply them unchanged to every lot. Area percentage is also a response percentage, not a mass percentage: it assumes equal absorptivity at the detection wavelength, which fails for oxidised, deamidated or truncated forms.",
        ], None),
        ("System suitability: limits, dates and margin", [
            "Suitability limits belong to the method and are set during validation: resolution of at least 1.5 from the nearest specified impurity, a tailing factor of no more than 2.0, a method-specific plate-count floor, and five or six replicate injections with an area RSD of no more than 2.0% and a retention-time RSD of no more than 1.0%. Suitability run on the day proves the system was fit then, not that the method was validated or that the same integration was used. Values without limits cannot be judged, and the sentence 'system suitability met' without the table is an assertion.",
        ], """<table class="data-table">
<thead><tr><th>Parameter</th><th>Typical criterion</th><th>What failure suggests</th></tr></thead>
<tbody>
<tr><td>Resolution</td><td>At least 1.5</td><td>Aging column or mobile-phase error</td></tr>
<tr><td>Tailing factor</td><td>No more than 2.0</td><td>Secondary interaction or overload</td></tr>
<tr><td>Plate count</td><td>Method-specific minimum</td><td>Column damage or void</td></tr>
<tr><td>Area RSD, n = 5</td><td>No more than 2.0%</td><td>Injection or detector fault</td></tr>
</tbody></table>"""),
        ("Carryover and sequence order", [
            "Carryover is material left in the needle, loop or column by an earlier injection and eluted in a later one. It scales with the concentration that preceded it, so it is worst immediately after the highest standard, and it is usually larger for a hydrophobic peptide than for a small molecule, because retention also means adsorption to surfaces. The controls are mechanical: a needle wash in a solvent stronger than the sample, a larger flush volume and a blank after the top standard. Acceptance is commonly a blank peak no larger than 0.1% of the preceding main peak area.",
        ], None),
        ("Method transfer: reproduce selectivity, not the timetable", [
            "Transferring a peptide method means reproducing selectivity. Column chemistry, particle size, dimensions, temperature, mobile-phase pH, ion-pair concentration and dwell volume all move the profile, and a method that runs comfortably on one system can fail suitability on another. Gradient volume should stay proportional to column volume, pi x r^2 x L, and flow should scale with cross-sectional area for the same linear velocity. A 4.6 x 250 mm column holds about 4.2 mL; a 2.1 x 100 mm column holds about 0.35 mL, roughly twelve times less, so the same program is about twelve times steeper in column volumes and the gradient time has to be shortened to match.",
        ], None),
        ("A worked interpretation of a hypothetical record", [
            "The numbers below are hypothetical and show the order of checks, not a measured lot. A main peak at 15.8 minutes has an area of 8,420 mAU.s and a base width of 0.60 minutes; an impurity at 14.6 minutes has an area of 96 and a width of 0.55; a late peak at 18.9 minutes has an area of 21. Total area is 8,537, so the area percentages are 98.63, 1.12 and 0.25. Relative retention is 14.6 / 15.8 = 0.92, resolution is 2 x 1.2 / (0.55 + 0.60) = 2.09, and the plate count is 16 x (15.8 / 0.60)^2, about 11,100.",
            "Read in order. The main peak dominates the UV response, and the impurity at 0.92 relative retention is resolved and should be identified, because that proximity is consistent with a deletion, an acetylated form or a deamidated form, and UV cannot say which. The peak at 1.20 relative retention is the kind a shorter run would miss entirely. The record supports one statement: under this method the main peak carries 98.6% of the integrated UV response, with one resolved impurity at 1.1% and one at 0.25%. It does not establish identity, content or stability.",
        ], """<table class="data-table">
<thead><tr><th>Observation</th><th>Question to ask</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Impurity at RRT 0.92</td><td>What mass does it carry?</td><td>Structural relatives co-elute</td></tr>
<tr><td>Resolution 2.09</td><td>Which pair is critical?</td><td>Resolution is pair-specific</td></tr>
<tr><td>98.6% by area</td><td>Same integration rules as prior lots?</td><td>Trends need fixed settings</td></tr>
<tr><td>Run ends at 30 minutes</td><td>Were later peaks checked?</td><td>Short runs hide hydrophobics</td></tr>
</tbody></table>"""),
    ],
}
