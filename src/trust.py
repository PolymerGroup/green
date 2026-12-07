# -*- coding: utf-8 -*-
"""Vendor trust and US buyer pages."""
from data import (SITE, BRAND, COMPANY, ADDRESS, REGISTERED_HUMAN, EMAIL, PHONE, PHONE_TEL,
                  UPDATED, UPDATED_HUMAN)
from ui import e, icon, breadcrumb, cta_band, faq_block
from build import org_node, breadcrumb_schema, faq_schema, clamp_desc

VENDOR_PATH = "/about/vendor-trust-pack"
US_PATH = "/about/us-buyers"

VENDOR_TITLE = "Vendor & Trust Pack | SR Biotek"
VENDOR_DESC = "Verify SR (Hongkong) Biotek Inc., request lot documents and review the vendor onboarding checklist."
US_TITLE = "For US Buyers | SR Biotek"
US_DESC = "US import, documentation, shipping and support notes for SR (Hongkong) Biotek Inc. research peptides."

VENDOR_FAQS = [
    ("What is the legal name of the supplier?",
     "The contracting entity is SR (Hongkong) Biotek Inc., registered in Hong Kong on 1 May 2023. The brand is SR Biotek."),
    ("Can you send a sample COA before I order?",
     "Yes. Send the product, SKU and destination. We will share the current lot COA and the available HPLC/MS/SDS records for that lot. A COA is lot-specific, so we do not present a generic certificate as a batch result."),
    ("Do you provide a vendor onboarding pack?",
     "Yes, on request. The pack can include the company registration details, product specification, current lot COA, HPLC/MS records, SDS, research-use statement and a completed vendor questionnaire where the fields are applicable."),
    ("Are you ISO, GMP or FDA certified?",
     "This page does not claim ISO, GMP or FDA certification. If a specific certificate or third-party report is required, state the scope and destination so availability can be confirmed in writing."),
    ("Can you provide a third-party test report?",
     "Third-party testing can be discussed as a project requirement. The laboratory, method, sample and report scope must be agreed before testing; availability depends on the product and lot."),
    ("What documents are not available?",
     "We do not provide a generic COA, a fabricated analytical result, an FDA approval letter or a certificate we cannot substantiate for the specific product and site."),
]

US_FAQS = [
    ("Is SR Biotek a US company?",
     "No. The supplier is SR (Hongkong) Biotek Inc., registered in Hong Kong. This site lists a Hong Kong office; it does not list a US legal entity or US warehouse. US buyers should confirm the import route and Incoterm before ordering."),
    ("Who is the importer of record?",
     "Unless a delivered term such as DDP is agreed in writing, the US buyer or its broker is the importer of record and is responsible for entry, duties, taxes and local compliance."),
    ("What shipping terms are available?",
     "Incoterms are confirmed in the quotation. Common options are EXW, FOB, CIF and DAP; DDP may be available for some destinations but must be quoted and confirmed. This page is not a legal or customs ruling."),
    ("How long does delivery take?",
     "Stock items are typically dispatched in 2–3 business days after payment and order confirmation. Transit time depends on the carrier, destination and customs. The quotation states the expected lead time; it is not a guarantee."),
    ("What documents come with a shipment?",
     "The standard commercial package includes a commercial invoice, packing list, lot COA, HPLC/MS records where available, SDS and the research-use statement. Import permits or additional certificates remain destination-specific."),
    ("Do you ship at ambient temperature?",
     "Standard lyophilized peptide shipments are ambient. If a validated cold-chain configuration is required, discuss it before the order so the packing, carrier and documentation can be quoted."),
    ("Can I use a US freight forwarder?",
     "Yes. Provide the forwarder details and the desired Incoterm in the RFQ. The buyer remains responsible for import clearance unless a different written arrangement is agreed."),
    ("What if the shipment is damaged or the documents do not match?",
     "Report visible damage or a documentation discrepancy within 5 business days with photographs, the lot number and the packing list. We will review the batch record and the applicable terms before proposing a resolution."),
]


