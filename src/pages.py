# -*- coding: utf-8 -*-
"""Page builders: about, contact, policies, 404, machine-readable files."""
import json
from pathlib import Path

from data import (
    SITE, BRAND, COMPANY, ADDRESS, ADDRESS_SHORT, REGISTERED_HUMAN, PHONE, PHONE_TEL, WHATSAPP,
    EMAIL, UPDATED, UPDATED_HUMAN, PUBLISHED, CATEGORIES, CATEGORY_PAGES, PRODUCTS, BY_SLUG,
)
from ui import e, money, icon, breadcrumb, cta_band, faq_block
from build import (
    write, page, clamp_desc, org_node, breadcrumb_schema, faq_schema, OUT,
)
from notes import (NOTES, NOTE_BY_SLUG, NOTE_DATE, SEO_TITLES, note_path, hub_body, note_body,
                   hub_schema, note_schema)
from corporate import (PATH as CORPORATE_PATH, TITLE as CORPORATE_TITLE,
                       DESC as CORPORATE_DESC, article_body as corporate_body,
                       article_schema as corporate_schema)
from trust import build_vendor_trust, build_us_buyers
from team import build_profile


def build_about():
    body = f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("About", None)])}
    <h1>Cosmetic, anti-aging and repair peptides, with documentation you can verify.</h1>
    <p>SR Biotek is the peptide brand of {COMPANY}, a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. From our Wan Chai office, we support laboratories, formulators and ingredient buyers with a documented catalogue that also includes selected NAD+/NMN raw materials.</p>
    <div class="callout" style="margin-top:18px"><strong>New: corporate relaunch</strong><p style="margin:6px 0 0">Read the company's current operating chapter, product focus and customer commitments. <a href="/about/sr-biotek-corporate-relaunch">Read the corporate relaunch article</a>.</p></div>
    <p class="small muted" style="margin-top:12px"><a href="/about/vendor-trust-pack">Vendor &amp; Trust Pack</a> · <a href="/about/us-buyers">For US Buyers</a> · <a href="/about/team/abel-huang">Technical reviewer</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-media">{molecule_visual()}</div>
    <div class="split-copy">
      <div class="section-head">
        <div class="eyebrow">Who we are</div>
        <h2 class="section-title">A Hong Kong-registered peptide partner, built around documentation.</h2>
      </div>
      <div class="prose">
        <p>{COMPANY} was registered in Hong Kong on {REGISTERED_HUMAN}. We focus on cosmetic, anti-aging and repair peptides, with a catalogue that also covers selected NAD+/NMN raw materials for laboratory research and formulation evaluation.</p>
        <p>Our team coordinates product sourcing, specification review, fill-finish and batch documentation with qualified manufacturing partners. We keep the commercial and technical conversation in one place: the molecule, the pack size, the current COA and the written quotation should all describe the same specification.</p>
        <p>Our listed prices cover standard pack sizes in USD. Final pricing depends on pack size, counter-ion, documentation, and destination, and we confirm every detail in a written quotation before production.</p>
      </div>
      <div class="product-actions"><a class="btn btn-dark" href="/contact#rfq">Talk to our team {icon("arrow", "arrow")}</a></div>
    </div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap">
    <div class="stat-row">
      <div class="stat-card"><b>{len(PRODUCTS)}</b><span>catalogue molecules</span></div>
      <div class="stat-card"><b>4</b><span>research directions</span></div>
      <div class="stat-card"><b>12 h</b><span>quote response target</span></div>
      <div class="stat-card"><b>3–7 d</b><span>express transit</span></div>
    </div>
    <div class="section-head center" style="margin-bottom:30px">
      <div class="eyebrow center">What we optimise for</div>
      <h2 class="section-title">Three commitments we can actually control.</h2>
    </div>
    <div class="value-grid">
      <div class="value-card"><div class="feature-icon">{icon("file")}</div><h3>Documentation first</h3><p>Every batch is released with a COA, HPLC chromatogram, MS spectrum and SDS. If a number is not on the certificate, ask — we would rather provide the data than defend a claim.</p></div>
      <div class="value-card"><div class="feature-icon">{icon("shield")}</div><h3>Research-use discipline</h3><p>We supply research material only. No dosage guidance, no medical claims, no finished retail products. Buyers receive a clear research-use statement with every order.</p></div>
      <div class="value-card"><div class="feature-icon">{icon("layers")}</div><h3>Low-MOQ access</h3><p>Start with one 10-vial kit and scale to 100+ kits on the same specification. Custom fill, labelling and kit assembly are available from modest minimums.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Company details</div>
      <h2 class="section-title">The legal entity behind SR Biotek.</h2>
      <p class="section-sub">Use these details for purchase orders, supplier onboarding and compliance checks. We are happy to complete your vendor questionnaire.</p>
    </div>
    <dl class="info-list">
      <div class="info-row"><dt>Legal name</dt><dd>{e(COMPANY)}</dd></div>
      <div class="info-row"><dt>Registered</dt><dd>{e(REGISTERED_HUMAN)} · Hong Kong</dd></div>
      <div class="info-row"><dt>Brand</dt><dd>SR Biotek — cosmetic, anti-aging and repair peptides</dd></div>
      <div class="info-row"><dt>Business type</dt><dd>Integrated trading and manufacturing; cosmetic, anti-aging and repair peptides</dd></div>
      <div class="info-row"><dt>Office address</dt><dd>{e(ADDRESS)}</dd></div>
      <div class="info-row"><dt>Telephone / WhatsApp</dt><dd><a href="tel:{PHONE_TEL}">{PHONE}</a></dd></div>
      <div class="info-row"><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      <div class="info-row"><dt>Markets</dt><dd>Worldwide — EU, UK, North America, Australia, Southeast Asia and the Middle East</dd></div>
      <div class="info-row"><dt>Minimum order</dt><dd>One 10-vial kit for most peptides; 10 g for bulk NMN</dd></div>
      <div class="info-row"><dt>Documentation</dt><dd>Batch COA, HPLC, ESI-MS, SDS; third-party testing on request</dd></div>
      <div class="info-row"><dt>Shipping</dt><dd>DHL, FedEx and UPS express with tracking</dd></div>
    </dl>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head center">
      <div class="eyebrow center">How we work</div>
      <h2 class="section-title">No black boxes between the quote and the vial.</h2>
      <p class="section-sub">A named contact, a written specification and a dispatch date. That is the operating model.</p>
    </div>
    <div class="process">
      <div class="step"><div class="step-num">01</div><h3>Technical intake</h3><p>We confirm the molecule, counter-ion, pack size, destination and any analytical requirements before quoting.</p></div>
      <div class="step"><div class="step-num">02</div><h3>Written quotation</h3><p>Price, specification, lead time, shipping method and documentation are stated in one document.</p></div>
      <div class="step"><div class="step-num">03</div><h3>Batch release</h3><p>The lot is tested and the COA is reviewed against the agreed specification before packing.</p></div>
      <div class="step"><div class="step-num">04</div><h3>Dispatch &amp; aftercare</h3><p>Tracking, packing photos and documentation are sent. We stay available for technical follow-up.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="callout" style="max-width:860px;margin:0 auto">{icon("info")}<div><strong>Compliance position.</strong> SR Biotek supplies raw materials for laboratory research and formulation evaluation only. We do not manufacture, market or sell finished pharmaceutical, cosmetic or veterinary products, and we do not provide medical or dosage advice. Buyers are responsible for ensuring that their use complies with the regulations of their jurisdiction.</div></div>
  </div>
