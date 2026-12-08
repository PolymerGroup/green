# -*- coding: utf-8 -*-
"""B7 extension: CBD isolate identity, purity and handling.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here.

The base note establishes that the catalogue CBD isolate is a research-grade
crystalline powder, that its documentation is lot-specific, and that import,
licensing and possession requirements vary by jurisdiction and are the buyer's
to confirm. These sections supply the analytical and handling detail behind
those statements: molecular identity and its close neighbours, the difference
between area percent, potency by mass and total cannabinoids, the isolate and
full-spectrum vocabulary, extraction and residual solvent, light, heat, oxygen
and moisture, weighing and sampling hygiene, and the documents a laboratory
buyer can actually audit.

The note deliberately stops short of legal interpretation. No statement here
describes what is permitted, licensed or lawful in any country, state or
region, and no regulatory limit is asserted as fact. Method references such as
ICH Q3C are cited as technical guidance that manufacturers commonly adopt, not
as law, and the numerical limits quoted are those of the guideline.

All numerical examples are explicitly hypothetical arithmetic. They are not
measurements from any lot and must not be quoted as analytical results.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, so it
is already present in NOTE_BY_SLUG when the extension modules are imported):

    from notes_b7_cbd_a import EXTRA as B7_CBD_A_EXTRA
    for _slug, _sections in B7_CBD_A_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "cbd-isolate-jurisdiction": [
        ("Identity: one molecule, not a plant fraction", [
            "Cannabidiol is a single molecule, not a plant fraction: formula C21H30O2, molecular weight 314.46 Da, CAS 13956-29-1. Its structure is a terpenophenol, a resorcinol ring carrying a pentyl chain and a monoterpene-derived ring. The isolate is that molecule in crystalline form, a white to off-white powder melting near 66 to 67 degrees Celsius, practically insoluble in water and soluble in ethanol and lipids. Identity rests on orthogonal evidence, not appearance: retention against a certified standard, an accurate mass or fragmentation pattern, and where offered, nuclear magnetic resonance and infrared spectra.",
            "Close neighbours matter. Cannabidiolic acid, CBDA, formula C22H30O4 and molecular weight 358.47 Da, carries a carboxylic acid that decarboxylates on heating. Delta-9-tetrahydrocannabinol has the same formula and molecular weight as CBD, being an isomer with a different ring closure and double-bond position. Cannabigerol, cannabinol, cannabichromene and cannabidivarin sit close in mass. Because CBD, THC and CBC share a nominal mass, one mass spectrum cannot separate them; a C18 separation with ultraviolet detection near 228 nm, or a tandem method with qualified transitions, carries the identification.",
        ], None),
        ("Purity, assay and the cannabinoid profile", [
            "Ninety-nine percent pure is at least three claims. Area percent is the main peak as a share of integrated area in one chromatogram at one wavelength, normalised to what was detected, and it cannot see water, residual solvent or inorganic residue. Potency by mass is the mass of CBD per mass of sample against a certified standard, and it is the figure that should drive a calculation. Total cannabinoids is a sum of quantified peaks, a composition statement rather than a purity statement. A certificate that prints a number without naming which one it is has not answered the question.",
            "A mass balance makes the difference visible. Assay plus water plus residual solvent plus inorganic residue plus unassigned mass should approach 100 percent. A lot at 99.2 percent by area may be 94 percent CBD by mass once 3.5 percent water and 1.4 percent ethanol are counted, so a buyer calculating from area overstates the material. The profile belongs beside the assay, with each minor cannabinoid at its limit of quantification and total THC as THC plus 0.877 times THCA on a dry basis. That factor is the ratio 314.46 to 358.47, putting acid and neutral forms on one scale.",
        ], """<table class="data-table">
