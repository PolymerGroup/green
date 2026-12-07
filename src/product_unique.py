# -*- coding: utf-8 -*-
"""Molecule-specific editorial content for the eight bioregulator products."""

PRODUCT_UNIQUE = {
    "prostamax": {
        "context": [
            "Prostamax is the KEDP tetrapeptide, recorded in the catalogue as Lys-Glu-Asp-Pro with CAS 473578-47-1, formula C20H33N5O9 and a calculated molecular weight of 487.55 Da. The C-terminal proline is the structural feature that separates it from the shorter KED tripeptide and from KEDG, KEDA and KEDW analogues.",
            "The catalogue positions Prostamax in prostate-tissue and urological-aging research. Public literature searches should be read as research context, not as evidence of a therapeutic effect; the product page describes a laboratory material, not a medicine.",
            "The practical distinction is the combination of the KED motif with proline. That changes the peptide's conformational preference and makes Prostamax a useful comparator when a study is comparing KED-core peptides rather than treating the whole bioregulator family as interchangeable.",
            "For a comparative panel, record the exact sequence and lot beside the analytical result. A KEDP result is not interchangeable with KED, KEDG or KEDA data, and the proline-containing sequence should be analysed with a method that resolves it from the shorter core.",
            "The catalogue does not present Prostamax as a therapeutic agent. The useful buyer question is whether the sequence, pack and documentation fit the laboratory model, not whether the peptide can be substituted for a medicine.",
            "A comparison table should record the C-terminal residue, the calculated mass and the method used to resolve the peptide from the shorter KED core. Without those fields, a “Prostamax” result is hard to reproduce or compare.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Prostamax</td><td>KEDP</td><td>487.55 Da</td><td>Prostate tissue</td><td>KED core plus C-terminal proline</td></tr>
<tr><td><a href="/products/testagen">Testagen</a></td><td>KEDG</td><td>447.49 Da</td><td>Testicular / endocrine</td><td>Glycine terminus; shorter KED analogue</td></tr>
<tr><td><a href="/products/livagen">Livagen</a></td><td>KEDA</td><td>461.52 Da</td><td>Chromatin / immune</td><td>Alanine terminus; mixed charge profile</td></tr>
<tr><td><a href="/products/crystagen">Crystagen</a></td><td>EDP</td><td>359.33 Da</td><td>Immune / thymic</td><td>Acidic EDP sequence, no lysine</td></tr>
</tbody></table>""",
        "procurement": [
            "The catalogue configuration is a 20 mg, 10-vial kit. The quotation should state the exact SKU and fill; the lot COA should identify the peptide, the HPLC method and the MS identity record.",
            "Prostamax is listed with a public CAS number, but the batch identity still depends on the sequence and the analytical record. Ask for the current lot documents rather than treating the CAS as a substitute for release data.",
            "For HPLC, the proline-containing KEDP sequence may not resolve from the shorter KED core on a generic gradient. Ask for the method and suitability data when the lot will be compared with a KED or KEDG standard.",
            "Record the sequence, lot and method together. A result labelled only “Prostamax” is less useful than a result tied to the KEDP sequence and the exact analytical method.",
        ],
        "faqs": [
            ("What is the sequence and molecular weight of Prostamax?", "Prostamax is Lys-Glu-Asp-Pro (KEDP), CAS 473578-47-1, formula C20H33N5O9, calculated molecular weight 487.55 Da."),
            ("How does Prostamax differ from Testagen?", "Prostamax ends in proline (KEDP); Testagen ends in glycine (KEDG). They are different peptides and should not be substituted without a specification review."),
            ("What research area is Prostamax associated with?", "The catalogue lists prostate-tissue and urological-aging research. This is a research classification, not a clinical indication or efficacy claim."),
            ("Is Prostamax supplied as a salt?", "The catalogue describes the lyophilized acetate salt. Confirm the current lot's counter-ion on the COA if your method is salt-sensitive."),
            ("What documentation comes with a Prostamax kit?", "Request the lot COA, HPLC chromatogram, ESI-MS identity record and SDS. The exact document set should be confirmed for the SKU and destination."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "testagen": {
        "context": [
            "Testagen is the KEDG tetrapeptide, recorded as Lys-Glu-Asp-Gly with no widely assigned public CAS number, formula C17H29N5O9 and a calculated molecular weight of 447.49 Da. The glycine terminus gives it a different mass and conformational profile from the proline-containing Prostamax.",
            "The catalogue places Testagen in testicular-tissue and endocrine-aging research. The absence of a public CAS number means identity control should rely on the sequence, the MS record and the lot COA rather than a registry lookup alone.",
            "Testagen is best compared with the other KED-core peptides, not with unrelated repair peptides. Its shorter, more flexible C-terminus is the practical difference a researcher should record when designing a comparative panel.",
            "Because the catalogue does not list a public CAS, the buyer should ask for the sequence, formula, calculated mass and lot-specific MS record in one document set. A name-only match is not sufficient identity evidence for this peptide.",
            "The glycine terminus also changes the HPLC retention and impurity profile relative to KEDP. A method transferred from Prostamax should be checked for resolution before it is used to compare the two lots.",
            "In the absence of a public CAS, a comparison table should carry the KEDG sequence, formula, calculated mass and the observed MS ions. Those fields make the identity record reproducible without a registry lookup.",
            "For a testicular or endocrine research panel, record the species, model and buffer alongside the KEDG lot. A peptide name alone does not tell a later reviewer which sequence or analytical method was used, and that omission is a common source of irreproducible comparisons.",
            "The KEDG lot should also be compared with its own earlier batches, not only with a different bioregulator. A retained sample and the corresponding COA make that comparison possible.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Testagen</td><td>KEDG</td><td>447.49 Da</td><td>Testicular / endocrine</td><td>Glycine terminus; no public CAS</td></tr>
<tr><td><a href="/products/prostamax">Prostamax</a></td><td>KEDP</td><td>487.55 Da</td><td>Prostate tissue</td><td>Proline terminus; public CAS</td></tr>
<tr><td><a href="/products/vesugen">Vesugen</a></td><td>KED</td><td>390.39 Da</td><td>Vascular / endothelial</td><td>Shortest KED core</td></tr>
<tr><td><a href="/products/livagen">Livagen</a></td><td>KEDA</td><td>461.52 Da</td><td>Chromatin / immune</td><td>Alanine terminus; mixed charge</td></tr>
</tbody></table>""",
        "procurement": [
            "Testagen is supplied as a 20 mg, 10-vial kit. Because the catalogue does not list a public CAS number, the quotation and COA should both state the KEDG sequence and the calculated mass.",
            "Ask for the lot-specific HPLC and MS records with the COA. A sequence match without a lot link is not enough for a technical release review.",
            "The glycine terminus changes retention relative to KEDP. If the method was transferred from another KED peptide, check resolution and peak shape before comparing the results.",
            "Because no public CAS is listed, the identity package should include the sequence, formula, calculated mass and observed MS ions in one file.",
        ],
        "faqs": [
            ("Does Testagen have a CAS number?", "The catalogue states that no widely assigned public CAS number is available. Identity is controlled by the KEDG sequence, HPLC purity and MS data."),
            ("What is the molecular weight of Testagen?", "The catalogue lists C17H29N5O9 and a calculated molecular weight of 447.49 Da."),
            ("How does Testagen differ from Prostamax?", "Testagen is KEDG; Prostamax is KEDP. The C-terminal glycine versus proline changes the mass and the analytical comparison."),
            ("What research area is Testagen listed for?", "Testicular-tissue and endocrine-aging research in the catalogue. This is not a medical indication."),
            ("What should I request for a Testagen lot?", "The lot COA, HPLC chromatogram, ESI-MS identity record and SDS for the exact 20 mg kit."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "vesugen": {
        "context": [
            "Vesugen is the KED tripeptide, recorded as Lys-Glu-Asp with no widely assigned public CAS number, formula C15H26N4O8 and a calculated molecular weight of 390.39 Da. It is the shortest of the KED-core molecules in this group and is often used as a reference point for the longer analogues.",
            "The catalogue lists vascular-tissue and endothelial-signalling research. Because the peptide is short and highly water-soluble, analytical separation from related KED peptides is a practical method question rather than a formulation problem.",
            "Vesugen differs from Testagen, Prostamax and Livagen by the absence of a fourth C-terminal residue. That makes it useful when the experimental question is about the core motif itself, not a tissue-specific extension.",
            "The short sequence is highly polar and has little hydrophobic character. For HPLC, that can mean low retention on a generic reversed-phase method; the method should be checked rather than assumed from a longer peptide.",
            "Vesugen is often used as a reference point in a panel. If the panel compares KED, KEDG, KEDP and KEDA, keep the sequence and lot mapping explicit so the core result is not confused with an extended analogue.",
            "For a short polar peptide, a method that works for a longer bioregulator may not retain Vesugen adequately. Record the column, gradient and wavelength rather than copying a method without checking suitability.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Vesugen</td><td>KED</td><td>390.39 Da</td><td>Vascular / endothelial</td><td>Shortest KED core; no public CAS</td></tr>
<tr><td><a href="/products/testagen">Testagen</a></td><td>KEDG</td><td>447.49 Da</td><td>Testicular / endocrine</td><td>Glycine extension</td></tr>
<tr><td><a href="/products/prostamax">Prostamax</a></td><td>KEDP</td><td>487.55 Da</td><td>Prostate tissue</td><td>Proline extension</td></tr>
<tr><td><a href="/products/cardiogen">Cardiogen</a></td><td>AEDR</td><td>489.51 Da</td><td>Cardiac tissue</td><td>Acidic AED core plus arginine</td></tr>
</tbody></table>""",
        "procurement": [
            "Vesugen is supplied as a 10 mg, 10-vial kit. The smaller fill makes it suitable for comparative panels, but the buyer should confirm the exact fill and SKU in the quotation.",
            "Request the sequence, MS identity and lot COA together. For a peptide without a public CAS number, the sequence is the primary identity anchor.",
            "The short, polar KED sequence may elute early on a generic reversed-phase method. Ask for the method and suitability data rather than assuming the retention behaviour of a longer KED peptide.",
            "For comparative work, keep the KED result separate from KEDG, KEDP and KEDA data. The sequences are different products, even when the catalogue groups them as bioregulators.",
        ],
        "faqs": [
            ("Does Vesugen have a CAS number?", "The catalogue states that no widely assigned public CAS number is available. The KED sequence and MS record are the identity references."),
            ("What is the molecular weight of Vesugen?", "The catalogue lists C15H26N4O8 and a calculated molecular weight of 390.39 Da."),
            ("How is Vesugen different from Testagen?", "Vesugen is the KED tripeptide; Testagen adds a C-terminal glycine (KEDG). They are different lengths and masses."),
            ("What research area is Vesugen listed for?", "Vascular-tissue and endothelial-signalling research in the catalogue; no clinical claim is made."),
            ("What pack size is available?", "The catalogue lists a 10 mg, 10-vial kit. Confirm the current SKU and documentation in the quotation."),
            ("What is the formula and molecular weight?", "The catalogue lists C15H26N4O8 and a calculated molecular weight of 390.39 Da for the KED sequence."),
        ],
    },
    "cartalax": {
        "context": [
            "Cartalax is the AED tripeptide, recorded as Ala-Glu-Asp with the catalogue CAS 85806-95-7, formula C12H19N3O8 and a calculated molecular weight of 333.30 Da. It is an acidic tripeptide and does not contain the lysine found in the KED series.",
            "The catalogue lists cartilage, bone and connective-tissue research. The acidic sequence is highly water-soluble and analytically straightforward, but the absence of a lysine means it should not be grouped with the KED peptides as if the sequences were interchangeable.",
            "Cartalax is most useful as a comparator for the acidic AED core. Its distinction from Vesugen and Cardiogen is the sequence, not a generic tissue label.",
            "The absence of lysine gives Cartalax a different charge profile from the KED peptides. That matters for ion-exchange or mixed-mode methods and for interpreting a retention shift when the method changes.",
            "For a cartilage or bone-tissue study, record the exact AED sequence and lot. A general bioregulator label is not enough to distinguish Cartalax from the longer AEDR or the unrelated EDP peptide.",
            "Because the catalogue lists a CAS for Cartalax, the buyer should compare that identifier with the current lot COA and the sequence. The registry value and the batch identity should agree; if they do not, resolve the discrepancy first.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Cartalax</td><td>AED</td><td>333.30 Da</td><td>Cartilage / bone</td><td>Acidic AED; catalogue CAS 85806-95-7</td></tr>
<tr><td><a href="/products/vesugen">Vesugen</a></td><td>KED</td><td>390.39 Da</td><td>Vascular</td><td>Lysine-containing KED core</td></tr>
<tr><td><a href="/products/cardiogen">Cardiogen</a></td><td>AEDR</td><td>489.51 Da</td><td>Cardiac tissue</td><td>AED core plus arginine</td></tr>
<tr><td><a href="/products/crystagen">Crystagen</a></td><td>EDP</td><td>359.33 Da</td><td>Immune / thymic</td><td>Acidic EDP, different order</td></tr>
</tbody></table>""",
        "procurement": [
            "Cartalax is supplied as a 20 mg, 10-vial kit. Confirm the catalogue CAS on the current COA and quotation; do not rely on a third-party listing alone.",
            "The lot package should include the HPLC chromatogram and MS identity record. The acidic sequence is easy to dissolve, but that does not replace the analytical release record.",
            "The absence of lysine changes the charge profile relative to KED peptides. If the method relies on ion pairing or mixed-mode separation, confirm that the method is suitable for the AED sequence.",
            "Confirm the catalogue CAS against the current lot COA. If the value differs, resolve the discrepancy before the material is used in a comparative study.",
        ],
        "faqs": [
            ("What is the Cartalax sequence?", "Cartalax is Ala-Glu-Asp (AED), formula C12H19N3O8, calculated molecular weight 333.30 Da."),
            ("Does Cartalax have a CAS number?", "The catalogue lists CAS 85806-95-7. Confirm the current lot COA and quotation before relying on the registry value."),
            ("How does Cartalax differ from Vesugen?", "Cartalax is AED; Vesugen is KED. The sequences differ at the first residue and should not be substituted."),
            ("What research area is Cartalax listed for?", "Cartilage, bone and connective-tissue research in the catalogue; this is not a therapeutic claim."),
            ("What documentation should I request?", "The current lot COA, HPLC chromatogram, MS identity record and SDS for the 20 mg kit."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "cardiogen": {
        "context": [
            "Cardiogen is the AEDR tetrapeptide, recorded as Ala-Glu-Asp-Arg with no widely assigned public CAS number, formula C18H31N7O9 and a calculated molecular weight of 489.51 Da. The C-terminal arginine gives it a mixed charge profile that is not present in the shorter AED tripeptide.",
            "The catalogue lists cardiac-tissue and myocardial-aging research. The combination of acidic AED and basic arginine is the analytical and formulation distinction; it is not a claim about cardiac efficacy.",
            "Cardiogen should be compared with Cartalax (AED) and Vesugen (KED), not treated as a drop-in substitute for either. The additional arginine changes mass and charge.",
            "The mixed charge profile can make the peptide sensitive to buffer choice and to nonspecific binding. Record the buffer, pH and container used in the laboratory so a later comparison is reproducible.",
            "Because the catalogue does not list a public CAS, the quotation and COA should carry the AEDR sequence and calculated mass. The buyer should not rely on a catalogue name alone for identity.",
            "The arginine side chain can interact with glass and with chromatography media. Record the container and buffer used in the laboratory so a low-recovery result is not misread as a purity failure.",
            "For a cardiac-tissue study, keep the AEDR sequence and lot linked to the model and the analytical method. The mixed charge profile is the practical reason not to assume that a method or buffer developed for Cartalax will transfer unchanged.",
            "A comparison table should show AED, AEDR and KED side by side, because the names can look similar while the sequences and masses differ. That visual check reduces the risk of ordering the wrong bioregulator for a cardiac panel.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Cardiogen</td><td>AEDR</td><td>489.51 Da</td><td>Cardiac tissue</td><td>AED plus arginine; no public CAS</td></tr>
<tr><td><a href="/products/cartalax">Cartalax</a></td><td>AED</td><td>333.30 Da</td><td>Cartilage / bone</td><td>Shorter acidic AED core</td></tr>
<tr><td><a href="/products/vesugen">Vesugen</a></td><td>KED</td><td>390.39 Da</td><td>Vascular</td><td>Lysine-containing KED core</td></tr>
<tr><td><a href="/products/ss-31">SS-31</a></td><td>D-Arg-Dmt-Lys-Phe-NH2</td><td>639.77 Da</td><td>Mitochondrial</td><td>Different sequence and research class</td></tr>
</tbody></table>""",
        "procurement": [
            "Cardiogen is supplied as a 20 mg, 10-vial kit. Because no public CAS is listed, the quotation and COA should state the AEDR sequence and the calculated mass.",
            "The mixed charge profile may affect solution handling; record the buffer and pH used in your laboratory. Request the lot COA and MS record for identity.",
            "The C-terminal arginine changes retention and charge relative to AED. If the method was developed for Cartalax, check the suitability data before applying it to Cardiogen.",
            "Because no public CAS is listed, the identity package should carry the AEDR sequence and calculated mass. A catalogue name alone is not a specification.",
        ],
        "faqs": [
            ("Does Cardiogen have a CAS number?", "The catalogue states that no widely assigned public CAS number is available. Identity is controlled by AEDR, HPLC purity and MS data."),
            ("What is the molecular weight of Cardiogen?", "The catalogue lists C18H31N7O9 and a calculated molecular weight of 489.51 Da."),
            ("How does Cardiogen differ from Cartalax?", "Cardiogen is AEDR; Cartalax is AED. The additional arginine changes mass, charge and analytical behaviour."),
            ("What research area is Cardiogen listed for?", "Cardiac-tissue and myocardial-aging research in the catalogue. It is a research material, not a medicine."),
            ("What should I request with an order?", "The lot COA, HPLC chromatogram, ESI-MS identity record and SDS for the exact 20 mg kit."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "livagen": {
        "context": [
            "Livagen is the KEDA tetrapeptide, recorded as Lys-Glu-Asp-Ala with CAS 433257-50-2, formula C18H31N5O9 and a calculated molecular weight of 461.52 Da. The alanine terminus distinguishes it from KEDG and KEDP.",
            "The catalogue lists chromatin-remodelling, immune-signalling and age-related gene-expression research. The peptide combines a basic lysine with an acidic Glu-Asp motif, giving it a mixed charge profile.",
            "Livagen is not interchangeable with Crystagen (EDP) even though both are studied in immune-related research. The sequences, masses and charges differ, and the buyer should specify the exact molecule.",
            "The alanine terminus gives Livagen a different mass and hydrophobicity from KEDG and KEDP. A method developed for one KED peptide should be checked for resolution before it is used to compare Livagen.",
            "For chromatin or immune-signalling work, keep the sequence, lot and analytical method together. A general “KED peptide” label is not a specification and should not be used as a substitute for KEDA.",
            "The mixed charge profile makes buffer choice part of the experiment. A method that gives a clean peak in one buffer may show a different retention or recovery in another; record the condition used.",
            "A comparison table should list KEDA beside KEDG, KEDP and KED, because the terminal residue changes both mass and chromatographic behaviour.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Livagen</td><td>KEDA</td><td>461.52 Da</td><td>Chromatin / immune</td><td>Lysine-containing KED core plus alanine</td></tr>
<tr><td><a href="/products/crystagen">Crystagen</a></td><td>EDP</td><td>359.33 Da</td><td>Immune / thymic</td><td>Acidic EDP; no lysine</td></tr>
<tr><td><a href="/products/prostamax">Prostamax</a></td><td>KEDP</td><td>487.55 Da</td><td>Prostate tissue</td><td>Proline terminus</td></tr>
<tr><td><a href="/products/testagen">Testagen</a></td><td>KEDG</td><td>447.49 Da</td><td>Testicular / endocrine</td><td>Glycine terminus</td></tr>
</tbody></table>""",
        "procurement": [
            "Livagen is supplied as a 20 mg, 10-vial kit. The catalogue lists a public CAS, but the sequence and MS record remain the batch-level identity evidence.",
            "Because the peptide has a mixed charge profile, confirm the buffer used in your laboratory and request the lot COA before comparing it with another KED analogue.",
            "The alanine terminus changes mass and hydrophobicity relative to KEDG and KEDP. Ask for the method and suitability data if you intend to compare Livagen with those peptides.",
            "Keep the KEDA sequence, lot and method together in the study record. A generic KED label is not sufficient for reproducibility.",
        ],
        "faqs": [
            ("What is the Livagen sequence?", "Livagen is Lys-Glu-Asp-Ala (KEDA), CAS 433257-50-2, formula C18H31N5O9, calculated molecular weight 461.52 Da."),
            ("How does Livagen differ from Crystagen?", "Livagen is KEDA; Crystagen is EDP. They are different sequences with different masses and charge profiles."),
            ("What research area is Livagen listed for?", "Chromatin-remodelling, immune-signalling and age-related gene-expression research in the catalogue."),
            ("Is Livagen water-soluble?", "The catalogue describes it as freely water-soluble; prepare fresh stocks and avoid repeated freeze-thaw."),
            ("What documentation is available?", "Request the lot COA, HPLC chromatogram, MS identity record and SDS for the 20 mg kit."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "pancragen": {
        "context": [
            "Pancragen is the KEDW tetrapeptide, recorded as Lys-Glu-Asp-Trp with no widely assigned public CAS number, formula C26H36N6O9 and a calculated molecular weight of 576.61 Da. The tryptophan residue adds hydrophobic and spectroscopic character that the other KED peptides do not have.",
            "The catalogue lists pancreatic-tissue and metabolic research. The tryptophan is also a practical handling consideration: protect the material from light and oxidising conditions, and expect a different HPLC retention behaviour from the non-aromatic analogues.",
            "Pancragen is not a substitute for Livagen or Testagen. The sequence, mass and aromatic residue are the distinguishing features to record in a comparative panel.",
            "Tryptophan absorbs differently from the non-aromatic KED peptides and is sensitive to oxidation. A method that uses 280 nm may see Pancragen differently from a 214 nm method, so the detection wavelength should be stated.",
            "For pancreatic or metabolic research, record the KEDW sequence and the lot-specific MS data. The aromatic residue also means light protection is part of the handling record, not an optional note.",
            "Tryptophan oxidation can change the mass and the chromatographic profile. If a lot looks different from an earlier batch, check the MS record and the handling history before attributing the difference to the peptide.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Pancragen</td><td>KEDW</td><td>576.61 Da</td><td>Pancreatic / metabolic</td><td>Tryptophan; aromatic and oxidation-sensitive</td></tr>
<tr><td><a href="/products/livagen">Livagen</a></td><td>KEDA</td><td>461.52 Da</td><td>Chromatin / immune</td><td>Alanine; no aromatic residue</td></tr>
<tr><td><a href="/products/testagen">Testagen</a></td><td>KEDG</td><td>447.49 Da</td><td>Testicular / endocrine</td><td>Glycine; shorter mass</td></tr>
<tr><td><a href="/products/vesugen">Vesugen</a></td><td>KED</td><td>390.39 Da</td><td>Vascular</td><td>Shortest KED core</td></tr>
</tbody></table>""",
        "procurement": [
            "Pancragen is supplied as a 20 mg, 10-vial kit. The quotation and COA should state the KEDW sequence and the calculated mass because no public CAS is listed.",
            "Protect the lot from light and oxidants. Request the HPLC/MS records and review the appearance and purity results with the aromatic residue in mind.",
            "The tryptophan residue can be detected at 280 nm as well as 214 nm. State the wavelength used in the method; the two detection modes are not interchangeable for a lot comparison.",
            "Because no public CAS is listed, the sequence, formula and calculated mass should appear on the quotation and the COA. The aromatic residue is the main handling difference from the other KED peptides.",
        ],
        "faqs": [
            ("Does Pancragen have a CAS number?", "The catalogue states that no widely assigned public CAS number is available. Identity is controlled by KEDW, HPLC purity and MS data."),
            ("What is the molecular weight of Pancragen?", "The catalogue lists C26H36N6O9 and a calculated molecular weight of 576.61 Da."),
            ("Why is Pancragen different from other KED peptides?", "It contains tryptophan, which adds aromatic character and oxidation sensitivity and changes HPLC retention."),
            ("How should Pancragen be handled?", "Store desiccated at -20 °C, protect from light and oxidants, and prepare fresh solutions."),
            ("What research area is listed?", "Pancreatic-tissue and metabolic research in the catalogue; no clinical claim is made."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
    "crystagen": {
        "context": [
            "Crystagen is the EDP tripeptide, recorded as Glu-Asp-Pro with no widely assigned public CAS number, formula C14H21N3O8 and a calculated molecular weight of 359.33 Da. It is an acidic tripeptide without the lysine found in the KED series.",
            "The catalogue lists immune-modulation and thymic-signalling research. The acidic sequence is highly water-soluble and analytically straightforward, but its research positioning should not be conflated with Thymalin or Livagen.",
            "Crystagen is best compared with the acidic AED/EDP peptides, not with every immune-related molecule in the catalogue. The proline terminus is its distinguishing sequence feature.",
            "The EDP sequence lacks lysine and has a different charge profile from Livagen. That matters for method selection and for any comparison that assumes the two peptides behave similarly on a generic HPLC gradient.",
            "Crystagen should not be confused with Thymalin, which is a thymic polypeptide complex rather than a defined tripeptide. The buyer should specify the exact product, sequence and lot before comparing research data.",
            "The EDP sequence is acidic and lacks the lysine present in Livagen. A simple comparison table should include the sequence, mass and charge difference so the two products are not treated as interchangeable immune peptides.",
            "For an immune or thymic-signalling study, record the EDP lot and method separately from Thymalin data. Thymalin is a complex material, while Crystagen is a defined tripeptide; combining the two records would make the comparison uninterpretable.",
            "A comparison table should place EDP beside AED and KEDA so the sequence and charge differences are visible before a buyer treats the peptides as interchangeable immune reagents.",
        ],
        "comparison": """<table class="data-table">
<thead><tr><th>Molecule</th><th>Sequence</th><th>MW</th><th>Research focus</th><th>Distinction</th></tr></thead>
<tbody>
<tr><td>Crystagen</td><td>EDP</td><td>359.33 Da</td><td>Immune / thymic</td><td>Acidic EDP; proline terminus</td></tr>
<tr><td><a href="/products/livagen">Livagen</a></td><td>KEDA</td><td>461.52 Da</td><td>Chromatin / immune</td><td>Lysine-containing KED core</td></tr>
<tr><td><a href="/products/cartalax">Cartalax</a></td><td>AED</td><td>333.30 Da</td><td>Cartilage / bone</td><td>Acidic AED, different order</td></tr>
<tr><td><a href="/products/thymalin">Thymalin</a></td><td>Thymic polypeptide complex</td><td>Not a single peptide</td><td>Thymic research</td><td>Complex, not a defined tripeptide</td></tr>
</tbody></table>""",
        "procurement": [
            "Crystagen is supplied as a 20 mg, 10-vial kit. Because no public CAS is listed, the quotation and COA should state the EDP sequence and the calculated mass.",
            "Request the lot COA, HPLC and MS records. The acidic tripeptide is water-soluble, but the release decision still depends on the analytical result.",
            "EDP lacks lysine and has a different charge profile from Livagen. If the method is transferred between the two, check resolution and peak shape before comparing results.",
            "Because no public CAS is listed, keep the EDP sequence and calculated mass with the lot record. Do not use Thymalin data as a substitute for the defined tripeptide.",
        ],
        "faqs": [
            ("Does Crystagen have a CAS number?", "The catalogue states that no widely assigned public CAS number is available. Identity is controlled by EDP, HPLC purity and MS data."),
            ("What is the Crystagen sequence?", "Crystagen is Glu-Asp-Pro (EDP), formula C14H21N3O8, calculated molecular weight 359.33 Da."),
            ("How does Crystagen differ from Livagen?", "Crystagen is EDP; Livagen is KEDA. They differ in sequence, mass and charge profile."),
            ("What research area is Crystagen listed for?", "Immune-modulation and thymic-signalling research in the catalogue; it is not a medicine."),
            ("What should I request with the kit?", "The lot COA, HPLC chromatogram, ESI-MS identity record and SDS for the 20 mg, 10-vial kit."),
            ("What pack size is available?", "The catalogue lists a 20 mg, 10-vial kit. Confirm the current SKU and quotation before ordering."),
        ],
    },
}