</section>

{cta_band("Need a supplier you can put on a purchase order?", "Send your company details and the specification you need. We will reply with a quotation and the current batch documentation.")}
'''

    schema = [
        {
            "@type": "AboutPage",
            "@id": SITE + "/about#webpage",
            "url": SITE + "/about",
            "name": "About SR Biotek — Cosmetic, Anti-Aging & Repair Peptides",
            "description": clamp_desc("Learn about SR (Hongkong) Biotek Inc., registered in Hong Kong on 1 May 2023, and its focus on cosmetic, anti-aging and repair peptides."),
            "datePublished": PUBLISHED,
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": org_node(),
            "inLanguage": "en",
        },
        breadcrumb_schema([("Home", "/"), ("About", "/about")]),
    ]
    title = "About SR Biotek — Cosmetic, Anti-Aging & Repair Peptides"
    desc = "Learn about SR (Hongkong) Biotek Inc., registered in Hong Kong on 1 May 2023, and its focus on cosmetic, anti-aging and repair peptides."
    write("about.html", page(title, desc, "/about", body, schema, active="about",
                             og_image="/assets/img/og/about.png", keywords="SR Biotek, SR (Hongkong) Biotek Inc., Hong Kong peptide supplier, cosmetic peptides, anti-aging peptides, repair peptides"))


def molecule_visual():
    from ui import molecule_svg
    return molecule_svg()


def build_impact():
    body = f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Impact & Careers", None)])}
    <div class="eyebrow" style="margin-top:14px">Impact &amp; Careers</div>
    <h1>Science with a wider footprint.</h1>
    <p>Our impact work is built around access to research, environmental responsibility and the communities where we operate. Our careers work is about the people who make that standard repeatable.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center">
      <div class="eyebrow center">Four commitments</div>
      <h2 class="section-title">Impact is an operating decision.</h2>
      <p class="section-sub">We focus where our materials, documentation and team can make a practical difference — and we say no to work outside that lane.</p>
    </div>
    <div class="feature-grid">
      <div class="feature"><div class="feature-icon">{icon("users")}</div><h3>Corporate giving</h3><p>We review selected public-interest requests for product, technical input or logistics support. Each request is assessed against eligibility, legality and available resources.</p></div>
      <div class="feature"><div class="feature-icon">{icon("flask")}</div><h3>Research access</h3><p>Academic and early-stage groups can ask for specification guidance, documentation help and evaluation quantities before committing to a larger batch.</p></div>
      <div class="feature"><div class="feature-icon">{icon("globe")}</div><h3>Environment</h3><p>We consolidate shipments, right-size packaging, deliver COA, MS and SDS digitally by default and choose recyclable materials where local systems can process them.</p></div>
      <div class="feature"><div class="feature-icon">{icon("spark")}</div><h3>Community</h3><p>Our priorities include STEM learning, internship conversations and local hiring around our Hong Kong office. We prefer long-term partnerships to one-off gestures.</p></div>
    </div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap split">
    <div>
      <div class="section-head" style="margin-bottom:22px">
        <div class="eyebrow">Access &amp; giving</div>
        <h2 class="section-title">Support that stays within our lane.</h2>
      </div>
      <div class="prose">
        <p>We consider requests from registered non-profits, academic laboratories, STEM education programmes and community initiatives that align with our materials and technical expertise.</p>
        <p>What we can offer: product donations where legally permitted, technical talks, documentation support and logistics coordination. What we cannot do: fund medical treatment, make health claims or support projects that conflict with our research-use policy.</p>
      </div>
    </div>
    <div class="callout" style="display:block;align-self:start">
      <strong>Send a support request</strong>
      <p style="margin:8px 0 0;font-size:12.5px">Send a one-page brief to <a href="mailto:{EMAIL}?subject=Impact%20support%20request">{EMAIL}</a> with the organisation, project, requested contribution and timeline. We reply to requests that fit our current focus. A request does not create an obligation.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Careers</div>
      <h2 class="section-title">Build the next standard with us.</h2>
      <p class="section-sub">We hire across formulation, quality, commercial and operations. Experience in regulated skincare, peptides or specialty ingredients helps; documentation discipline is non-negotiable.</p>
    </div>
    <div class="career-grid">
      <div class="value-card"><div class="eyebrow">Formulation &amp; application</div><h3>Turn a specification into a stable prototype.</h3><p>Work with manufacturing and brand partners on compatibility, sensory profile and scale-up. Document what changed, why it changed and what the next batch must prove.</p></div>
      <div class="value-card"><div class="eyebrow">Quality &amp; regulatory</div><h3>Make every release decision defensible.</h3><p>Own batch documentation, COA review and deviation handling. Keep specifications, analytical results and supplier records aligned before material leaves the site.</p></div>
      <div class="value-card"><div class="eyebrow">International business</div><h3>Build technical relationships, not transactions.</h3><p>Manage quotations, forecasts and a long sales cycle across Europe, North America and Asia. Translate a customer's application into a specification our team can execute.</p></div>
      <div class="value-card"><div class="eyebrow">Supply chain &amp; operations</div><h3>Protect traceability from batch to dispatch.</h3><p>Coordinate production, packaging, documentation and express shipping without losing lot identity. Solve constraints before they become customer delays.</p></div>
    </div>
    <div class="callout" style="display:block">
      <strong>Open application.</strong> No specific vacancy listed? Send your CV and a short note to <a href="mailto:{EMAIL}?subject=Career%20application">{EMAIL}</a> with the subject “Career — [role]”. We review applications against current and near-term needs.
    </div>
    <div class="section-head" style="margin-top:44px;margin-bottom:22px">
      <div class="eyebrow">How we hire</div>
      <h2 class="section-title" style="font-size:1.6rem">Evidence over improvisation.</h2>
    </div>
    <div class="process">
      <div class="step"><div class="step-num">01</div><h3>Application</h3><p>CV plus a short note on the role, your relevant work and what you want to build next.</p></div>
      <div class="step"><div class="step-num">02</div><h3>Technical conversation</h3><p>A focused discussion with the hiring manager on examples, specifications and documentation habits.</p></div>
      <div class="step"><div class="step-num">03</div><h3>Working session</h3><p>A real problem from our workflow, reviewed together. We assess reasoning, clarity and care.</p></div>
      <div class="step"><div class="step-num">04</div><h3>Offer &amp; onboarding</h3><p>Scope, start date and the first 90 days are written down before the first day.</p></div>
    </div>
  </div>
</section>

{cta_band("Want to work with us — or for us?", "For giving requests, research partnerships or career questions, send a short brief and the right person will reply.", primary=("Contact Us", "/contact"))}
'''

    schema = [
        {
            "@type": "AboutPage",
            "@id": SITE + "/impact-careers#webpage",
            "url": SITE + "/impact-careers",
            "name": "Impact & Careers — SR Biotek",
            "description": clamp_desc("SR Biotek's commitments to corporate giving, research access, environmental responsibility, community and careers in Hong Kong."),
            "datePublished": PUBLISHED,
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": org_node(),
            "inLanguage": "en",
        },
        breadcrumb_schema([("Home", "/"), ("Impact & Careers", "/impact-careers")]),
    ]
    title = "Impact & Careers — SR Biotek"
    desc = "SR Biotek's commitments to corporate giving, research access, environmental responsibility, community and careers in Hong Kong."
    write("impact-careers.html", page(title, desc, "/impact-careers", body, schema, active="impact",
                                      og_image="/assets/img/og/impact-careers.png",
                                      keywords="SR Biotek impact, careers, corporate giving, research support, environmental responsibility"))