def vendor_body():
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("About", "/about"), ("Vendor & Trust Pack", None)])}
    <div class="eyebrow">Vendor &amp; Trust Pack</div>
    <h1>Verify the supplier before you verify the vial.</h1>
    <p>A practical pack for procurement, QA and vendor-onboarding teams: legal entity, registration, address, document scope, sample-document request and the limits of what we claim.</p>
  </div>
</section>

<section class="section">
  <div class="wrap article-layout">
    <article class="article-body">
      <p class="note-summary">SR (Hongkong) Biotek Inc. is a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. This page explains what a buyer can verify now, what documents can be requested for a specific lot, and what the company does not claim.</p>

      <h2>Legal entity and registration</h2>
      <p>The contracting entity is <strong>{e(COMPANY)}</strong>, registered in Hong Kong on {e(REGISTERED_HUMAN)}. The brand used on the website is SR Biotek. The registered office address is {e(ADDRESS)}.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Field</th><th>Current information</th></tr></thead>
        <tbody>
          <tr><td>Legal name</td><td>{e(COMPANY)}</td></tr>
          <tr><td>Registration date</td><td>{e(REGISTERED_HUMAN)}, Hong Kong</td></tr>
          <tr><td>Registered office</td><td>{e(ADDRESS)}</td></tr>
          <tr><td>Brand</td><td>SR Biotek</td></tr>
          <tr><td>Business focus</td><td>Integrated trading and manufacturing; cosmetic, anti-aging and repair peptides</td></tr>
          <tr><td>Contact</td><td><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></td></tr>
        </tbody>
      </table></div>

      <h2>What you can verify now</h2>
      <p>A supplier review should separate what is visible on the website from what is only available for a specific lot. The table below makes that distinction explicit.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Item</th><th>Status</th><th>How to verify</th></tr></thead>
        <tbody>
          <tr><td>Legal entity</td><td>Public</td><td>Compare this page, quotation, invoice and COA</td></tr>
          <tr><td>Product identity</td><td>Public</td><td>Product page: name, CAS/sequence, formula, MW, form</td></tr>
          <tr><td>Pack and SKU</td><td>Public</td><td>Product page and written quotation</td></tr>
          <tr><td>Lot COA</td><td>Lot-specific</td><td>Request the current lot for the exact SKU</td></tr>
          <tr><td>HPLC / MS records</td><td>Lot-specific</td><td>Request with the COA; method and spectrum</td></tr>
          <tr><td>SDS</td><td>Product-specific</td><td>Request the current SDS for the product and form</td></tr>
          <tr><td>Technical reviewer</td><td>Public</td><td>Abel Huang, QC Manager — <a href="/about/team/abel-huang">profile</a></td></tr>
          <tr><td>Research-use statement</td><td>Public</td><td>Product page, label and terms</td></tr>
        </tbody>
      </table></div>

      <h2>Documentation package</h2>
      <p>The standard release package described in the current catalogue is a lot-specific COA, HPLC chromatogram, MS identity record and SDS. Availability depends on the product and lot. Additional testing, a customer-specific specification or a vendor questionnaire should be requested in the RFQ.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Document</th><th>When provided</th><th>Notes</th></tr></thead>
        <tbody>
          <tr><td>Lot-specific COA</td><td>With the current lot</td><td>Must identify product, lot, method and result</td></tr>
          <tr><td>HPLC chromatogram</td><td>With the COA where available</td><td>Method, wavelength and integration should be stated</td></tr>
          <tr><td>ESI-MS identity record</td><td>With the COA where available</td><td>Supports identity; not a purity result</td></tr>
          <tr><td>SDS</td><td>For the product and form</td><td>Handling information, not a regulatory approval</td></tr>
          <tr><td>Certificate of incorporation</td><td>Vendor onboarding, on request</td><td>Redacted copy where appropriate</td></tr>
          <tr><td>Bank / beneficiary letter</td><td>Before first payment, on request</td><td>Must match the contracting entity</td></tr>
          <tr><td>Third-party report</td><td>Project-specific</td><td>Scope, laboratory and sample agreed first</td></tr>
        </tbody>
      </table></div>

      <h2>Sample documents: request the current lot</h2>
      <p>A COA is a batch record, not a marketing brochure. Publishing a generic certificate as a “sample” would make it harder, not easier, for a QA reviewer to know what was tested. We therefore ask buyers to request the current lot documents for the exact product and pack.</p>
      <p>Send the product name, SKU, pack size, destination and the document list you need. We will confirm what is available for that lot. If a document cannot be provided, we will say so rather than create a substitute.</p>
      <p><a class="btn btn-primary" href="/contact">Request current lot documents {icon("arrow", "arrow")}</a></p>

      <h2>Vendor onboarding checklist</h2>
      <p>Use this checklist for your supplier record. It is deliberately short enough to complete before a first order.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>#</th><th>Check</th><th>Record to keep</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Legal name and registration</td><td>Company page and registration details</td></tr>
          <tr><td>2</td><td>Registered office</td><td>Address and contact confirmation</td></tr>
          <tr><td>3</td><td>Product identity</td><td>Specification and CAS/sequence</td></tr>
          <tr><td>4</td><td>Pack and SKU</td><td>Quotation line and product page</td></tr>
          <tr><td>5</td><td>Lot COA</td><td>COA for the exact lot</td></tr>
          <tr><td>6</td><td>Analytical records</td><td>HPLC and MS record</td></tr>
          <tr><td>7</td><td>SDS and RUO</td><td>SDS plus label statement</td></tr>
          <tr><td>8</td><td>Bank beneficiary</td><td>Name matching the contracting entity</td></tr>
        </tbody>
      </table></div>

      <h2>Technical review</h2>
      <p>Research Notes are technically reviewed by <a href="/about/team/abel-huang">Abel Huang</a>, QC Manager at {e(COMPANY)}. His review focuses on peptide identity, purity, analytical records and the consistency between specifications, COA data and batch documentation.</p>
      <p>The review is a technical-content review, not a regulatory approval, a clinical endorsement or a substitute for the buyer's own quality assessment.</p>

      <h2>What we do not claim</h2>
      <p>This page does not claim ISO, GMP or FDA certification, a US office or a US warehouse. If a specific certificate, site qualification or third-party report is required, state the scope in the RFQ so availability can be confirmed in writing.</p>
      <p>All products are supplied for laboratory research and formulation evaluation only. They are not medicines, foods, retail cosmetics or veterinary products, and they are not for human or veterinary use.</p>

      <h2>Vendor pack FAQ</h2>
      {faq_block(VENDOR_FAQS, heading="Vendor questions", eyebrow="Procurement & QA", intro="Short answers for vendor onboarding, document requests and claim boundaries.")}
    </article>

    <aside class="article-aside">
      <div class="aside-card">
        <div class="eyebrow">At a glance</div>
        <ul class="aside-links">
          <li><strong>Legal name:</strong> {e(COMPANY)}</li>
          <li><strong>Registered:</strong> {e(REGISTERED_HUMAN)}, Hong Kong</li>
          <li><strong>Business:</strong> cosmetic, anti-aging and repair peptides</li>
          <li><strong>Use:</strong> laboratory research only</li>
        </ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Related pages</div>
        <ul class="aside-links">
          <li><a href="/about">About SR Biotek</a></li>
          <li><a href="/quality">Quality &amp; Documentation</a></li>
          <li><a href="/about/team/abel-huang">Abel Huang, QC Manager</a></li>
          <li><a href="/about/us-buyers">For US Buyers</a></li>
          <li><a href="/contact">Request documents</a></li>
        </ul>
      </div>
    </aside>
  </div>
