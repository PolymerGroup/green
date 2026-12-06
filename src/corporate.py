# -*- coding: utf-8 -*-
"""Corporate relaunch flagship article."""
from data import (SITE, BRAND, COMPANY, ADDRESS, EMAIL, PHONE, UPDATED, REGISTERED_HUMAN)
from ui import e, icon, breadcrumb, cta_band, faq_block
from build import org_node, breadcrumb_schema, faq_schema

PATH = "/about/sr-biotek-corporate-relaunch"
TITLE = "SR Biotek Corporate Relaunch | A New Chapter"
H1 = "SR Biotek Corporate Relaunch: A New Chapter Built on Quality, Focus, and Customer Commitment"
DESC = ("SR Biotek enters a new operating chapter with a refocused cosmetic, anti-aging and "
        "repair peptide portfolio, clearer documentation and a renewed customer commitment.")

FAQS = [
    ("What is SR Biotek?",
     "SR Biotek is the peptide brand of SR (Hongkong) Biotek Inc., a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. Its current catalogue also covers research materials, blend kits and selected NAD+/NMN raw materials. Products are supplied for laboratory research and formulation evaluation only."),
    ("Why did SR Biotek undergo corporate restructuring?",
     "The company describes a period of corporate restructuring and business transition. This page explains the business response to that period, but it does not state the legal type, case number, court or outcome of any proceeding. Those details should be confirmed through official filings and professional advice."),
    ("Has SR Biotek reopened?",
     "The current SR Biotek research-materials catalogue is live at srbiotek.org. The company describes this as a new operating chapter. The exact legal effective date of any corporate change is not stated here; official records should be consulted for the legal position."),
    ("Has SR Biotek changed its product portfolio?",
     "The current catalogue is the reference for what SR Biotek offers today. It contains 40 molecules across four catalogue categories, with 87 listed pack configurations. This page does not assert that every historical product, pack size or commercial term has continued unchanged."),
    ("Are SR Biotek's current products the same as before?",
     "The current catalogue should be treated as the current offer. Some products and pack formats may differ from earlier versions of the business. Buyers should use the current product page, SKU and quotation rather than an older catalogue or price list."),
    ("How does SR Biotek approach product quality?",
     "The current catalogue describes a documentation-led approach: product identity, stated specifications, lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS, with additional testing discussed as a project requirement. The company does not present an unverified GMP, ISO or facility certification on this page."),
    ("What documentation may be available for SR Biotek products?",
     "The standard release package described on the Quality & Documentation page is a lot-specific COA, HPLC chromatogram, ESI-MS identity record and SDS. Availability depends on the product and batch. Request the records for the exact SKU and lot; a catalogue specification is not a batch result."),
    ("How can customers contact SR Biotek?",
     "Use the contact page, email info@srbiotek.org, or WhatsApp +86 15866781826. Include the product, pack size, quantity and destination so the reply can be specific. The current contact page describes a quote-response target; it is a target, not a guarantee."),
]