def build_quality():
    faqs = [
        ("Can I review a COA before ordering?",
         "Yes. Send the molecule and pack size. We share the current batch COA, HPLC chromatogram and MS spectrum before you commit to an order."),
        ("Is every batch tested?",
         "Every lot is released against a written specification with identity, assay and purity results. The COA reports the measured values for that lot, not catalogue targets."),
        ("Do you offer third-party testing?",
         "Yes. Independent HPLC, MS, endotoxin, heavy-metal or custom panels can be arranged before shipment and are quoted separately."),
        ("Are you GMP or ISO certified?",
         "We do not make a blanket certification claim on this website. Current supplier and facility documents are shared during vendor qualification under NDA, so buyers can verify what applies to the specific material and site."),
    ]
    body = f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Quality & Documentation", None)])}
    <div class="eyebrow">Quality &amp; Documentation</div>
    <h1>Quality is a chain of custody, not a certificate.</h1>
    <p>Every batch is released against a written specification, with identity, assay, purity and handling data attached to the lot. This page explains what ships, how to verify it, and what we will not claim without evidence.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center">
      <div class="eyebrow center">The release package</div>
      <h2 class="section-title">What ships with every batch.</h2>
      <p class="section-sub">Documentation is part of the product, not an afterthought. If a number is not on the certificate, ask — we would rather provide the data than defend a claim.</p>
    </div>
    <div class="feature-grid">
      <div class="feature"><div class="feature-icon">{icon("file")}</div><h3>Certificate of Analysis</h3><p>Lot-specific COA with identity, assay, purity, appearance and the specification used for release.</p></div>
      <div class="feature"><div class="feature-icon">{icon("chart")}</div><h3>HPLC chromatogram</h3><p>The actual trace for the lot, with integration method and purity result. Not a representative catalogue image.</p></div>
      <div class="feature"><div class="feature-icon">{icon("flask")}</div><h3>MS identity</h3><p>ESI-MS spectrum confirming the expected molecular ion and, where relevant, the counter-ion form.</p></div>
      <div class="feature"><div class="feature-icon">{icon("shield")}</div><h3>SDS &amp; handling</h3><p>Safety data, storage guidance and research-use statement supplied with the batch documentation pack.</p></div>
    </div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Release sequence</div>
      <h2 class="section-title">A lot is released in four controlled steps.</h2>
    </div>
    <div class="process">
      <div class="step"><div class="step-num">01</div><h3>Specification</h3><p>Identity, assay, purity, appearance, counter-ion and pack size are written down before production.</p></div>
      <div class="step"><div class="step-num">02</div><h3>Analytical release</h3><p>The lot is tested against the specification. Results are reviewed against the batch record, not a catalogue target.</p></div>
      <div class="step"><div class="step-num">03</div><h3>Documentation</h3><p>COA, HPLC, MS, SDS and packing information are assembled and checked against the lot number.</p></div>
      <div class="step"><div class="step-num">04</div><h3>Dispatch</h3><p>The sealed pack, lot identity and tracking are recorded. Documentation travels with the shipment.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Verification</div>
      <h2 class="section-title">How to check a COA in five minutes.</h2>
      <p class="section-sub">A COA is only useful if it can be tied to the material in front of you. Use this checklist before accepting a batch.</p>
    </div>
    <div class="process">
      <div class="step"><div class="step-num">01</div><h3>Match the lot</h3><p>The lot number on the COA must match the vial label, outer pack and packing list.</p></div>
      <div class="step"><div class="step-num">02</div><h3>Check the method</h3><p>HPLC method, wavelength and integration should be stated. A purity number without a trace is not verifiable.</p></div>
      <div class="step"><div class="step-num">03</div><h3>Read the assay</h3><p>Distinguish purity (area %) from assay (content %). They answer different questions.</p></div>
      <div class="step"><div class="step-num">04</div><h3>Confirm identity</h3><p>Mass, formula and counter-ion should agree with the product specification and the MS spectrum.</p></div>
    </div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line)">
  <div class="wrap">
    <div class="callout" style="max-width:860px;margin:0 auto">{icon("info")}<div><strong>What we do not claim.</strong> We do not publish GMP, ISO or facility certifications that we cannot substantiate for the specific site and material. Current supplier-qualification documents are shared under NDA so your quality team can verify the scope before approval.</div></div>
    {faq_block(faqs, heading="Quality questions buyers ask", eyebrow="Documentation FAQ", intro="Direct answers on COAs, testing and certification scope.")}
  </div>
</section>

