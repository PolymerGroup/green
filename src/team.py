# -*- coding: utf-8 -*-
"""Technical reviewer profile."""
from data import SITE, COMPANY, EMAIL, UPDATED
from ui import e, icon, breadcrumb, cta_band
from build import org_node, breadcrumb_schema, clamp_desc

PATH = "/about/team/abel-huang"
NAME = "Abel Huang"
TITLE = "Abel Huang, QC Manager | SR Biotek"
DESC = "Abel Huang is QC Manager at SR (Hongkong) Biotek Inc., reviewing peptide identity, purity and analytical documentation."
PERSON_ID = SITE + PATH + "#person"
BIO = (
    "Abel Huang is QC Manager at SR (Hongkong) Biotek Inc. His work focuses on quality control "
    "for peptide products, with technical interests in peptide synthesis and analytical chemistry. "
    "He reviews identity, purity and batch documentation, including COA interpretation and HPLC/MS data. "
    "Abel is a PhD student at The Hong Kong Polytechnic University. At SR Biotek, he supports the "
    "technical accuracy of Research Notes and helps keep product specifications, analytical records and "
    "research-use statements aligned. He can be reached through the company's quality and documentation team."
)


def person_node():
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": NAME,
        "jobTitle": "QC Manager",
        "description": BIO,
        "url": SITE + PATH,
        "worksFor": {"@id": SITE + "/#organization"},
        "affiliation": {
            "@type": "CollegeOrUniversity",
            "name": "The Hong Kong Polytechnic University",
        },
        "knowsAbout": [
            "peptide synthesis",
            "analytical chemistry",
            "quality control",
            "HPLC",
            "mass spectrometry",
            "COA interpretation",
        ],
    }


def profile_body():
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("About", "/about"), ("Team", "/about"), (NAME, None)])}
    <div class="eyebrow">Technical reviewer</div>
    <h1>{e(NAME)} — QC Manager</h1>
    <p>{e(BIO)}</p>
    <div class="article-meta"><span>SR (Hongkong) Biotek Inc.</span><span>Profile published 2026-12-07</span><span>Technical review</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap article-layout">
    <article class="article-body">
      <p class="note-summary">{e(NAME)} is QC Manager at SR (Hongkong) Biotek Inc. He reviews the technical accuracy of SR Biotek Research Notes, with a focus on peptide identity, purity, analytical records and batch documentation.</p>

      <h2>Role and expertise</h2>
      <p>Abel's work sits at the point where a product specification, an analytical result and a batch record have to agree. His technical focus is peptide synthesis and analytical chemistry, including identity and purity data, COA interpretation and the practical review of HPLC/MS records.</p>
      <p>As QC Manager, he supports the documentation discipline described on the <a href="/quality">Quality &amp; Documentation</a> page: the lot should be traceable, the method should be stated, and the result should be read in the context of the specification rather than as an isolated number.</p>

      <h2>Review scope</h2>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Area</th><th>Review focus</th></tr></thead>
        <tbody>
          <tr><td>Research Notes</td><td>Technical accuracy of identity, analytical and handling content</td></tr>
          <tr><td>Product documentation</td><td>Specification, COA interpretation and batch-record consistency</td></tr>
          <tr><td>Analytical content</td><td>HPLC/MS explanations and the limits of a catalogue specification</td></tr>
          <tr><td>Research-use boundary</td><td>Consistency of RUO language across pages and labels</td></tr>
        </tbody>
      </table></div>

      <h2>Education</h2>
      <p>Abel is a PhD student at <strong>The Hong Kong Polytechnic University</strong>. This page does not describe him as a completed PhD holder or imply a degree that has not been awarded.</p>

      <h2>Professional profile</h2>
      <p>LinkedIn: to be added when the profile is available. No placeholder URL is published, because an empty or unrelated profile link would weaken rather than support verification.</p>
      <p>For technical or documentation questions, use the company's <a href="/quality">Quality &amp; Documentation</a> route or the <a href="/contact">contact page</a>. Contact should go through the company; a personal email is not published here.</p>

      <h2>Related pages</h2>
      <p>Read the <a href="/researchnotes">Research Notes</a> library, the <a href="/about/vendor-trust-pack">Vendor &amp; Trust Pack</a>, or the <a href="/about">About SR Biotek</a> page.</p>
    </article>

    <aside class="article-aside">
      <div class="aside-card">
        <div class="eyebrow">At a glance</div>
        <ul class="aside-links">
          <li><strong>Name:</strong> {e(NAME)}</li>
          <li><strong>Role:</strong> QC Manager</li>
          <li><strong>Company:</strong> {e(COMPANY)}</li>
          <li><strong>Expertise:</strong> peptide synthesis, analytical chemistry</li>
          <li><strong>Education:</strong> PhD student, The Hong Kong Polytechnic University</li>
          <li><strong>LinkedIn:</strong> to be added</li>
        </ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Review links</div>
        <ul class="aside-links">
          <li><a href="/researchnotes">Research Notes</a></li>
          <li><a href="/quality">Quality &amp; Documentation</a></li>
          <li><a href="/about/vendor-trust-pack">Vendor &amp; Trust Pack</a></li>
          <li><a href="/contact">Contact</a></li>
        </ul>
      </div>
      <div class="aside-card aside-cta">
        <strong>Need a technical answer?</strong>
        <p>Send the product, pack size and the document you need reviewed.</p>
        <a class="btn btn-primary btn-sm" href="/contact">Contact SR Biotek {icon("arrow", "arrow")}</a>
      </div>
    </aside>
  </div>
</section>

{cta_band("Read the technical library.", "Research Notes cover supplier verification, analytical records, handling and product-specific specifications.")}
'''


def build_profile():
    schema = [
        {
            "@type": "ProfilePage",
            "@id": SITE + PATH + "#webpage",
            "url": SITE + PATH,
            "name": TITLE,
            "description": clamp_desc(DESC),
            "datePublished": "2026-12-07",
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": {"@id": PERSON_ID},
            "inLanguage": "en",
        },
        person_node(),
        breadcrumb_schema([("Home", "/"), ("About", "/about"), ("Abel Huang", PATH)]),
    ]
    from build import page, write
    write("about/team/abel-huang.html", page(
        TITLE, DESC, PATH, profile_body(), schema,
        og_type="profile", og_image="/assets/img/og/about.png",
        keywords="Abel Huang SR Biotek, QC Manager, peptide analytical chemistry, technical reviewer",
    ))