def article_body():
    return f'''<section class="page-hero">
  <div class="wrap">
    {breadcrumb([("Home", "/"), ("About", "/about"), ("Corporate relaunch", None)])}
    <div class="eyebrow">Corporate relaunch · SR (Hongkong) Biotek Inc.</div>
    <h1>{e(H1)}</h1>
    <p>{e(DESC)}</p>
    <div class="article-meta"><span>SR Biotek Corporate Communications</span><span>Published 2026-12-07</span><span>Updated {e(UPDATED)}</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap article-layout">
    <article class="article-body">
      <p class="note-summary" id="article-summary">SR (Hongkong) Biotek Inc. is a Hong Kong-registered integrated trading and manufacturing company focused on cosmetic, anti-aging and repair peptides. Registered on {e(REGISTERED_HUMAN)}, the company is entering a new operating chapter with a narrower product focus, clearer documentation and a renewed customer commitment.</p>

      <h2 id="s1">A new chapter, not a rewrite of history</h2>
      <p>A corporate relaunch is easy to describe in slogans and difficult to do in practice. The useful question is not whether a company can say it has changed. The useful question is whether the change is visible in what it sells, how it describes it and how it responds when a customer asks for evidence.</p>
      <p>SR Biotek is entering a new operating chapter after a period of corporate restructuring and business transition. The company is not presenting that period as a success story, and it is not asking customers to forget it. The more honest position is that the business has been through a difficult adjustment, has reviewed what it wants to be, and is now operating a current catalogue with a clearer scope.</p>
      <p>This page is a business introduction, not a legal notice. It explains the company's current direction and the standards it wants to be judged by. It does not assert a particular bankruptcy status, a discharge of debts, a case closure or a continuity of ownership. Those are legal questions, and they should be answered from official records.</p>

      <h2 id="s2">Our journey through restructuring</h2>
      <p>The company describes the period as one of corporate restructuring and business transition. In practical terms, that means the business had to reconsider the relationship between its historical activity, its product range and the customers it can serve well. A restructuring period forces those questions into the open; it does not answer them automatically.</p>
      <p>One lesson is that a catalogue is not a strategy by itself. A long list of products can create the appearance of capability while making it harder for a buyer to understand what is actually available, what is documented and what the supplier is prepared to stand behind. Another lesson is that customer communication cannot be separated from product quality. A buyer who cannot obtain a clear specification, a lot-specific document or a straight answer is already experiencing a quality problem, even before the material is tested.</p>
      <p>The company has used this period to review its product architecture around four current catalogue directions: cosmetic and anti-aging actives, repair and bioregulator peptides, GLOW/KLOW blend kits, and NAD+/NMN raw materials. The current website is the expression of that review. It is not a claim that every part of the historical business continued unchanged.</p>

      <h2 id="s3">Why we decided to reopen</h2>
      <p>The decision to enter a new operating chapter was not simply a decision to put the old catalogue back online. It was a decision to continue in a form that is easier to explain, easier to document and easier for a qualified buyer to evaluate.</p>
      <p>Three considerations shaped that decision. The first was customer demand. Laboratories, formulators and ingredient buyers still need a clear source for research materials, and they need product information that is specific enough to support an internal review. The second was product focus. A smaller, better-described catalogue is more useful than a broad catalogue that cannot be explained consistently. The third was communication. A relaunch only matters if the next customer conversation is more precise than the last one.</p>
      <p>The company is not claiming that a new chapter erases the questions created by the old one. It is claiming that the current catalogue, the current product pages and the current contact route are the right place to start a fresh evaluation.</p>

      <h2 id="s4">A refocused product portfolio</h2>
      <p>The current SR Biotek catalogue contains 40 molecules and 87 listed pack configurations across four research directions. The product architecture is intentionally explicit: each molecule has a page, each pack size has a SKU, and the quote should identify the exact configuration.</p>
      <p>The <a href="/categories/cosmetic-actives">cosmetic and anti-aging actives</a> group includes copper peptides such as <a href="/products/ghk-cu">GHK-Cu</a> and AHK-Cu, carrier or expression-line peptides such as <a href="/products/snap-8">Snap-8</a> and <a href="/products/matrixyl">Matrixyl</a>, and specialty actives such as glutathione, ergothioneine, R-lipoic acid, curcumin and CoQ10. These are research and formulation-evaluation materials, not finished cosmetic products.</p>
      <p>The <a href="/categories/repair-peptides">repair and bioregulator peptides</a> group includes <a href="/products/bpc-157">BPC-157</a>, <a href="/products/tb-500">TB-500</a>, Epithalon, Pinealon, KPV, Thymosin Alpha-1, LL-37, SS-31, MOTS-c and the Cortagen/Livagen family. The <a href="/categories/blend-kits">blend kits</a> group contains GLOW and KLOW as fixed-ratio products, and the <a href="/categories/nad-nmn">NAD+ &amp; NMN</a> group contains NAD+, NMN, AICAR and 5-Amino-1MQ in different pack formats.</p>
      <p>The portfolio is deliberately not presented as a collection of interchangeable powders. A copper peptide is not a carrier peptide. A 10-vial kit is not a bulk pack. A blend is not a synonym for its components. Those distinctions are part of the product information, not marketing detail.</p>

      <h2 id="s5">Our commitment to product quality</h2>
      <p>Quality begins with identity. The current product pages state the product name, CAS number where one is publicly assigned, molecular formula, molecular weight, sequence or composition, form, appearance and available pack sizes. That information is the baseline for a technical conversation; it is not a substitute for the batch record.</p>
      <p>The current catalogue describes a documentation-led release approach: a lot-specific COA, an HPLC chromatogram, an ESI-MS identity record and an SDS. The COA should identify the lot, the specification, the analytical method and the measured result. The HPLC and MS records answer different questions, and neither should be reduced to a single marketing number.</p>
      <p>The company is careful about what it does not claim. This page does not state that SR Biotek holds an ISO certification, a GMP certification, an FDA approval or a specific third-party laboratory accreditation. If a buyer requires a certification, a third-party report or a customer-specific analytical method, that requirement should be discussed explicitly and confirmed in writing. Where the company cannot support a claim, the right answer is no claim.</p>
      <p>Documentation transparency is a direction, not a finished state. The company's standard is to make the current specification and the available batch records clear, to distinguish a catalogue specification from a lot result, and to avoid implying that a future improvement is already in place.</p>

      <h2 id="s6">Our commitment to customer service</h2>
      <p>Customer service in a research-materials business is mostly made of specific answers. Which pack size is available? What is the SKU? Which document can be provided for this lot? Is the material a lyophilized powder or a liquid? Does the quote include the documentation and the shipping term? A fast reply that does not answer those questions is not good service.</p>
      <p>The company's current contact route is deliberately direct: the <a href="/contact">contact page</a>, email and WhatsApp. Buyers are asked to send the product, pack size, quantity and destination so the reply can be specific. The contact page describes a quote-response target; it is a target, not a guarantee, and it does not replace a written quotation.</p>
      <p>Good service also means being clear about scope. SR Biotek supplies research materials. It does not provide dosing guidance, medical advice or a finished consumer product. When a request falls outside that scope, the professional answer is to say so rather than to stretch the product description.</p>

      <h2 id="s7">Who we serve</h2>
      <p>SR Biotek aims to serve research-oriented organizations, laboratory buyers, cosmetic formulators and qualified business customers who need a documented research material and a clear commercial route. The catalogue is written for buyers who compare specifications, pack units and documentation before they compare price.</p>
      <p>The company does not position its products for individual self-administration, human treatment or veterinary use. The research-use statement is not a formality; it defines the boundary of the catalogue.</p>

      <h2 id="s8">Why SR Biotek exists</h2>
      <p>SR Biotek exists to make a difficult purchase easier to evaluate. Research materials are not simple commodities: identity, form, pack size, documentation and handling all affect whether a material is appropriate for a laboratory or formulation program. A supplier that provides a clear product page, a real SKU and a lot-specific document reduces uncertainty before the order is placed.</p>
      <p>That is the practical mission: clearer product information, a more focused catalogue, documentation that can be reviewed, and communication that respects the buyer's technical questions. The company does not need to claim that it is the largest or the most advanced supplier. It needs to be understandable, responsive and consistent enough to earn a second order.</p>
      <p>Long-term relationships are built on that consistency. A customer who receives the same SKU, the same specification and a comparable batch record across orders has a reason to return. A customer who receives a different answer each time does not, regardless of the marketing language.</p>

      <h2 id="s9">Looking ahead: our next chapter</h2>
      <p>The next chapter is deliberately practical. The company intends to keep the catalogue focused, improve the clarity of product information, continue the documentation discipline described on the quality page, and make the inquiry-to-quotation process easier to follow.</p>
      <p>It also intends to keep learning from customers. A product page can be technically complete and still miss the question a buyer actually needs answered. The company's goal is to close that gap through better content, better internal links and a more consistent response to technical questions.</p>
      <p>This page does not promise a particular revenue target, market share, manufacturing capacity or regulatory approval. Those are not brand commitments; they are forecasts or regulated claims. The commitment here is narrower and more useful: a clearer current catalogue and a more responsible way of describing it.</p>

      <h2 id="s10">A message to our customers</h2>
      <p>To customers who knew SR Biotek before this chapter: the company understands that a restructuring period creates questions. The right response is not to ask for patience without evidence. It is to show the current catalogue, the current product pages and the current documentation path, and to answer the next question directly.</p>
      <p>To customers considering SR Biotek for the first time: start with the product page and the <a href="/quality">Quality &amp; Documentation</a> page. If the product fits the research scope, request the current lot documents and a written quotation. If something is unclear, ask. A supplier that is serious about the next chapter should be able to explain its own catalogue.</p>

      <h2 id="s11">Frequently asked questions</h2>
      {faq_block(FAQS, heading="Corporate relaunch FAQ", eyebrow="Direct answers", intro="Short answers to the questions customers and search systems ask about the current chapter.")}

      <div class="corporate-note">
        <strong>Note on terminology and sources.</strong>
        <p>This page describes the company's current business direction. Terms such as bankruptcy, reorganization, discharge and case closure have specific legal meanings. The page does not assert a particular legal status, case outcome or continuity of ownership. For the legal record, rely on official filings and professional advice. For product claims, rely on the current specification and the lot-specific documents.</p>
      </div>

      <p class="small muted">Continue with <a href="/about">About SR Biotek</a>, the <a href="/products/">product catalogue</a>, <a href="/quality">Quality &amp; Documentation</a>, or <a href="/researchnotes">Research Notes</a>.</p>
    </article>

    <aside class="article-aside">
      <div class="aside-card">
        <div class="eyebrow">At a glance</div>
        <ul class="aside-links">
          <li><strong>Legal name:</strong> {e(COMPANY)}</li>
          <li><strong>Registered:</strong> {e(REGISTERED_HUMAN)}, Hong Kong</li>
          <li><strong>Brand:</strong> {e(BRAND)}</li>
          <li><strong>Base:</strong> Wan Chai, Hong Kong</li>
          <li><strong>Current catalogue:</strong> 40 molecules · 87 pack configurations</li>
          <li><strong>Use:</strong> laboratory research and formulation evaluation only</li>
        </ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Current catalogue</div>
        <ul class="aside-links">
          <li><a href="/categories/cosmetic-actives">Cosmetic &amp; anti-aging actives</a></li>
          <li><a href="/categories/repair-peptides">Repair &amp; bioregulator peptides</a></li>
          <li><a href="/categories/blend-kits">GLOW &amp; KLOW blend kits</a></li>
          <li><a href="/categories/nad-nmn">NAD+ &amp; NMN raw materials</a></li>
        </ul>
      </div>
      <div class="aside-card">
        <div class="eyebrow">Read next</div>
        <ul class="aside-links">
          <li><a href="/about">About SR Biotek</a></li>
          <li><a href="/quality">Quality &amp; documentation</a></li>
          <li><a href="/researchnotes">Research Notes</a></li>
          <li><a href="/contact">Contact &amp; quotation</a></li>
        </ul>
      </div>
      <div class="aside-card aside-cta">
        <strong>Ask a specific question.</strong>
        <p>Send the product, pack size, quantity and destination.</p>
        <a class="btn btn-primary btn-sm" href="/contact">Contact SR Biotek {icon("arrow", "arrow")}</a>
      </div>
    </aside>
  </div>
</section>

{cta_band("A clearer catalogue is the first step.", "Review the current product pages, then ask for the lot-specific documents and a written quotation.")}
'''


def article_schema():
    url = SITE + PATH
    return [
        org_node(),
        {
            "@type": "Article",
            "@id": url + "#article",
            "headline": H1,
            "description": DESC,
            "datePublished": "2026-12-07",
            "dateModified": UPDATED,
            "author": {"@type": "Organization", "name": "SR Biotek Corporate Communications", "url": SITE + "/about"},
            "publisher": {"@id": SITE + "/#organization"},
            "mainEntityOfPage": {"@id": url},
            "about": {"@id": SITE + "/#organization"},
            "isPartOf": {"@id": SITE + "/#website"},
            "image": [SITE + "/assets/img/og/home.png"],
            "inLanguage": "en",
            "keywords": "SR Biotek corporate relaunch, SR (Hongkong) Biotek Inc., Hong Kong peptide company, company restructuring, cosmetic peptides, product portfolio, quality commitment",
        },
        breadcrumb_schema([("Home", "/"), ("About", "/about"), ("Corporate relaunch", PATH)]),
        faq_schema(FAQS, url + "#faq"),
    ]