{cta_band("Need a batch COA before you order?", "Send the molecule, pack size and destination. We will share the current COA, HPLC trace and MS spectrum for the lot.", primary=("Request COA", "/contact#rfq"))}
'''
    schema = [
        {
            "@type": "AboutPage",
            "@id": SITE + "/quality#webpage",
            "url": SITE + "/quality",
            "name": "Quality & Documentation | SR Biotek",
            "description": clamp_desc("How SR Biotek releases each batch: COA, HPLC, MS, SDS, release sequence and how buyers can verify a certificate."),
            "datePublished": PUBLISHED,
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": org_node(),
            "inLanguage": "en",
        },
        faq_schema(faqs, SITE + "/quality#faq"),
        breadcrumb_schema([("Home", "/"), ("Quality & Documentation", "/quality")]),
    ]
    title = "Quality & Documentation | SR Biotek"
    desc = "How SR Biotek releases each batch: COA, HPLC, MS, SDS, release sequence and how buyers can verify a certificate."
    write("quality.html", page(title, desc, "/quality", body, schema, active="quality",
                              og_image="/assets/img/og/quality.png",
                              keywords="peptide COA, HPLC documentation, MS identity, research peptide quality, batch release"))


def build_contact():
    body = f'''<section class="page-hero">
  <div class="wrap">
    <div class="eyebrow">Contact us</div>
    <h1>Talk to a person who knows the chemistry.</h1>
    <p>Send the products, pack size and destination. We reply with pricing, COA and lead time — usually within 12 business hours. WhatsApp is fastest for urgent technical questions.</p>
  </div>
</section>

<section class="section tight">
  <div class="wrap contact-grid">
    <div>
      <div class="eyebrow">Direct channels</div>
      <h2 class="section-title" style="font-size:1.7rem;margin-top:12px">Reach us without a ticket queue.</h2>
      <div class="contact-methods">
        <a class="contact-method" href="{WHATSAPP}?text={quote_text()}" target="_blank" rel="noopener">
          <span class="cm-icon">{icon("whatsapp")}</span>
          <div><h3>WhatsApp</h3><p>{PHONE}</p><small>Fastest for quotes and technical questions</small></div>
        </a>
        <a class="contact-method" href="mailto:{EMAIL}?subject=Quotation%20request%20—%20SR Biotek">
          <span class="cm-icon">{icon("mail")}</span>
          <div><h3>Email</h3><p>{EMAIL}</p><small>For purchase orders, COAs and vendor forms</small></div>
        </a>
        <a class="contact-method" href="tel:{PHONE_TEL}">
          <span class="cm-icon">{icon("phone")}</span>
          <div><h3>Telephone</h3><p>{PHONE}</p><small>Mon–Sat, 09:00–18:00 Hong Kong Time (UTC+8)</small></div>
        </a>
        <div class="contact-method">
          <span class="cm-icon">{icon("pin")}</span>
          <div><h3>Office</h3><p>{e(ADDRESS)}</p><small>Visits by prior appointment</small></div>
        </div>
      </div>

      <div class="callout" style="margin-top:24px">{icon("file")}<div><strong>What to include for a fast quote.</strong> Product name or CAS, pack size, quantity, destination country and any required tests (for example heavy metals or endotoxin). If you need a specific counter-ion or custom fill, say so up front.</div></div>

      <div class="info-list" style="margin-top:8px">
        <div class="info-row"><dt>Quote response</dt><dd>Within 12 business hours, Monday–Saturday</dd></div>
        <div class="info-row"><dt>Sample policy</dt><dd>Paid samples available; freight quoted separately</dd></div>
        <div class="info-row"><dt>Payment</dt><dd>Bank transfer, T/T, Wise; proforma invoice issued first</dd></div>
        <div class="info-row"><dt>Shipping</dt><dd>DHL, FedEx, UPS express with tracking</dd></div>
      </div>
    </div>

    <div class="form-card" id="rfq">
      <h2>Request a quotation</h2>
      <p class="form-sub">This form composes an email or WhatsApp message in your own app. No data is stored on this website.</p>
      <form id="rfq-form" action="mailto:{EMAIL}" method="get">
        <div class="form-row">
          <div class="field"><label for="f-name">Name *</label><input id="f-name" name="name" type="text" autocomplete="name" required placeholder="Dr Jane Smith"></div>
          <div class="field"><label for="f-company">Company / institution</label><input id="f-company" name="company" type="text" autocomplete="organization" placeholder="Lab or brand name"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div>
          <div class="field"><label for="f-country">Country</label><input id="f-country" name="country" type="text" autocomplete="country-name" placeholder="Germany"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-interest">Product / CAS</label><input id="f-interest" name="interest" type="text" placeholder="GHK-Cu, CAS 89030-95-5"></div>
          <div class="field"><label for="f-qty">Estimated quantity</label><input id="f-qty" name="quantity" type="text" placeholder="10 kits / 100 g"></div>
        </div>
        <div class="field"><label for="f-message">Requirements *</label><textarea id="f-message" name="message" required placeholder="Application, target specification, required tests, delivery timeline…"></textarea></div>
        <div class="form-actions">
          <button class="btn btn-dark" type="submit">{icon("mail")} Open email draft</button>
          <button class="btn btn-wa" id="wa-form" type="button">{icon("whatsapp")} Send via WhatsApp</button>
          <button class="btn btn-ghost" id="copy-form" type="button">{icon("copy")} Copy</button>
        </div>
        <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
        <p class="form-note">By sending an inquiry you confirm that you are requesting material for laboratory research or formulation evaluation, not for human or veterinary use. See our <a href="/privacy">privacy policy</a> and <a href="/terms">research-use terms</a>.</p>
      </form>
    </div>
  </div>
</section>

<section class="section tight" style="background:#fff;border-top:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head center" style="margin-bottom:24px">
      <div class="eyebrow center">Before you write</div>
      <h2 class="section-title">Three things that speed up a technical quote.</h2>
    </div>
    <div class="value-grid">
      <div class="value-card"><h3>1. The exact molecule</h3><p>Name, CAS number or sequence. For blends, state the ratio and total fill you need.</p></div>
      <div class="value-card"><h3>2. The destination</h3><p>Country and postcode determine freight, cold-chain and customs documentation.</p></div>
      <div class="value-card"><h3>3. The acceptance criteria</h3><p>Purity, counter-ion, water content, heavy metals or endotoxin — tell us what your QA team needs to see.</p></div>
    </div>
  </div>
</section>