</section>

{cta_band("Need a vendor questionnaire completed?", "Send the form, product, pack size and destination. We will answer from the current records and state clearly what is not available.")}
'''


def us_body():
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("About", "/about"), ("For US Buyers", None)])}
    <div class="eyebrow">For US Buyers</div>
    <h1>Import, documentation and support, without a US entity claim.</h1>
    <p>A practical note for US laboratories, formulators and procurement teams buying from a Hong Kong supplier. It explains the import route, documents, lead time and the limits of the supplier's role.</p>
  </div>
</section>

<section class="section">
  <div class="wrap article-layout">
    <article class="article-body">
      <p class="note-summary">SR (Hongkong) Biotek Inc. is a Hong Kong-registered supplier. This site lists a Hong Kong office and does not list a US legal entity or US warehouse. Unless a delivered term is agreed in writing, the US buyer or its broker is the importer of record.</p>

      <h2>Entity and import route</h2>
      <p>The supplier is <strong>{e(COMPANY)}</strong>, registered in Hong Kong on {e(REGISTERED_HUMAN)}. The registered office is {e(ADDRESS)}. The brand is SR Biotek. Orders are exported from Hong Kong unless the written quotation states otherwise.</p>
      <p>US buyers should confirm the import route before the first order: importer of record, customs broker, Incoterm, duties and any product-specific permit. SR Biotek can provide commercial and product documents; it cannot decide the buyer's local compliance position.</p>

      <h2>Before you order</h2>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Question</th><th>What to confirm</th></tr></thead>
        <tbody>
          <tr><td>Who is the supplier?</td><td>SR (Hongkong) Biotek Inc., Hong Kong; not a US entity</td></tr>
          <tr><td>Who imports?</td><td>US buyer or broker, unless DDP is agreed in writing</td></tr>
          <tr><td>Which Incoterm?</td><td>EXW, FOB, CIF or DAP; DDP only if quoted</td></tr>
          <tr><td>Which documents?</td><td>Commercial invoice, packing list, COA, HPLC/MS, SDS, RUO statement</td></tr>
          <tr><td>Which permit?</td><td>Destination- and product-specific; buyer/broker confirms</td></tr>
          <tr><td>Which use?</td><td>Laboratory research and formulation evaluation only</td></tr>
        </tbody>
      </table></div>

      <h2>Shipping and lead time</h2>
      <p>Stock items are typically dispatched in 2–3 business days after payment and order confirmation. Express shipments use DHL, FedEx or UPS with tracking. Transit time depends on the carrier, destination and customs; the quotation states the expected lead time and is not a guarantee.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Item</th><th>Standard practice</th></tr></thead>
        <tbody>
          <tr><td>Quotation target</td><td>Within 12 business hours, Monday–Saturday</td></tr>
          <tr><td>Stock dispatch</td><td>2–3 business days after payment</td></tr>
          <tr><td>Carrier</td><td>DHL, FedEx or UPS, with tracking</td></tr>
          <tr><td>Temperature</td><td>Ambient for standard lyophilized shipments</td></tr>
          <tr><td>Cold chain</td><td>Discuss before ordering if a validated configuration is required</td></tr>
          <tr><td>Import clearance</td><td>Buyer/broker responsibility unless agreed otherwise</td></tr>
        </tbody>
      </table></div>

      <h2>Documents we can provide</h2>
      <p>The standard commercial and quality package is listed below. Availability depends on the product and lot; the quotation should state what is included.</p>
      <div class="table-wrap"><table class="data-table">
        <thead><tr><th>Document</th><th>Purpose</th></tr></thead>
        <tbody>
          <tr><td>Commercial invoice</td><td>Customs value, seller, buyer and Incoterm</td></tr>
          <tr><td>Packing list</td><td>Packages, contents and net weight</td></tr>
          <tr><td>Lot COA</td><td>Batch-specific release result</td></tr>
          <tr><td>HPLC / MS records</td><td>Analytical support for the COA</td></tr>
          <tr><td>SDS</td><td>Handling and hazard information</td></tr>
          <tr><td>RUO statement</td><td>Research-use boundary</td></tr>
          <tr><td>Certificate of incorporation</td><td>Vendor onboarding, on request</td></tr>
        </tbody>
      </table></div>

      <h2>Payment and after-sales</h2>
      <p>Payment is by bank transfer, T/T or Wise unless another method is agreed in writing. A proforma invoice is issued before payment. Bank details should match the contracting entity; verify any change through a known contact, not only an email.</p>
      <p>Inspect the shipment on arrival. Report visible damage or a documentation discrepancy within 5 business days with photographs, the lot number and the packing list. Claims are reviewed against the batch record and the applicable terms; the process is not a guarantee of a particular outcome.</p>

      <h2>What this page does not do</h2>
      <p>This page is not legal, customs or import advice. It does not claim FDA approval, a US office, a US warehouse, ISO/GMP certification or a clinical indication. If a US-specific requirement applies to your organization, confirm it with your counsel, broker or import specialist before ordering.</p>

      <h2>US buyer FAQ</h2>
      {faq_block(US_FAQS, heading="US buyer questions", eyebrow="Import & support", intro="Direct answers on supplier identity, import responsibility, documents, shipping and after-sales.")}
    </article>

    <aside class="article-aside">
      <div class="aside-card">
        <div class="eyebrow">At a glance</div>
        <ul class="aside-links">
          <li><strong>Supplier:</strong> {e(COMPANY)}</li>
          <li><strong>Location:</strong> Wan Chai, Hong Kong</li>
          <li><strong>US entity:</strong> not listed on this site</li>
          <li><strong>US warehouse:</strong> not listed on this site</li>
          <li><strong>Use:</strong> laboratory research only</li>
        </ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Related pages</div>
        <ul class="aside-links">
          <li><a href="/about/vendor-trust-pack">Vendor &amp; Trust Pack</a></li>
          <li><a href="/quality">Quality &amp; Documentation</a></li>
          <li><a href="/terms">Terms &amp; research-use policy</a></li>
          <li><a href="/contact">Contact &amp; RFQ</a></li>
        </ul>
      </div>
    </aside>
  </div>
</section>

{cta_band("Need a US import-ready quotation?", "Send the product, pack size, destination and desired Incoterm. We will confirm what can be included and what remains the buyer's responsibility.")}
'''


