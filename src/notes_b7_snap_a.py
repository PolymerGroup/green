# -*- coding: utf-8 -*-
"""B7 extension: snap-8-matrixyl-formulation.

Content only; notes.py renders it. The base article for this slug is defined in
notes_extra.py as EXTRA_NOTES and is not modified here. The base note establishes
that Snap-8 and Matrixyl are different molecules and that both need to be tested
in the intended base. These sections supply the physical chemistry behind that
statement: the terminal groups and charge state of each peptide, why the
palmitoyl chain makes Matrixyl an amphiphile, how solubility drives vehicle
choice, what pH does to charge and hydrolysis, why oxidation risk is not
symmetrical, and how each molecule partitions in an emulsion.

The section strings are plain text, because the base note does not set
"rich": True and the renderer escapes paragraph text. The only markup is inside
the optional table strings.

Wiring, once the parent updates notes.py (this slug lives in EXTRA_NOTES, not in
BATCH1 or BATCH2):

    from notes_b7_snap_a import EXTRA as B7_SNAP_A_EXTRA
    for _slug, _sections in B7_SNAP_A_EXTRA.items():
        NOTE_BY_SLUG[_slug]["sections"].extend(_sections)
"""

EXTRA = {
    "snap-8-matrixyl-formulation": [
        ("Terminal groups and charge state", [
            "Snap-8 is acetyl octapeptide-3, Ac-Glu-Glu-Met-Gln-Arg-Arg-Ala-Asp-NH2, with a molecular weight of 1075.16 Da. Its terminal groups do as much work as its side chains. Acetylation caps the alpha-amine and removes the N-terminal positive charge; C-terminal amidation replaces the carboxylate with a primary amide and removes the C-terminal negative charge. Without those caps the peptide would carry two additional ionisable groups whose protonation would change with pH. With them, the charge is set by the two glutamate and one aspartate carboxylates and the two arginine guanidines. The catalogue material is the acetate salt, so acetate is the counter-ion and buffers near its own pKa.",
            "At neutral pH the three carboxylates are deprotonated and both guanidines are protonated, giving a net charge near minus one. As pH falls, the acidic side chains take up protons and the net charge passes through zero in the weakly acidic range before becoming positive; above the arginine pKa, the guanidines lose protons and the peptide becomes more negative. The same mass of Snap-8 can therefore behave differently in a pH 5 serum and a pH 7 gel. The caps also remove analytical handles: no free alpha-amine for labelling and no C-terminal acid for coupling. With no tryptophan or tyrosine, detection relies on the peptide bond near 214 nm or on mass spectrometry.",
        ], """<table class="data-table">
<thead><tr><th>Feature</th><th>Snap-8</th><th>Matrixyl</th></tr></thead>
<tbody>
<tr><td>Terminal groups</td><td>N-acetyl; C-terminal amide</td><td>N-palmitoyl amide; free C-terminal acid</td></tr>
<tr><td>Net charge near pH 6</td><td>About minus one</td><td>About plus one</td></tr>
<tr><td>Water solubility</td><td>Readily soluble</td><td>Poor without a co-solvent</td></tr>
</tbody></table>"""),
        ("Matrixyl's lipophilic tail", [
            "Matrixyl is palmitoyl pentapeptide-4, Pal-Lys-Thr-Thr-Lys-Ser, 802.05 Da. The palmitoyl group is a saturated C16 acid attached through an amide bond to the alpha-amine of the first lysine. That attachment removes the N-terminal positive charge and adds a long hydrocarbon tail; the remaining ionisable groups are the two lysine epsilon-amines and the free C-terminal carboxylate. At neutral pH the amines are protonated and the carboxylate deprotonated, so the net charge is about plus one. The molecule is cationic where Snap-8 is anionic, and an oppositely charged polymer or surfactant can associate with one and not the other.",
            "The consequence is that Matrixyl is an amphiphile: a small, charged peptide headgroup attached to a much larger hydrophobic tail. Snap-8 is not; it is a conventional water-soluble peptide with no lipid anchor. A computed octanol-water partition coefficient is sometimes quoted for lipopeptides, but for an ionisable, surface-active molecule the number is a crude descriptor that ignores self-assembly. Practical observations are more reliable: Matrixyl is poorly soluble in water alone, adsorbs to hydrophobic surfaces, accumulates at interfaces and can self-assemble above a formulation-dependent concentration. Each behaviour affects weighing, dissolution, filtration and assay.",
        ], None),
        ("Solubility and vehicle choice", [
            "Snap-8 dissolves readily in water and in water-miscible humectants such as glycerin, propanediol and butylene glycol. It is normally added to the aqueous phase during cool-down. High ionic strength deserves a check: the peptide is anionic, and divalent cations or a cationic polymer can produce coacervation or a hazy solution. Strongly anionic surfactants and thickeners are not automatically excluded, but they change the ionic environment, so compatibility should be demonstrated in the intended base rather than inferred from water. Aqueous stocks should be filtered, protected from light and used fresh.",
            "Matrixyl needs a vehicle that solvates the lipid chain. Water alone is a poor solvent, so formulators use a glycol or glycol-water mixture, a low level of non-ionic surfactant, or the oil phase of an emulsion. The choice follows the destination: a glycol stock suits a serum, while an oil-phase addition suits a water-in-oil cream, provided the peptide is warmed enough to dissolve but not to degrade. When the material is supplied as a solution, the carrier must be identified and the mass of active lipopeptide calculated from the assay. Solubility should be measured in the actual vehicle, because a clear warm solution can cloud on cooling.",
        ], """<table class="data-table">
<thead><tr><th>Vehicle</th><th>Snap-8</th><th>Matrixyl</th></tr></thead>
<tbody>
<tr><td>Water</td><td>Soluble</td><td>Poor alone</td></tr>
<tr><td>Glycerin or glycol</td><td>Soluble</td><td>Soluble with glycol</td></tr>
<tr><td>Non-ionic surfactant</td><td>Compatible</td><td>Acts as solubiliser</td></tr>
<tr><td>Oil phase</td><td>Not used</td><td>Suitable with warming</td></tr>
</tbody></table>"""),
        ("pH, hydrolysis and the charge state", [
            "pH sets the charge state and catalyses hydrolysis, so the two effects cannot be optimised separately. Snap-8 has no Asp-Pro bond, but every peptide bond can hydrolyse under prolonged exposure to strong acid or base, and the side-chain amide of glutamine is more labile than the backbone. Glutamine deamidates to glutamic acid, a reaction that is slow in acid and faster at neutral to alkaline pH; the product carries one extra negative charge and elutes differently on reversed-phase HPLC. The C-terminal primary amide is more resistant than a side-chain amide, but is not immune to strong acid or base at elevated temperature.",
            "Matrixyl's behaviour is dominated by its lysine side chains. The epsilon-amines have pKa values near 10.5, so the molecule remains cationic at alkaline pH, while the C-terminal carboxylate is deprotonated above about pH 3. In strongly acidic solution the terminal acid is protonated and the net charge rises; in strongly alkaline solution the lysines lose their protons and the palmitoyl amide and peptide backbone become susceptible to hydrolysis. The usable pH window is narrower than the chemical stability window, because the emulsifier, preservative and thickener each have their own pH preference. Measure pH in the finished base after the peptide is added and again after storage: a peptide that shifts the pH can change emulsion stability.",
        ], None),
        ("Oxidation risk is not symmetrical", [
            "Snap-8 contains methionine, whose thioether sulfur is oxidised to the sulfoxide by hydrogen peroxide, organic peroxides, singlet oxygen, light and trace transition metals. Methionine sulfoxide is more polar than the parent peptide, elutes earlier on reversed-phase HPLC and is the degradant to look for. The reaction is accelerated by peroxides present in ethoxylated surfactants and polyethylene glycols, and by metal ions leached from containers, pigments or processing equipment. A chelating agent addresses the metal-catalysed route, an antioxidant can address the radical route, and low-oxygen processing and light-protected packaging address the rest. Snap-8 has no tryptophan, cysteine or histidine, so methionine is its principal oxidation site.",
            "Matrixyl contains none of those oxidisable residues, so direct peptide oxidation is not its main liability. Its palmitoyl chain is saturated and lacks the bis-allylic methylene groups that make polyunsaturated oils prone to rapid rancidity, but the excipients around it can still carry peroxides, and those peroxides can attack the peptide or the emulsion. Its more relevant risks are hydrolysis, aggregation and microbial growth in aqueous stocks. For both molecules, headspace oxygen, light exposure and metal contact are process variables worth recording. A stability protocol that follows only appearance will miss methionine sulfoxide in Snap-8 and the subtler backbone hydrolysis of Matrixyl.",
        ], None),
        ("Partitioning in an emulsion", [
            "An emulsion gives a peptide at least two environments, and the concentration measured in the water phase is not necessarily the concentration that was added. Snap-8 is hydrophilic and stays predominantly aqueous, so its distribution is governed by charge interactions. Anionic emulsifiers, anionic thickeners and multivalent cations can associate with the peptide, lower the free aqueous concentration and shift the apparent pKa of the surrounding phase. The total amount in the formula can be unchanged while the amount available in the water phase falls. That is a formulation question rather than merely an assay artefact, and it is best answered by separating the phases and measuring recovery from each.",
            "Matrixyl behaves in the opposite way. Its palmitoyl chain drives it toward the oil phase, so the fraction remaining in water depends on the oil, the emulsifier, the temperature and the order of addition. Adding it before emulsification gives a different distribution from adding it at cool-down. High shear or a long hold at elevated temperature can also promote aggregation at the interface. For both peptides the useful question is a mass balance: how much is recovered from the water phase, the oil phase and the interface, and how much is lost to filters, containers and foam? A method validated only in water cannot answer that, and recovery without a spike-and-recovery test cannot distinguish poor extraction from degradation.",
        ], None),
    ]
}