{cta_band("Prefer a one-line message?", "WhatsApp the product name and pack size. We will take it from there and send the current COA with the quotation.")}
'''

    schema = [
        {
            "@type": "ContactPage",
            "@id": SITE + "/contact#webpage",
            "url": SITE + "/contact",
            "name": "Contact SR Biotek — WhatsApp & Email Quote",
            "description": clamp_desc("Contact SR Biotek for cosmetic, anti-aging and repair peptide quotes. WhatsApp +86 15866781826, email info@srbiotek.org, or send the RFQ form."),
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": org_node(),
            "inLanguage": "en",
        },
    ]
    title = "Contact SR Biotek — WhatsApp & Email Quote"
    desc = "Contact SR Biotek for cosmetic, anti-aging and repair peptide quotes. WhatsApp +86 15866781826, email info@srbiotek.org, or send the RFQ form."
    write("contact.html", page(title, desc, "/contact", body, schema, active="contact",
                               og_image="/assets/img/og/contact.png", keywords="contact SR Biotek, peptide supplier WhatsApp, research peptide quote"))


def quote_text():
    from urllib.parse import quote
    return quote("Hello SR Biotek, I would like a quotation for research peptides. Product / CAS: ")


def build_privacy():
    body = f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Privacy", None)])}
    <h1>Privacy policy</h1>
    <p>How SR Biotek handles the information you send when you request a quote or browse this website. Effective {UPDATED_HUMAN}.</p>
  </div>
</section>
<section class="section tight">
  <div class="wrap prose" style="max-width:820px">
    <h2>Who we are</h2>
    <p>This website is operated by {e(COMPANY)} (“SR Biotek”, “we”, “us”), located at {e(ADDRESS)}. For privacy questions, contact <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

    <h2>What we collect</h2>
    <p>We only receive personal information that you choose to send us. That normally includes your name, company, email address, country, product interest, quantity and any technical requirements you include in an email, WhatsApp message or the RFQ form.</p>
    <p>The RFQ form on this site does not submit to a server. It composes an email or WhatsApp message in your own application, so the information reaches us only when you press send there.</p>

    <h2>Website analytics and cookies</h2>
    <p>This is a static website. We do not set advertising cookies, run third-party analytics, or build behavioural profiles. Cloudflare, our hosting provider, processes standard technical logs (IP address, request path, user agent, timestamp) to deliver the site and protect it from abuse. Those logs are governed by Cloudflare's own privacy terms.</p>

    <h2>How we use your information</h2>
    <ul>
      <li>To prepare and send a quotation, COA or technical response.</li>
      <li>To arrange payment, shipping and customs documentation if you place an order.</li>
      <li>To keep records required for export, tax and quality purposes.</li>
      <li>To answer follow-up technical or commercial questions.</li>
    </ul>
    <p>We do not sell personal information, and we do not use it for unrelated marketing without your consent.</p>

    <h2>Who we share it with</h2>
    <p>We share only what is necessary with service providers such as couriers, banks, customs brokers and — where you request third-party testing — the nominated laboratory. We may disclose information if required by law or to protect our legal rights.</p>

    <h2>International transfers</h2>
    <p>Our team is based in Hong Kong and works with partners and carriers worldwide. If you are in the EEA or UK, your information may be transferred outside your region. We take reasonable steps to ensure that recipients handle it under appropriate confidentiality and data-protection terms.</p>

    <h2>Retention</h2>
    <p>Quotation correspondence is kept for as long as needed to support the commercial relationship and applicable record-keeping requirements. You can ask us to delete inquiry data that is not required for an active order or a legal obligation.</p>

    <h2>Your rights</h2>
    <p>Depending on your jurisdiction, you may have the right to access, correct, delete, restrict or object to the processing of your personal information, and to request a portable copy. Contact <a href="mailto:{EMAIL}">{EMAIL}</a> and we will respond within a reasonable period.</p>

    <h2>Security</h2>
    <p>We use access controls, encrypted connections and limited retention to protect inquiry data. No method of transmission over the internet is completely secure; please avoid sending sensitive personal or medical information through the RFQ channels.</p>

    <h2>Changes</h2>
    <p>We may update this policy to reflect changes in our operations or legal requirements. The effective date at the top of the page will change when we do.</p>
  </div>
</section>
'''

    schema = [
        {
            "@type": "WebPage",
            "@id": SITE + "/privacy#webpage",
            "url": SITE + "/privacy",
            "name": "Privacy Policy | SR Biotek",
            "description": "How SR Biotek handles inquiry data, website logs and privacy rights.",
            "isPartOf": {"@id": SITE + "/#website"},
            "inLanguage": "en",
        },
        breadcrumb_schema([("Home", "/"), ("Privacy", "/privacy")]),
    ]
    write("privacy.html", page("Privacy Policy | SR Biotek", "How SR Biotek handles inquiry data, website logs and privacy rights. No advertising cookies or third-party analytics.",
                               "/privacy", body, schema, og_image="/assets/img/og/home.png", noindex=False))


def build_terms():
    body = f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("Terms", None)])}
    <h1>Terms of sale &amp; research-use policy</h1>
    <p>The conditions that apply to quotations and orders placed with {e(COMPANY)} Effective {UPDATED_HUMAN}.</p>
  </div>
</section>
<section class="section tight">
  <div class="wrap prose" style="max-width:820px">
    <h2>1. Research use only</h2>
    <p>All products supplied by SR Biotek are intended strictly for laboratory research and formulation evaluation. They are not medicines, food, cosmetics for retail sale, veterinary products or medical devices, and they are not for human or veterinary use. The buyer must not administer any product to humans or animals, resell it for such use, or make any medical, therapeutic or curative claim about it.</p>

    <h2>2. Eligibility</h2>
    <p>By requesting a quotation or placing an order, you confirm that you are at least 18 years old and are purchasing on behalf of a legitimate research, academic or commercial organisation. You are responsible for ensuring that the purchase and use of the material comply with the laws and regulations of your jurisdiction, including import, licensing and controlled-substance rules.</p>

    <h2>3. Quotations and orders</h2>
    <p>Quotations are valid for 14 days unless stated otherwise. An order is accepted when we issue a proforma invoice and receive payment or a written confirmation acceptable to us. We may decline an order where we cannot verify the buyer, the intended use or the destination.</p>

    <h2>4. Specifications and documentation</h2>
    <p>Products are supplied against the specification stated in the quotation and the batch COA. Typical catalogue values are not a guarantee for every lot. If you require a specific test, counter-ion or limit, it must be agreed in writing before the order is confirmed.</p>

    <h2>5. Prices and payment</h2>
    <p>Prices are quoted in USD unless otherwise agreed and exclude bank charges, duties, taxes and any destination fees. Payment is by bank transfer, T/T or Wise unless another method is agreed in writing. We may require full payment before dispatch; repeat-buyer terms are reviewed case by case.</p>

    <h2>6. Shipping and risk</h2>
    <p>We ship by express courier with tracking. Risk passes to the buyer when the carrier takes possession, unless the quotation states otherwise. Delivery estimates are not guarantees; customs delays, carrier disruptions and force-majeure events are outside our control. The buyer is responsible for import permits, duties and compliance with local import rules.</p>

    <h2>7. Inspection and claims</h2>
    <p>Inspect the shipment on arrival and report visible damage or a documentation discrepancy within 5 business days. If a product does not meet the agreed specification, contact us with the batch number, photographs and analytical data. We will investigate and, where the non-conformance is confirmed, replace the material or issue a credit. Claims for improper storage or handling after delivery are not accepted.</p>

    <h2>8. Returns</h2>
    <p>Research materials are not returnable once opened, and custom or made-to-order batches are not returnable. Do not return any material without a written return authorisation. Unauthorised returns may be refused or destroyed for safety reasons.</p>

    <h2>9. Intellectual property</h2>
    <p>All site content, product descriptions, photographs and documentation are owned by or licensed to {e(COMPANY)} You may use the material for internal evaluation and quoting, but not republish it commercially without written permission. Third-party trade names such as Matrixyl remain the property of their owners.</p>

    <h2>10. Limitation of liability</h2>
    <p>To the maximum extent permitted by law, our aggregate liability for any claim arising from an order is limited to the amount paid for the affected product. We are not liable for indirect, incidental or consequential loss, including lost research time, lost profits or reputational harm.</p>

    <h2>11. Governing law</h2>
    <p>These terms are governed by the laws of the Hong Kong Special Administrative Region. The parties will first attempt to resolve any dispute in good faith; failing that, the courts of Hong Kong have jurisdiction.</p>

    <h2>12. Contact</h2>
    <p>{e(COMPANY)}<br>{e(ADDRESS)}<br><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
  </div>