def build_vendor_trust():
    schema = [
        {
            "@type": "AboutPage",
            "@id": SITE + VENDOR_PATH + "#webpage",
            "url": SITE + VENDOR_PATH,
            "name": "Vendor & Trust Pack | SR Biotek",
            "description": clamp_desc(VENDOR_DESC),
            "datePublished": "2026-12-07",
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": {"@id": SITE + "/#organization"},
            "inLanguage": "en",
        },
        faq_schema(VENDOR_FAQS, SITE + VENDOR_PATH + "#faq"),
        breadcrumb_schema([("Home", "/"), ("About", "/about"), ("Vendor & Trust Pack", VENDOR_PATH)]),
    ]
    from build import page, write
    write("about/vendor-trust-pack.html", page(
        VENDOR_TITLE, VENDOR_DESC, VENDOR_PATH, vendor_body(), schema,
        og_type="article", og_image="/assets/img/og/about.png",
        keywords="SR Biotek vendor pack, peptide supplier verification, COA request, Hong Kong peptide supplier",
    ))


def build_us_buyers():
    schema = [
        {
            "@type": "AboutPage",
            "@id": SITE + US_PATH + "#webpage",
            "url": SITE + US_PATH,
            "name": "For US Buyers | SR Biotek",
            "description": clamp_desc(US_DESC),
            "datePublished": "2026-12-07",
            "dateModified": UPDATED,
            "isPartOf": {"@id": SITE + "/#website"},
            "mainEntity": {"@id": SITE + "/#organization"},
            "inLanguage": "en",
        },
        faq_schema(US_FAQS, SITE + US_PATH + "#faq"),
        breadcrumb_schema([("Home", "/"), ("About", "/about"), ("For US Buyers", US_PATH)]),
    ]
    from build import page, write
    write("about/us-buyers.html", page(
        US_TITLE, US_DESC, US_PATH, us_body(), schema,
        og_type="article", og_image="/assets/img/og/about.png",
        keywords="US peptide import, research peptide supplier Hong Kong, peptide COA, research use only",
    ))
