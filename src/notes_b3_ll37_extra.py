# -*- coding: utf-8 -*-
"""Extra sections for the LL-37 liquid vs powder Research Note.

Content is data only. EXTRA maps a note slug to a list of
(Heading, [paragraphs], table-or-None) tuples that extend the existing
sections in notes_b3.py without modifying that file.
"""

EXTRA = {
    "ll-37-liquid-vs-powder": [
        ("Amphipathic structure and the handling consequences", [
            "The sequence is not uniform in character. The first six residues (LLGDFF) are hydrophobic and carry two phenylalanines; the central region holds most of the cationic residues, spaced along one face of the helix; the C-terminal segment (LVPRTES) is less charged and contains a proline that breaks regular secondary structure. Composition alone does not predict behaviour, because a scrambled sequence of the same composition would behave differently in solution. The distribution of charge and hydrophobicity is what governs the handling.",
            "In membrane-mimetic solvents the peptide is reported to be largely alpha-helical over roughly residues 2 to 31, with the hydrophobic side chains on one face and the cationic side chains on the other. In ordinary aqueous buffer the helix is less populated, but the amphipathic character still drives behaviour: the hydrophobic face promotes self-association and surface adsorption, while the charged face keeps the peptide soluble and makes it bind anionic surfaces, including filter membranes and chromatography media. A calculated isoelectric point above pH 10 means the charge is lost only at strongly alkaline pH.",
        ], """<table class="data-table">
<thead><tr><th>Region</th><th>Residues</th><th>Character</th><th>Handling implication</th></tr></thead>
<tbody>
<tr><td>N-terminal</td><td>1-6</td><td>Hydrophobic, two Phe</td><td>Adsorption and self-association</td></tr>
<tr><td>Central</td><td>7-31</td><td>Amphipathic helix, Lys/Arg face</td><td>Anionic surface binding</td></tr>
<tr><td>C-terminal</td><td>32-37</td><td>Polar, proline-containing</td><td>Helix boundary</td></tr>
</tbody></table>"""),
        ("Self-association, aggregation and what a clear solution proves", [
            "LL-37 cannot be assumed to stay monomeric at laboratory concentrations. Self-association is reported, and the species range from small oligomers to larger, sometimes fibrillar structures depending on buffer, pH, salt and time. The concentration at which association becomes significant is a property of the system rather than a fixed number, so it has to be established in the buffer and container that will actually be used. A value borrowed from another study may not transfer.",
            "A clear solution is a weak control. Turbidity appears only when aggregates are large enough to scatter light, so a solution can contain dimers or short fibrils and still look clean, and a faint haze may be an undissolved particle rather than degraded peptide. The useful approach is orthogonal: a size separation, a particle method such as dynamic light scattering, and a structural method such as circular dichroism. Interfaces nucleate the process, so shaking, stirring and vortexing are stresses rather than neutral handling.",
        ], None),
        ("Liquid formulation variables: buffer, pH and ionic strength", [
            "A liquid format is a formulation whether or not the supplier calls it one. The buffer sets pH and ionic strength, and both act on the peptide charge. Phosphate buffers near neutrality but precipitates with divalent cations; Tris covers pH 7 to 9 but its pKa is strongly temperature-dependent, so a solution adjusted at room temperature reads higher when cooled; histidine buffers near pH 6 at low conductivity; acetate covers pH 4 to 5.5. The choice should follow the assay rather than a default.",
            "pH sets the charge. Above about pH 9 the charge falls toward the isoelectric point and both self-association and surface binding tend to rise, while at very low pH acid-labile Asp-X bonds become a slow hydrolysis concern. A window of roughly pH 4 to 7 keeps the peptide cationic without either extreme, and it should be confirmed by recovery and aggregate measurements rather than inferred from the sequence. Ionic strength cuts both ways: salt screens repulsion between peptide molecules and can promote association, but it also screens attraction to anionic surfaces.",
        ], None),
        ("Preservatives, excipients and container contact", [
            "A liquid entered more than once needs a preservative or a single-use aliquot plan. In research use the options are phenol, m-cresol and benzyl alcohol for preserved multi-dose formats, sodium azide at 0.02 to 0.05 percent for non-cellular work, and commercial blends. None is neutral. Azide is cytotoxic and inhibits horseradish peroxidase, so it is unsuitable for work that touches cells. Phenol and benzyl alcohol are partly hydrophobic aromatics that can partition into the peptide hydrophobic face and change its association.",
            "Surfactants reduce adsorption, but polysorbate grades can carry peroxide impurities and interfere with mass spectrometry. Container contact is the least visible variable: type I borosilicate releases less alkali than soda-lime glass, siliconized glass and low-binding polypropylene reduce adsorption, and elastomer closures and silicone oil contribute extractables that appear as peaks. At low concentration the surface-to-volume ratio governs the loss, so the same product in a 2 mL vial and in a 10 mL vial is not the same experiment.",
        ], None),
        ("Powder reconstitution and filtration", [
            "A lyophilized cake is not a pure solid. It contains the peptide, the counter-ion left by purification, any lyoprotectant or buffer salt, and residual water, which should be measured by Karl Fischer. A cake that has collapsed or turned sticky has taken up moisture and raises the risk of hydrolysis and caking. A trifluoroacetate salt in unbuffered water gives an acidic solution, often near pH 2 to 3, so a defined pH requires dissolving at higher concentration and diluting into buffer, or dissolving directly in buffer.",
            "Technique matters. Add solvent down the wall rather than onto the cake, swirl or roll rather than vortex, and allow several minutes before concluding that the material is insoluble, because foaming creates an interface where the amphipathic peptide collects. Filtration is optional for a clear solution, but the membrane is not neutral: nitrocellulose and cellulose acetate can carry negative charge and retain the peptide, while polyethersulfone and polyvinylidene fluoride bind less. Pre-wet the membrane and discard the first filtrate; where filtration is not needed, centrifugation removes particles without the loss.",
        ], None),
        ("Adsorption, recovery and the mass balance", [
            "Recovery is the difference between the peptide added and the peptide still in solution, and it usually explains an unexpected result. Loss has three routes: the container wall, the filter or tip, and removal as an aggregate. The first two scale with surface area rather than volume, so a small volume in a large tube can lose a large fraction. Measure at the intended concentration, in the intended container, at two concentrations, because the fraction lost is largest when the peptide is most dilute.",
            "Mitigation has limits. Low-binding polypropylene, siliconized glass, fewer transfers and reverse pipetting help. A carrier protein reduces adsorption but contaminates the sample for mass spectrometry and can dominate a cell assay. Keeping the working solution concentrated and diluting at the point of use is often the most effective control, and the mass balance should include the aggregate fraction: a good filtrate recovery with a grown aggregate peak is not equivalent material.",
        ], """<table class="data-table">
<thead><tr><th>Loss route</th><th>Mechanism</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Container wall</td><td>Electrostatic or hydrophobic adsorption</td><td>Low-binding tube, passivation rinse</td></tr>
<tr><td>Filter or tip</td><td>Membrane binding</td><td>PES or PVDF, pre-wet, discard first fraction</td></tr>
<tr><td>Aggregate</td><td>Self-association, precipitation</td><td>pH, salt and concentration control</td></tr>
</tbody></table>"""),
        ("Analytical method choices for a 37-mer", [
            "Four questions need four methods: identity, purity, content and size. Identity is best answered by mass. For a 4,493 Da peptide, electrospray produces a charge envelope, typically four to seven charges across roughly 640 to 1,130 m/z, and deconvolution should return a neutral mass consistent with the sequence and the stated counter-ion. Sodium and potassium adducts and residual trifluoroacetate shift the observed mass, so the record should give the deconvoluted mass and describe the adduct pattern.",
            "Purity is a separation result. Reverse-phase HPLC on a wide-pore C18 column with a water-acetonitrile gradient in 0.1 percent trifluoroacetate is the starting point, and a C4 column can suit the hydrophobic region better. Trifluoroacetate sharpens cationic peaks but suppresses electrospray, so LC-MS usually substitutes formic acid at some cost in peak shape. Area percent is relative: it does not see water, counter-ion or material that never elutes, and it depends on wavelength, gradient and integration.",
            "Content is the question most often skipped. LL-37 has no tryptophan and no tyrosine, so A280 is insensitive and unsuitable. The practical options are A214 or A205, which respond to the peptide bond but vary with sequence and buffer; amino acid analysis after hydrolysis, which gives residue-based content and confirms composition; and nitrogen determination for larger samples. Size needs a non-denaturing method: size-exclusion chromatography can separate monomer from oligomer, but a cationic amphipathic peptide may adsorb to the resin, so column recovery must be checked.",
        ], """<table class="data-table">
<thead><tr><th>Question</th><th>Method</th><th>Reports</th><th>Limitation</th></tr></thead>
<tbody>
<tr><td>Identity</td><td>ESI-MS or MALDI-TOF</td><td>Neutral mass</td><td>Adducts; sequence isomers</td></tr>
<tr><td>Purity</td><td>RP-HPLC</td><td>Area percent</td><td>No water or counter-ion</td></tr>
<tr><td>Content</td><td>A214 or amino acid analysis</td><td>Net peptide</td><td>Sequence-dependent response</td></tr>
<tr><td>Size</td><td>SEC or DLS</td><td>Aggregate profile</td><td>Column adsorption</td></tr>
</tbody></table>"""),
        ("Stability, storage and shipping", [
            "The formats fail by different routes. For the powder the controlling variables are moisture and temperature: a sealed vial with desiccant at -20 °C is usual, and the practical risk is repeated opening at ambient humidity, which deposits water on a cold cake. For the liquid they are time at temperature, freeze-thaw cycles and interfaces. Short handling at 2 to 8 °C is usually preferable to freezing and thawing; longer storage is better served by single-use aliquots frozen once at -20 or -80 °C.",
            "The sequence indicates where chemistry is likely and where it is not. With no methionine, cysteine or tryptophan, oxidation and disulfide scrambling are not the main routes, and with no Asp-Pro bond the classic acid-labile site is absent. The remaining risks are slow deamidation at asparagine and glutamine side chains, general hydrolysis, and the physical processes of aggregation and adsorption. Shipping follows the format: powder can travel ambient with desiccant, while a liquid needs a cold chain and a closure that keeps carbon dioxide from dry ice out of the solution.",
        ], None),
        ("Evidence hierarchy and the format confounder", [
            "The literature is broad, and the format changes what a result means. Antibacterial assays are sensitive to medium and salt: the peptide is inhibited by physiological salt and by serum, so a minimum inhibitory concentration in a low-salt medium is not directly comparable with one measured at high salt and should not be quoted as the same number. Activity is only half the picture; cytotoxicity is measured against a different membrane and should be reported in the same medium and cell type.",
            "Format confounders explain many disagreements. A liquid preserved with phenol cannot be diluted into a cell assay at the same ratio as a powder reconstituted in water; residual trifluoroacetate lowers assay pH and is itself cytotoxic at higher concentrations; and an excipient added to stabilise the liquid can bind the peptide or an assay reagent. A comparison table, with sequence, counter-ion, concentration method, buffer, container, medium and endpoint, is worth building before reading across studies.",
        ], None),
        ("Format selection, receiving and supplier audit", [
            "Format should follow the use case. A screen across many conditions suits a concentrated stock diluted fresh; a cell assay suits a preservative-free liquid or a powder reconstituted in medium-compatible buffer; a long interval favours the powder; a shipment favours whichever format survives without an unbroken cold chain. Receiving is where the format is confirmed: check the label against the order, the physical state, and the arrival temperature, photograph the vial, and assign an internal identifier before storage.",
            "A supplier audit for a 37-mer should ask what a short peptide does not require. What are the synthesis scale and the purification method? Is the counter-ion trifluoroacetate or acetate, and can it be exchanged? Is identity established by deconvoluted mass, and is the raw spectrum available? What is the water content, and are bioburden or endotoxin results stated? Is the lot traceable to a batch record, with change control for a repeat order and the option to reserve the same lot for a long study?",
        ], None),
    ],
}

EXTRA["ll-37-liquid-vs-powder"] = [s for s in EXTRA["ll-37-liquid-vs-powder"] if s[0] != "Format selection, receiving and supplier audit"]