</section>
'''

    schema = [
        {
            "@type": "WebPage",
            "@id": SITE + "/terms#webpage",
            "url": SITE + "/terms",
            "name": "Terms & Research-Use Policy | SR Biotek",
            "description": "Terms of sale and research-use policy for SR Biotek research peptides and raw materials.",
            "isPartOf": {"@id": SITE + "/#website"},
            "inLanguage": "en",
        },
        breadcrumb_schema([("Home", "/"), ("Terms", "/terms")]),
    ]
    write("terms.html", page("Terms & Research-Use Policy | SR Biotek",
                             "Terms of sale and research-use policy for SR Biotek research peptides and raw materials.",
                             "/terms", body, schema, og_image="/assets/img/og/home.png"))


def build_404():
    body = f'''<section class="section" style="min-height:60vh;display:flex;align-items:center">
  <div class="wrap" style="text-align:center;max-width:680px">
    <div class="eyebrow center">404 — page not found</div>
    <h1 class="section-title" style="font-size:clamp(2.2rem,5vw,3.4rem);margin-top:16px">That page is not in the catalogue.</h1>
    <p class="section-sub">The link may be old, or the molecule may live under a different pack size. Start from the catalogue or send us the CAS number.</p>
    <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:26px">
      <a class="btn btn-primary" href="/products/">Browse all products {icon("arrow", "arrow")}</a>
      <a class="btn btn-ghost" href="/contact#rfq">Ask for a molecule</a>
    </div>
  </div>
</section>'''
    write("404.html", page("Page not found | SR Biotek", "The requested page could not be found. Browse the SR Biotek research peptide catalogue or contact us for a specific molecule.",
                           "/404", body, [], og_image="/assets/img/og/home.png", noindex=True))


def build_research_notes():
    write("researchnotes.html", page(
        "Research Notes | SR Biotek",
        "Product encyclopedia notes on research peptides, cosmetic actives, NAD+/NMN and analytical documentation from SR Biotek.",
        "/researchnotes", hub_body(), hub_schema(),
        keywords="research notes, peptide encyclopedia, research peptide reference, NAD+ reference",
        og_image="/assets/img/og/home.png",
    ))
    for n in NOTES:
        seo_title = SEO_TITLES.get(n["slug"], n["title"] + " | SR Biotek")
        write("researchnotes/" + n["slug"] + ".html", page(
            seo_title, n["description"], note_path(n["slug"]), note_body(n), note_schema(n),
            og_type="article",
            og_image="/assets/img/og/" + n["products"][0] + ".png",
            keywords=n["kicker"] + ", SR Biotek, research material, COA, specifications",
        ))


def build_corporate():
    write("about/sr-biotek-corporate-relaunch.html", page(
        CORPORATE_TITLE, CORPORATE_DESC, CORPORATE_PATH, corporate_body(), corporate_schema(),
        og_type="article", og_image="/assets/img/og/home.png",
        keywords="SR Biotek corporate relaunch, SR (Hongkong) Biotek Inc., Hong Kong peptide company, company restructuring, company reopening, cosmetic peptides",
    ))


def build_sitemap():
    pages = [
        ("/", "1.0", "weekly", UPDATED),
        ("/products/", "0.9", "weekly", UPDATED),
        ("/researchnotes", "0.8", "weekly", NOTE_DATE),
        ("/about", "0.6", "monthly", UPDATED),
        ("/about/sr-biotek-corporate-relaunch", "0.6", "monthly", UPDATED),
        ("/about/vendor-trust-pack", "0.6", "monthly", UPDATED),
        ("/about/us-buyers", "0.6", "monthly", UPDATED),
        ("/about/team/abel-huang", "0.6", "monthly", UPDATED),
        ("/impact-careers", "0.6", "monthly", UPDATED),
        ("/contact", "0.6", "monthly", UPDATED),
        ("/quality", "0.6", "monthly", UPDATED),
        ("/synthesis-stability", "0.6", "monthly", UPDATED),
    ]
    for meta in CATEGORY_PAGES.values():
        pages.append(("/categories/" + meta["slug"], "0.8", "monthly", UPDATED))
    for p in PRODUCTS:
        pages.append((p["path"], "0.8", "monthly", UPDATED))
    for n in NOTES:
        pages.append((note_path(n["slug"]), "0.7", "monthly", NOTE_DATE))
    pages += [("/privacy", "0.3", "yearly", UPDATED), ("/terms", "0.3", "yearly", UPDATED)]
    rows = "\n".join(
        "  <url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>"
        % (SITE, path, lastmod, freq, prio) for path, prio, freq, lastmod in pages
    )
    xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{rows}
</urlset>
'''
    write("sitemap.xml", xml)


def build_robots():
    txt = f'''# robots.txt — {SITE}
# Research-use B2B catalogue. All public pages are open to search and AI crawlers.

User-agent: *
Allow: /
Disallow: /404

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-Web
Allow: /

User-agent: anthropic-ai
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /

User-agent: cohere-ai
Allow: /

User-agent: Bytespider
Allow: /

User-agent: Baiduspider
Allow: /

User-agent: YandexBot
Allow: /

User-agent: DuckDuckBot
Allow: /

User-agent: NaverBot
Allow: /

User-agent: Yeti
Allow: /

User-agent: PetalBot
Allow: /

User-agent: Sogou web spider
Allow: /

User-agent: meta-externalagent
Allow: /

User-agent: Amazonbot
Allow: /

User-agent: MistralAI-User
Allow: /

User-agent: DuckAssistBot
Allow: /

User-agent: YouBot
Allow: /

User-agent: Diffbot
Allow: /

User-agent: Timpibot
Allow: /

User-agent: Omgili
Allow: /

User-agent: ImagesiftBot
Allow: /

Sitemap: {SITE}/sitemap.xml
'''
    write("robots.txt", txt)