<thead><tr><th>Figure</th><th>What it measures</th><th>What it cannot show</th></tr></thead>
<tbody>
<tr><td>Area percent</td><td>Main peak share of the integrated area</td><td>Water, solvent, non-absorbing material</td></tr>
<tr><td>Potency by mass</td><td>CBD mass per mass of sample</td><td>Whether the peak is CBD</td></tr>
<tr><td>Total cannabinoids</td><td>Sum of quantified cannabinoid peaks</td><td>Purity of the main component</td></tr>
</tbody></table>"""),
        ("Isolate, broad spectrum and full spectrum", [
            "The three spectrum words describe composition, not grades. An isolate is one purified cannabinoid, commonly 98 or 99 percent by area, with no terpenes and no other cannabinoids above trace. A full spectrum material is an extract retaining the native minor cannabinoid and terpene fraction, and usually some THC. Broad spectrum is the loosest term: it usually signals a THC-reduced distillate with other cannabinoids retained, yet a blend of isolates with added terpenes can carry the same word. Ask for the profile and read the profile, not the label.",
            "The choice follows the study. An isolate fixes the starting composition, so a response can be tied to a known amount of one molecule and a second lot should behave similarly. A full spectrum reflects a native extract but varies between lots in exactly the minor components of interest, which makes dose control harder. The idea that minor cannabinoids and terpenes modify CBD activity is widely discussed and is not established as a measurable product attribute, so it does not belong in a specification. Neither form is better in general.",
        ], None),
        ("Extraction solvents and residual solvent", [
            "The extraction route shapes the residue. Ethanol leaves an ethanol residue that is easy to strip and to measure. Supercritical carbon dioxide leaves little solvent but co-extracts waxes and lipids, which are usually removed by winterisation in ethanol, so the ethanol question returns downstream. A hydrocarbon route leaves a class 2 solvent that must be stripped and demonstrated. Decarboxylation temperature, vacuum and the final drying step decide how much volatile material remains, and crystallisation can trap solvent that gentle drying will not release. A residual solvent result describes a process as much as a lot.",
            "The ICH Q3C guideline classifies solvents and gives concentration limits that many manufacturers adopt as specification references; it is guidance, not law, and does not replace a buyer's own requirements. Class 1 solvents such as benzene are avoided. Class 2 solvents such as hexane and toluene are limited, at 290 and 890 parts per million respectively. Class 3 solvents such as ethanol and acetone are treated as low toxicity, near 5,000 parts per million. Headspace gas chromatography with flame ionisation or mass spectrometric detection is usual, and each solvent should appear with its own result, limit and limit of quantification.",
        ], None),
        ("Light, heat, oxygen and moisture", [
            "CBD is a lipophilic phenol with an electron-rich resorcinol ring, and that ring is where oxidation starts. In solution, ultraviolet light drives photodegradation, so amber glass, an opaque outer container and short bench exposure are the practical controls. Heat is more nuanced: the crystalline solid is robust at ordinary storage temperatures, but heat accelerates oxidation and, in acidic formulations, can promote cyclisation and isomerisation toward THC, which matters wherever a total THC limit applies. Strong acids, prolonged high temperature and oxidising excipients are conditions to avoid rather than to test at the end.",
            "Oxygen is the other half of the problem. Headspace oxygen reacts with the solid and with dissolved oxygen in solution, so an inert gas blanket, a small headspace and few openings are worth more than an unqualified stability claim. Moisture is secondary for the crystalline solid, but water activity still governs microbial control and formulation behaviour, and condensation on a cold vial opened too early is a real route to contamination. Store sealed, dry, dark and cool, long term at minus 20 degrees Celsius and working aliquots at 2 to 8 degrees Celsius, and equilibrate before opening.",
        ], None),
        ("Weighing, sampling and cross-contamination", [
            "Cannabinoids are lipophilic and adhesive and carry over on surfaces. Weigh in a designated area with a tared vessel, a clean spatula and an antistatic device, and never return unused material to the stock container. A calibrated balance with a stated minimum weight matters as much as for a peptide, because a small weighing near its lower limit carries a large relative error. Record lot, mass, date and operator, and reconcile the mass drawn against the mass used. Trace THC in a CBD weighing area is a cross-contamination finding, not a rounding issue.",
            "Sampling is where a specification is won or lost. A crystalline powder can segregate by particle size in transit, so a sample from the surface of a drum is not a sample of the drum. Use a sampling thief, sample at several depths or blend before sampling, and retain a reserve portion. Shared equipment needs cleaning verified by analysis rather than by appearance: an ethanol or methanol rinse followed by high-performance liquid chromatography of the rinse is a simple check, and it turns a handling claim into evidence. Sieve fraction and bulk density belong on the record too.",
        ], None),
        ("Documentation that can be audited", [
            "A lot certificate should carry more than a pass. Expect the lot number, the assay by mass and by area, the full profile with limits of quantification, the total THC calculation and its basis, water, residual solvents by name, elemental impurities, microbial results, and the method behind each: instrument, column, mobile phase, wavelength, standard and injection volume. A chromatogram without its method cannot be reproduced. Where a third-party laboratory is named, its accreditation scope should cover the tests reported. Match the certificate lot to the pack lot; a certificate without a lot number is a template.",
            "Beyond the certificate, a practical file includes the safety data sheet for the exact product, the certificate of origin, stability data at the labelled condition rather than a generic claim, and a route for change notification. Documentation does not settle legality. Import permission, licensing, possession and research-use conditions vary by jurisdiction and destination, they are for the buyer to confirm with qualified local advice, and a supplier cannot make that determination for the buyer. This note stays deliberately on the analytical and handling side of that line.",
        ], None),
    ]
}