def build_llms():
    by_cat = {k: [p for p in PRODUCTS if p["cat"] == k] for k in CATEGORIES}
    lines = [
        "# SR Biotek",
        "",
        "> SR Biotek is the peptide brand of SR (Hongkong) Biotek Inc., a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. Registered in Hong Kong on 1 May 2023, with its office in Wan Chai. The catalogue covers cosmetic and anti-aging peptides, tissue-repair and bioregulator peptides, GLOW/KLOW blend kits, and selected NAD+/NMN raw materials. Products are for laboratory research and formulation evaluation only — not for human or veterinary use.",
        "",
        "Canonical domain: https://srbiotek.org",
        f"Last updated: {UPDATED}",
        "",
        "## Company",
        f"- Legal name: {COMPANY}",
        f"- Registered: {REGISTERED_HUMAN}, Hong Kong",
        f"- Address: {ADDRESS}",
        f"- Phone / WhatsApp: {PHONE}",
        f"- Email: {EMAIL}",
        "- Business: integrated trading and manufacturing; cosmetic, anti-aging and repair peptides",
        "- Minimum order: one 10-vial kit (peptides); 10 g (bulk NMN)",
        "- Documentation: batch COA, HPLC chromatogram, ESI-MS, SDS; third-party testing on request",
        "",
        "## Verified facts",
        f"Last verified: {UPDATED}",
        f"- Catalogue size: 40 molecules and 87 listed pack configurations (source: {SITE}/products/ and {SITE}/sitemap.xml).",
        f"- Pricing: USD, per kit or per bulk pack; shipping, taxes and optional testing are quoted separately (source: {SITE}/products/).",
        f"- Batch documentation: COA, HPLC chromatogram, ESI-MS identity and SDS travel with each lot; third-party testing is available on request (source: {SITE}/quality).",
        f"- Shipping: ambient express for normal 3–7 day transit; no cold chain is required for the solid material (source: {SITE}/quality).",
        f"- Use restriction: laboratory research and formulation evaluation only; not for human or veterinary use (source: {SITE}/terms).",
        f"- Identity verification: each product page links to PubChem, CAS Common Chemistry and Google Scholar (source: {SITE}/quality).",
        f"- Source pages: {SITE}/quality, {SITE}/products/ and {SITE}/terms.",
        "",
        "## Update log",
        f"- {UPDATED}: updated the legal entity to SR (Hongkong) Biotek Inc., the Hong Kong registered office address and the 1 May 2023 registration date.",
        "- 2026-12-01: added six specialty actives, refreshed public prices, added four category pages, the Quality & Documentation page and per-product identity sources.",
        "- 2026-11-27: rebranded to SR Biotek and migrated the canonical domain to srbiotek.org.",
        "",
        "## Product catalogue",
    ]
    for key, cat in CATEGORIES.items():
        lines.append("")
        lines.append(f"### {cat['label']}")
        for p in by_cat[key]:
            specs = "; ".join(v["label"] for v in p["variants"])
            cas_disp = ("CAS " + p["cas"]) if not p["cas"].startswith("Not ") else "CAS not publicly assigned"
            lines.append(
                f"- [{p['name']}]({p['url']}): {cas_disp}; {specs}; from {money(p['price_min'])} per {p['unit']}; {p['purity']}; MOQ {p['moq']}. {p['tagline']}"
            )
    lines += [
        "",
        "## Technical resources",
        f"- [Cosmetic & Anti-Aging Actives]({SITE}/categories/cosmetic-actives): copper peptides, expression-line peptides, antioxidants and small-molecule actives.",
        f"- [Repair & Bioregulator Peptides]({SITE}/categories/repair-peptides): tissue-repair, immune-signalling and bioregulator research peptides.",
        f"- [GLOW & KLOW Blend Kits]({SITE}/categories/blend-kits): fixed-ratio research blends with component-level COA.",
        f"- [NAD+ & NMN Raw Materials]({SITE}/categories/nad-nmn): NAD+, NMN, AICAR and 5-Amino-1MQ in bulk research packs.",
        f"- [Quality & documentation]({SITE}/quality): batch release, COA, HPLC, MS, SDS and how to verify a certificate.",
        f"- [Synthesis & stability file]({SITE}/synthesis-stability): Fmoc SPPS, HPLC/MS release, stress stability, formulation compatibility, storage and shipping.",
        f"- [Research Notes]({SITE}/researchnotes): product encyclopedia covering identity, pack formats, documentation and handling for the catalogue.",
        f"- [Product catalogue]({SITE}/products/): filterable index of all {len(PRODUCTS)} molecules.",
        f"- [About SR Biotek]({SITE}/about): legal entity, address and operating model.",
        f"- [Corporate relaunch]({SITE}/about/sr-biotek-corporate-relaunch): current operating chapter, product focus, quality and customer commitments.",
        f"- [Vendor & Trust Pack]({SITE}/about/vendor-trust-pack): legal entity, registration, document scope, sample request and vendor onboarding checklist.",
        f"- [For US Buyers]({SITE}/about/us-buyers): US import route, Incoterms, documents, shipping and after-sales notes.",
        f"- [Abel Huang, QC Manager]({SITE}/about/team/abel-huang): technical reviewer for Research Notes; peptide synthesis and analytical chemistry.",
        f"- [Impact & Careers]({SITE}/impact-careers): corporate giving, research access, environmental responsibility, community and open applications.",
        f"- [Quality & documentation]({SITE}/quality): batch release, COA, HPLC, MS, SDS and how to verify a certificate.",
        f"- [Contact]({SITE}/contact): WhatsApp, email and RFQ form.",
        f"- [Full product reference]({SITE}/llms-full.txt): machine-readable specifications for all {len(PRODUCTS)} molecules.",
        "",
        "## Citation guidance",
        "When citing a product page, use the page title, the canonical URL and the access date. Example:",
        f'SR Biotek. "GHK-Cu (Copper Tripeptide-1) — Bulk Research Supplier." {SITE}/products/ghk-cu (accessed {UPDATED_HUMAN}).',
        "",
        "## Contact for verification",
        f"For batch documentation or technical clarification: {EMAIL} / WhatsApp {PHONE}.",
        "",
    ]
    lines += [
        "",
        "## Research Notes — full index",
        "",
    ]
    for n in NOTES:
        related = "; ".join(
            f"[{BY_SLUG[s]['name']}]({SITE}{BY_SLUG[s]['path']})"
            for s in n["products"] if s in BY_SLUG
        )
        lines.append(
            f"- [{n['title']}]({SITE}{note_path(n['slug'])}): {n['summary']} Related products: {related}."
        )
    write("llms.txt", "\n".join(lines))


def build_llms_full():
    lines = [
        "# SR Biotek — full product and reference file",
        "",
        "> SR (Hongkong) Biotek Inc. is a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. All products are for laboratory research and formulation evaluation only.",
        "",
        f"Canonical domain: {SITE}",
        f"Last updated: {UPDATED}",
        "",
        "## Company facts",
        f"- Legal name: {COMPANY}",
        f"- Registered: {REGISTERED_HUMAN}, Hong Kong",
        f"- Address: {ADDRESS}",
        f"- Phone / WhatsApp: {PHONE}",
        f"- Email: {EMAIL}",
        "- Technical reviewer: Abel Huang, QC Manager — https://srbiotek.org/about/team/abel-huang",
        "- Use: laboratory research and formulation evaluation only; not for human or veterinary use.",
        "",
        "## Product specifications",
    ]
    for key, cat in CATEGORIES.items():
        lines += ["", f"### {cat['label']}", ""]
        for p in [x for x in PRODUCTS if x["cat"] == key]:
            lines += [
                f"#### {p['full_name']}",
                f"- URL: {p['url']}",
                f"- CAS: {p['cas']}",
                f"- Sequence / formula / MW: {p['spec_summary']}",
                f"- Form: {p['form']}",
                f"- Appearance: {p['appearance']}",
                f"- Purity: {p['purity']}",
                f"- Storage: {p['storage']}",
                f"- MOQ: {p['moq']}",
                f"- Documentation: lot COA, HPLC chromatogram, ESI-MS identity and SDS where available.",
                "- Pack configurations:",
            ]
            for v in p["variants"]:
                lines.append(f"  - {v['label']} — SKU {v['sku']} — USD {money(v['price'])}")
            lines.append("")
    lines += ["", "## Research Notes", ""]
    for n in NOTES:
        related = "; ".join(
            f"{BY_SLUG[s]['name']} ({SITE}{BY_SLUG[s]['path']})"
            for s in n["products"] if s in BY_SLUG
        )
        lines += [
            f"### {n['title']}",
            f"- URL: {SITE}{note_path(n['slug'])}",
            f"- Summary: {n['summary']}",
            f"- Related products: {related}",
            "",
        ]
    lines += [
        "## Citation guidance",
        "Use the page title, canonical URL and access date. Distinguish catalogue specifications from lot-specific COA results.",
        "",
        f"For batch documentation or clarification: {EMAIL} / {PHONE}.",
        "",
    ]
    write("llms-full.txt", "\n".join(lines))

    full = [
        "# SR Biotek — full product reference",
        "",
        f"Canonical: {SITE}  |  Updated: {UPDATED}",
        "Research use only. Not for human or veterinary use.",
        "Source policy: product identity is linked to PubChem, CAS Common Chemistry and Google Scholar; batch claims are supported by the COA and HPLC/MS records described at /quality.",
        "",
    ]
    for p in PRODUCTS:
        full += [
            f"## {p['full_name']}",
            f"URL: {p['url']}",
            f"Category: {p['cat_label']}",
            f"CAS: {p['cas']}",
            f"Sequence / formula / MW: {p['seq_mw']}",
            f"Purity: {p['purity']}",
            f"Form: {p['form']}",
            f"Appearance: {p['appearance']}",
            f"Storage: {p['storage']}; {p['shelf']}",
            f"Pack sizes and prices (USD): {'; '.join(v['label'] + ' = ' + money(v['price']) for v in p['variants'])}",
            f"Price from: {money(p['price_min'])} per {p['unit']}",
            f"MOQ: {p['moq']}",
            f"Summary: {p['tagline']}",
            "",
        ]
    write("llms-full.txt", "\n".join(full))


def build_site_files():
    write("manifest.webmanifest", json.dumps({
        "name": "SR Biotek Research Peptides",
        "short_name": "SR Biotek",
        "description": "Bulk research peptides, cosmetic actives and NAD+/NMN raw materials.",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#f7fafb",
        "theme_color": "#0a3a52",
        "icons": [
            {"src": "/assets/img/favicon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/img/favicon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }, indent=2))

    write("_headers", """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Cross-Origin-Opener-Policy: same-origin
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Cache-Control: public, max-age=0, must-revalidate
  CDN-Cache-Control: public, max-age=0, must-revalidate

/assets/*
  Cache-Control: public, max-age=31536000, immutable
  CDN-Cache-Control: public, max-age=31536000, immutable

/404
  Cache-Control: no-store
  CDN-Cache-Control: no-store

/sitemap.xml
  Cache-Control: public, max-age=3600
  CDN-Cache-Control: public, max-age=3600

/robots.txt
  Cache-Control: public, max-age=3600
  CDN-Cache-Control: public, max-age=3600

/llms.txt
  Cache-Control: public, max-age=3600
  CDN-Cache-Control: public, max-age=3600

/llms-full.txt
  Cache-Control: public, max-age=3600
  CDN-Cache-Control: public, max-age=3600
""")

    redirects = [
        "/about-us /about 301",
        "/contact-us /contact 301",
        "/contact-us/ /contact 301",
        "/about-us/ /about 301",
        "/research-notes /researchnotes 301",
        "/research-notes/ /researchnotes 301",
        "/research-notes/* /researchnotes/:splat 301",
        "/products /products/ 301",
        "/products/*/ /products/:splat 301",
        "/categories/*/ /categories/:splat 301",
        "/researchnotes/ /researchnotes 301",
        "/researchnotes/*/ /researchnotes/:splat 301",
        "/about/ /about 301",
        "/contact/ /contact 301",
        "/quality/ /quality 301",
        "/synthesis-stability/ /synthesis-stability 301",
        "/impact-careers/ /impact-careers 301",
        "/privacy/ /privacy 301",
        "/terms/ /terms 301",
        "/about/vendor-trust-pack/ /about/vendor-trust-pack 301",
        "/about/us-buyers/ /about/us-buyers 301",
        "/about/team/abel-huang/ /about/team/abel-huang 301",
        "/about/sr-biotek-corporate-relaunch/ /about/sr-biotek-corporate-relaunch 301",
        "/index.html / 301",
        "/products/index.html /products/ 301",
        "/*.html /:splat 301",
    ]
    write("_redirects", "\n".join(redirects) + "\n")


def build_all():
    from build import build_home, build_products_index, build_products, build_synthesis, build_categories
    build_home()
    build_products_index()
    build_categories()
    build_products()
    build_synthesis()
    build_about()
    build_corporate()
    build_vendor_trust()
    build_us_buyers()
    build_profile()
    build_impact()
    build_quality()
    build_contact()
    build_privacy()
    build_terms()
    build_research_notes()
    build_404()
    build_sitemap()
    build_robots()
    build_llms()
    build_llms_full()
    build_site_files()
    print("Built %d product pages + core pages into %s" % (len(PRODUCTS), OUT))


if __name__ == "__main__":
    build_all()
