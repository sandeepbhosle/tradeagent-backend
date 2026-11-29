# Public-sector, public-meeting, legislative, court and education live captioning: market and real prices (segment research for mSUBS)

Research date: 29 Nov 2026. Baseline checked first: `00_baseline_workbook.md` (Segments, Pricing and Landing Pages sheets). The Segments sheet rates "Public meetings / municipal / government" P0 and "Education" and "Government / courts / legislative" P1. It names decision-makers but gives no contract sizes. The Pricing sheet has no public-sector awards. It holds only StreamText ($0.27/min AI; $0.06–0.09/min human-CART streaming platform fee) and custom-quote rows for ENCO, SyncWords and 121 Captions. The Landing Pages sheet already drafts `/public-meeting-transcription` and `/government-captioning`. This file adds real procurement prices to those pages.

**Method limits (read before using any figure):**
1. Page fetching was blocked in this session. Fetches of cityclerk.lacity.org, maine.gov, mass.gov, tucsonsentinel.com and citizenportal.ai all failed with DNS errors outside the allowed network. Every figure below therefore comes from search-engine extracts of the named primary document (council reports, state price lists, university award PDFs). I did not open the PDFs myself. Status "search-extract" means: the URL is real and the figure was quoted from it, but you should open the document before putting it in a sales deck.
2. The session's web-search budget ran out after 14 searches. Several requested areas could not be researched and are listed under Gaps. They were not guessed.
3. Per-minute equivalent = hourly rate ÷ 60. No FX conversion is applied. Nothing in this file is invented. Where a number is my calculation, it is marked "calc".

---

## 1. Pricing benchmark: what do public buyers actually pay for live captioning (AI and human CART)?

### Takeaway
In US public procurement, human CART/real-time captioning clears at about **$65–$147/hour ($1.08–$2.45/min)**. Recent city awards for council meetings sit around **$102–$120/hour** with a 1-hour minimum. The clearest AI benchmark is **about $60/hour ($1.00/min)**, from a 2026 county contract for Granicus AI captions with staff review. That is about half of human CART, yet still 10–20x the published AI platform rates in the baseline (StreamText $0.27/min). There is room for mSUBS to undercut on AI and still price "human-reviewed" well below CART.

### Cited Findings

**Benchmark table** (status: search-extract unless noted; per-min = calc)

| # | Buyer | Vendor | Service | AI / Human | Unit | Price | Currency | Per-min equiv. | Date | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | City of Los Angeles (council/public meetings) | TPUSA, Inc. | As-needed live captioning | Human (real-time) | per hour, prorated to quarter-hour, **1-hour minimum** | 120 | USD | 2.00 | CAO report 7 Jul 2025 (recommendation; final award not confirmed) | [LA CAO report](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf) |
| 1a | City of Los Angeles | (same contract) | 3-year contract ceiling | Human | contract | 675,000 | USD | n/a | Jul 2025 | [LA CAO report](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf) |
| 2 | City of Los Angeles (council meetings) | prior contractor, contract C-115592 | Real-time council captioning | Human | per hour | 87 → 102 (2021 amendment) | USD | 1.45 → 1.70 | 2021 | [LA contract C-115592 amendment 2021](https://cityclerk.lacity.org/onlinecontracts/2021/C-115592_c_9-7-21.pdf) |
| 3 | City of Tucson (council) | not named in extract | CART captions for council | Human | per hour (range quoted) | 60–200 | USD | 1.00–3.33 | Jun 2023 | [Tucson Sentinel](https://www.tucsonsentinel.com/local/report/060623_tucson_council_captions/) |
| 4 | Elko County, NV (committee/board meetings) | Granicus | Live + archived **AI captions**, staff review for accuracy, 3-year deal | **AI** | 250 hrs in year 1 | 15,000/yr (≈60/hr calc) | USD | **≈1.00** | 2026 | [Citizen Portal – Elko County](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility) |
| 5 | Sauk County, WI | Granicus | Closed captioning of committee/board meetings, prepaid on historical hours | Human (older service) | per meeting-hour | 130 (≈36,400/yr for 280 hrs) | USD | 2.17 | c. 2019 (date not confirmed) | [Sauk County resolution](https://www.co.sauk.wi.us/node/87541) |
| 6 | Sonoma County, CA | Granicus | Closed captioning, up to 245 hrs/yr | Human (older) | per month | 2,541.87 (≈30,502/yr; ≈124.50/hr if all hours used, calc) | USD | ≈2.08 | c. 2017 | [Sonoma County Granicus item](https://sonoma-county.granicus.com/MetaViewer.php?view_id=2&clip_id=743&meta_id=230713) |
| 7 | Conejo Valley USD, CA (board meetings) | Swagit (Granicus) | "CaptionLive" English + Spanish closed caption, additional meeting | Human-assisted live | **per meeting** | 750 | USD | n/a (per meeting) | Quote 27 Sep 2022 | [Swagit/Granicus quote](https://www.boarddocs.com/ca/conejo/Board.nsf/files/CXEV2P7EA7D3/$file/Swagit%20-%20Granicus%20Quote%20-%209_27_2022.pdf) |
| 8 | State of Maine (statewide contract) | Automatic Sync Technologies (AST) | Remote CART | Human | per hour | 130 (no after-hours premium) | USD | 2.17 | c. 2024 bid sheet | [Maine AST CART price sheet](https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/inline-files/AST%20BP54_IT%20for%20CART%20pricing.pdf) |
| 8a | State of Maine | AST | Remote CART, Spanish/French | Human | per hour | 180 | USD | 3.00 | c. 2024 | same |
| 9 | State of Maine | a vendor on the statewide captioning/CART contract (extract does not say which price list) | CART, business vs non-business hours | Human | per hour | 139 / 144 | USD | 2.32 / 2.40 | 2021 bid | [Maine statewide captioning contract page](https://www.maine.gov/dafs/bbm/procurementservices/reports/statewide-contracts/captioning) |
| 10 | Commonwealth of Massachusetts (MCD08 statewide CART) | multiple steno CART providers | Standard CART | Human | per hour (by tier/experience) | 108–147; +65 prep fee; +10/hr remote streaming | USD | 1.80–2.45 | current list (date not confirmed) | [Mass MCD08 CART rates](https://www.mass.gov/doc/mcd08-cart-captioning-rates/download) |
| 11 | State of Minnesota | Viscardi Center | Remote real-time CART | Human | per hour | 136 | USD | 2.27 | date not confirmed | [MN Viscardi cost data](https://mn.gov/admin/assets/Cost%20Data%20Viscardi%20Center_tcm36-569458.pdf) |
| 11a | State of Minnesota | Viscardi Center | On-site CART | Human | **3-hour minimum** 526.50, then per hour | 175.50 | USD | 2.93 | same | same |
| 12 | WA State Board for Community & Technical Colleges | Verbit | Remote CART, human only | Human | per hour | ≈135 | USD | 2.25 | date not confirmed | [SBCTC vendors page](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx) |
| 12a | WA SBCTC | Verbit | AI + human remote captioning | **Hybrid** | per hour | 88.20 | USD | 1.47 | same | same |
| 12b | WA SBCTC | ACS (an AI-Media company) | Remote verbatim CART / onsite | Human | per hour | 79 / 150 | USD | 1.32 / 2.50 | same | same |
| 13 | Iowa State University | Verbit | Competitively bid captioning contract | (as stated) | per hour | 66 | USD | 1.10 | term 31 Jul 2021 – 30 Jun 2026 (now expired) | [ISU Procurement – Verbit](https://www.procurement.iastate.edu/contract/verbit) |
| 14 | University of Connecticut | Karasch Associates | Remote CART, individual class/meeting (higher for audiences/livestreams) | Human | per hour | 93 | USD | 1.55 | award 1 Jul 2023, term to 30 Jun 2026 + renewals | [UConn award](https://purchasing-procurement.media.uconn.edu/wp-content/uploads/sites/49/gravity_forms/9-29f2a33b0ee54b7f9e538e8d4dccd0a5/2023/04/Contract-Award-Karasch-Associates-Professional-Services-for-the-Deaf-and-HoH.pdf) |
| 15 | NC State University (captioning convenience contract) | AI-Media | Individual CART | Human | per hour | 65 | USD | 1.08 | c. 2025 (extract said ~500 days old) | [NCSU captioning contract](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/) |
| 15a | NC State | Automatic Sync Technologies | Remote English CART | Human | per hour | 110 | USD | 1.83 | same | same |
| 15b | NC State | 3Play Media | Live caption correction (human correcting AI live) | **Hybrid** | per minute | 0.60 | USD | 0.60 | same | same |
| 16 | Virginia Higher Education Accessibility Partners (UVA contract UVA-AGR-2203) | Verbit (extract: amendment header names cielo24 as original firm; cielo24 is now part of Verbit, so check the vendor) | Live English captioning, tiered | AI/hybrid (tier not specified) | per minute | 0.75 → 0.67 by tier | USD | 0.67–0.75 | 2022 agreement; amended Nov 2024 | [VHEAP Verbit agreement](https://vheap.org/wp-content/uploads/2022/11/Verbit-signed.pdf); [Amendment 001](https://vheap.org/wp-content/uploads/2024/11/Amendment_001-Verbit_final.pdf) |
| 17 | Georgia Tech | 3Play Media + 23 other vendors incl. Verbit | Real-time human captioning (multi-award) | Human | per-vendor ceiling | 200,000 | USD | n/a | date not confirmed | [BidBanana award listing](https://bidbanana.thebidlab.com/contract/PNnR3zHFhkwzY8vCMfa4) |
| 18 | UK Parliament (PPCS, tender GSV2051) | not confirmed in results | Live subtitling of parliamentary proceedings | not stated | 5-year contract value range | 2M–8M | GBP | n/a | notice Aug 2020; term 9 Nov 2020 – 8 Nov 2025 (re-procurement likely due; not found) | [Bidstats notice](https://bidstats.uk/tenders/2020/W32/732233988); [Tenders-UK](https://www.tenders-uk.com/04-08-2020-london-communications-parliamentary-procurement-commercial-service-7-500-000-gbp/) |
| 19 | Australia – Dept of Parliamentary Services (federal) | supplier not named in extract | "Live Captioning Services (APP)" | not stated | contract value | 5.0M | AUD | n/a | 28 Jun 2022 | [AskTender DPS awards](https://asktender.com.au/awards/buyers/department-of-parliamentary-services/) |
| 20 | UK Access to Work (DWP rate table) | STTR (palantypist/stenographer) | Speech-to-text reporter | Human | per hour | ≈120 (snippet garbled; low confidence) | GBP | ≈2.00 | table dated Mar 2025 | [CDN Access to Work rates PDF](https://creativediversitynetwork.com/wp-content/uploads/2025/03/AtW-CDN-ATW-Rates-of-Pay.pdf) |

**Bundled / platform prices public bodies pay (captioning inside a meeting platform):**
- BoxCast: G2 lists tiers from $109 to $249/month. BoxCast's own blog says plans include unlimited captioned streaming with no per-event or per-minute caption fees, and that live captions need the Advanced plan (vendor claim). — [G2 BoxCast pricing](https://www.g2.com/products/boxcast/pricing); [BoxCast ADA Title II blog](https://www.boxcast.com/blog/how-to-comply-with-ada-title-ii-captioning-requirements)
- eScribe: Clarksville, Indiana staff recommended a 26-month introductory agreement totalling **$41,279** that includes **unlimited captioning**. The town would still owe Granicus its final-year payment of **$7,448.52**. — [Citizen Portal – Clarksville](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions)
- CivicPlus (Meetings): machine, live and human captioning are each billed **per minute**. Rates are not published and appear only in the in-product ordering dialog. Transcription is free for customers who pay for captioning. — [CivicPlus help: captioning overview](https://www.civicplus.help/meetings-select/docs/closed-captioning-transcription-translation-overview); [CivicPlus help: ordering on events](https://www.civicplus.help/meetings-select/docs/use-caption-transcription-translation-services-on-events)
- CivicPlus agenda/meeting software was pitched to Leadville, CO at about **$11,000/yr**. — [Citizen Portal – Leadville](https://citizenportal.ai/articles/10210161/colorado/lake-county/leadville/city-staff-pitches-civicplus-agenda-and-meeting-software-to-streamline-packets-and-ada-publishing). In La Cañada Flintridge, CivicPlus media and closed captioning carried extra fees on top of the base contract. — [La Cañada Flintridge agenda item 13](https://lacanadaflintridge-ca.granicus.com/MetaViewer.php?view_id=4&clip_id=1640&meta_id=56220)
- Lakeville, MA used **$75 per meeting** as its baseline for human-prepared minutes when it looked at AI transcription. — [Citizen Portal – Lakeville](https://citizenportal.ai/articles/6590805/massachusetts/plymouth-county/town-of-lakeville/lakeville-panel-weighs-ai-transcription-and-meeting-management-tools-to-reduce-meeting-minute-costs)

### Inferences
- **Price anchors for an mSUBS public-sector rate card** (inference, not sourced prices):
  - Human CART ceiling: about $2.00–2.45/min.
  - AI captions in a meeting platform: about $1.00/min (Granicus/Elko).
  - Hybrid live correction: $0.60/min (3Play/NCSU) to $1.47/min (Verbit AI + human, SBCTC).
  - Tiered live AI or hybrid captioning on a higher-ed contract: $0.67–0.75/min (UVA/VHEAP Verbit).
  - mSUBS's baseline rate card has "Human-reviewed Caption QA" at $0.90/media-min and "Live human CART" at about $2/min. Both sit inside the observed public bands. An AI-only live public-meeting price well under $1/min would undercut Granicus's $60/hr AI.
- **Minimums:** 1 hour (LA, remote), 3 hours (on-site, MN) and per-meeting pricing (Swagit, $750) are the norms. An mSUBS "per meeting" bundle (e.g. up to 3 hrs) fits how councils budget.
- **Bundling is the main competitive threat.** Meeting platforms (BoxCast, eScribe) now include "unlimited captioning". The standalone opportunity is strongest for (a) human-reviewed accuracy, (b) translation or Indian languages, and (c) buyers not locked into Granicus or CivicPlus.
- **Human vs AI labels:** the Granicus Sauk and Sonoma rows and Swagit's $750 are older and likely human. Treat them as historical anchors only.

### Gaps
- Final LA award status (Council adoption) and the other LA proposers' prices were not retrievable because the LA host was blocked.
- I did not find actual GSA Schedule CART/captioning ceiling rates. Results showed GSA price-list PDFs (e.g. TCS Interpreting GS-10F-0277W, 20/20 Captioning on 47QRAA23D007C) but no visible rates. Open them on gsaadvantage.gov (SIN for language services, FSG 738/R608) to fill this.
- Supplier names for UK Parliament GSV2051 and the Australian DPS $5.0M award are not confirmed. Red Bee ran a 2018 Commons live-subtitle **test** ([Commons Hansard blog](https://commonshansard.blog.parliament.uk/2019/05/08/signs-of-change-making-parliamentlive-tv-accessible-to-a-hearing-impaired-audience/)), but I found no evidence it won the 2020 contract.
- Not researched (search budget exhausted): Canadian tenders (CanadaBuys, House of Commons, provincial legislatures), UK university/SUPC captioning frameworks, Australian university tenders, US state legislature AI captioning contracts, and Indian GeM/CPPP captioning tenders. One GeM search found nothing relevant, only a Sansad TV vehicle-hire bid.

---

## 2. Vendors and their offers to councils, legislatures, courts and universities

### Takeaway
The US public-meeting market is held by meeting-management/streaming platforms (Granicus/Swagit, CivicPlus, BoxCast, eScribe). They bundle or meter captions and are now adding AI minutes. Human CART comes from state-contract providers (AST, Karasch, Viscardi, ACS/AI-Media, Verbit, 3Play). Courts and parliaments in India are building on AI tools: TERES at the Supreme Court, Adalat.AI in Kerala courts and Sansad Bhashini in the Lok Sabha.

### Cited Findings
- **Granicus**: sells AI live and archived captions to counties with **staff review** (Elko County, 3 years, 250 hrs/yr, $15,000 in year 1, then billed on actual hours). — [Citizen Portal – Elko](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility). Earlier Granicus captioning was prepaid by meeting-hour ($130). — [Sauk County](https://www.co.sauk.wi.us/node/87541). Granicus's streaming deck says meetings can optionally be live captioned by the **Swagit remote team**. — [Granicus slide deck Q2 2024](https://granicus.com/wp-content/uploads/Slide-Deck-Streaming-Public-Meetings-With-Fewer-Resources-Q2-2024.pdf)
- **Swagit (Granicus)**: "CaptionLive" English and Spanish closed captions at $750 per additional meeting (2022 quote). — [Swagit quote](https://www.boarddocs.com/ca/conejo/Board.nsf/files/CXEV2P7EA7D3/$file/Swagit%20-%20Granicus%20Quote%20-%209_27_2022.pdf)
- **CivicPlus**: per-minute machine, live and human captioning inside CivicPlus Meetings. — [CivicPlus help](https://www.civicplus.help/meetings-select/docs/closed-captioning-transcription-translation-overview). It launched **"AI Generated Minutes" on 27 Oct 2026**: the tool drafts narrative minutes from the agenda plus transcripts or captions, and clerks finalize them. CivicPlus claims drafting time falls from hours to about 10 minutes. — [Smart Cities World](https://www.smartcitiesworld.net/news/civicplus-launches-ai-generated-meeting-minutes-tool-13339); [CivicPlus Intelligence release, 27 Oct 2026](https://www.financialcontent.com/article/gnwcq-2026-10-27-civicplus-intelligence-expands-ai-capabilities-delivering-measurable-results-for-local-governments)
- **BoxCast**: unlimited captioned streaming with no per-minute caption fee (vendor claim). Live captions are on the Advanced plan, and tiers run $109–249/month (G2). It markets directly against the ADA Title II 2027/2028 deadlines. — [BoxCast blog](https://www.boxcast.com/blog/how-to-comply-with-ada-title-ii-captioning-requirements); [G2](https://www.g2.com/products/boxcast/pricing)
- **eScribe**: livestreaming with unlimited captioning, won Clarksville IN away from Granicus after reliability failures. — [Citizen Portal – Clarksville](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions)
- **Switchboard Live**: publishes content on "what counts as compliant" captioning for civic broadcasts, which places it in the civic streaming space. — [Switchboard blog](https://switchboard.live/blog/captioning-for-civic-broadcasts-what-actually-counts-as-compliant)
- **Verbit**: on many higher-ed contracts, including Iowa State, WA SBCTC (human and AI + human tiers), VHEAP/UVA (per-minute live) and the Georgia Tech multi-award. It is sold to government through Carahsoft. — [ISU](https://www.procurement.iastate.edu/contract/verbit); [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx); [Carahsoft – Verbit](https://carahsoft.com/verbit)
- **AI-Media / ACS**: CART on NC State ($65/hr) and WA SBCTC ($79 remote, $150 onsite). Provides live captioning for **all Chamber and Committee broadcasts of NSW Parliament**. — [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/); [NSW Parliament budget estimates answers](https://files.parliament.nsw.gov.au/fileapi/ParlFiles/GetArtifact/Answers%20to%20supplementary%20questions%20-%20Hon%20Matthew%20Mason-Cox%20MLC%20-%20The%20Legislature.pdf?serverRelativeUrl=%2Flcdocs%2Fother%2F16918%2FAnswers+to+supplementary+questions+-+Hon+Matthew+Mason-Cox+MLC+-+The+Legislature.pdf)
- **3Play Media**: $0.60/min live caption correction (NCSU). One of 24 vendors on the Georgia Tech real-time captioning award. — [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/); [BidBanana](https://bidbanana.thebidlab.com/contract/PNnR3zHFhkwzY8vCMfa4)
- **Automatic Sync Technologies (AST/CaptionSync)**: on Maine's statewide contract ($130/hr remote CART) and NC State ($110/hr). — [Maine AST sheet](https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/inline-files/AST%20BP54_IT%20for%20CART%20pricing.pdf)
- **Karasch Associates** (UConn, $93/hr remote CART). **Viscardi Center** (Minnesota, $136/hr remote). **TPUSA** (LA city, $120/hr, recommended 2025). — sources in the table above.
- **Red Bee Media**: ran the UK House of Commons live-subtitle test in 2018. — [Commons Hansard blog](https://commonshansard.blog.parliament.uk/2019/05/08/signs-of-change-making-parliamentlive-tv-accessible-to-a-hearing-impaired-audience/)
- **India – TERES** (Supreme Court live transcription): first used 21 Feb 2023 in the Maharashtra political-crisis Constitution Bench. A screen faced lawyers, and transcripts were vetted by lawyers before upload. — [ThePrint](https://theprint.in/judiciary/a-huge-resource-in-a-first-sc-uses-ai-for-live-transcription-of-its-hearings/1387496); [Bar & Bench](https://www.barandbench.com/news/supreme-court-hearings-to-be-transcribed-live)
- **India – Adalat.AI**: mandated in all Kerala courts for witness depositions (Malayalam + English legal speech model). — [Bar & Bench](https://www.barandbench.com/news/kerala-high-court-mandates-all-courts-in-state-to-adopt-ai-tool-to-record-witness-depositions); [Kerala HC circular PDF](https://dpo-india.com/Resources/RTBF_in_Indian_Courts/Mandatory-Recording-Witness-Depositions-Adalat.AI.tool.pdf)
- **India – Sansad Bhashini** (MeitY Bhashini + Lok Sabha Secretariat): AI translation and transcription of parliamentary proceedings. — [DD News](https://ddnews.gov.in/en/sansad-bhashini-initiative-to-revolutionize-parliamentary-documentation-and-accessibility-through-ai-and-real-time-translations/); [IPU innovation tracker](https://www.ipu.org/innovation-tracker/story/parliament-india-embraces-linguistic-diversity)
- **UK human STTR providers** in the baseline (MyClearText, GRT Captioning, 121 Captions, Aptent) are quote-only. — baseline workbook Competitors and Pricing sheets.

### Inferences
- In the US, mSUBS would mostly compete **against bundles** or **sell through/alongside** platforms (Granicus, CivicPlus, BoxCast, eScribe). Direct per-meeting selling is most realistic to buyers dissatisfied with their platform (Clarksville pattern) or needing languages the platforms lack.
- In India the government is building, not buying, at the top: Sansad Bhashini (MeitY), and a SC/HC ecosystem around TERES and Adalat.AI. mSUBS's opening is more likely in **state assemblies, municipal corporations, district administrations, universities and government events**, or as a Bhashini-ecosystem partner. This is inference. I found no tender evidence.
- AI minutes (CivicPlus, Oct 2026) means "transcript → draft minutes" is becoming table stakes in council software. mSUBS's "downloadable transcript" needs a minutes-draft step to compete.

### Gaps
- Not researched (search budget): Cablecast, Otter/Rev positioning for councils, Verbit's government (court reporting/VITAC) offer, Legistar caption integrations, Granicus "AI minutes" products, Public-i (UK), Canadian Hansard/parliamentary captioning vendors.
- **Supreme Court TERES vendor and contract value** were not found. The May 2023 SC bid for AI transcription tools is confirmed, but the award is not. — [Bar & Bench, bid](https://www.barandbench.com/news/litigation/supreme-court-invites-bids-artificial-intelligence-solutions-transcribe-arguments-proceedings); [SCC Online](https://www.scconline.com/blog/post/2023/05/23/sc-invites-bids-for-ai-tools-to-transcribe-arguments-and-proceedings-legal-news/)
- Adalat.AI's commercial terms with the Kerala HC (fee or free) were not found. One report says it was developed under the IndiaAI Mission (single source, unverified).

---

## 3. Human CART / STTR market rates, minimums and cancellation terms (US, UK, AU, India)

### Takeaway
US human CART in public contracts runs **$65–$147/hr remote** and **$150–$176/hr on-site**. Remote bookings have **1-hour minimums**, and on-site bookings up to **3 hours**. Prep fees (~$65) and foreign-language premiums (+$50/hr) apply. UK STTR is roughly **£120/hr** (low-confidence source), and cancellation runs to 100% of the fee inside about 5–7 days.

### Cited Findings
- US remote CART on public contracts: Maine AST $130/hr ($180 for Spanish/French); Maine 2021 vendor $139 business-hours / $144 after-hours; Massachusetts MCD08 $108–147/hr + $65 prep + $10/hr remote streaming; Minnesota Viscardi $136/hr remote. — [Maine AST](https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/inline-files/AST%20BP54_IT%20for%20CART%20pricing.pdf); [Mass MCD08](https://www.mass.gov/doc/mcd08-cart-captioning-rates/download); [MN Viscardi](https://mn.gov/admin/assets/Cost%20Data%20Viscardi%20Center_tcm36-569458.pdf)
- US on-site CART: Minnesota Viscardi has a **3-hour minimum ($526.50)**, then $175.50/hr. ACS on-site is $150/hr (WA SBCTC). — [MN Viscardi](https://mn.gov/admin/assets/Cost%20Data%20Viscardi%20Center_tcm36-569458.pdf); [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx)
- US higher-ed CART: $65 (AI-Media/NCSU), $66 (Verbit/ISU), $79 (ACS/SBCTC), $93 (Karasch/UConn), $110 (AST/NCSU), $135 (Verbit human/SBCTC). — sources in section 1 table.
- Municipal: LA $120/hr with a 1-hour minimum, prorated to the quarter-hour (2025). Tucson quoted $60–200/hr. — [LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf); [Tucson Sentinel](https://www.tucsonsentinel.com/local/report/060623_tucson_council_captions/)
- North Carolina DHHS ran RFA #30-DSDHH-95121-25 for CART captioning services; award prices were not seen. — [NCDHHS RFA](https://www.ncdhhs.gov/rfa-cart-captioning-services/open)
- UK STTR: the Access to Work rate table lists about £120/hr for a palantypist/stenographer STTR (garbled snippet, treat with caution). — [CDN AtW rates](https://creativediversitynetwork.com/wp-content/uploads/2025/03/AtW-CDN-ATW-Rates-of-Pay.pdf). A university STTR job ad offers about £35/hr (worker pay, not buyer price). — [Halo Staffing](https://www.halostaffing.co.uk/transcriber-speech-to-text-reporter-sttr-university-of-salford/page/4/)
- UK minimums: one remote STTR provider's guide (2019) states a **one-hour minimum** for remote bookings and a higher face-to-face minimum fee. — [Clarion UK guide](https://clarion-uk.com/wp-content/uploads/2019/06/A-complete-guide-to-remote-speech-to-text-reporting-1.pdf)
- UK cancellation (Complete Communication / The Inclusivity Group, covers STTR): ≤7 days before = **100%**; 8–14 days = **50%**; ≥15 days = £30 admin fee. — [Inclusivity Group T&Cs](https://theinclusivitygroup.co.uk/terms-and-conditions-complete-communication/)
- UK professional body: AVSTTR (2012) follows the NRCPD criteria: half fee if cancelled within 5–10 working days, full fee within 0–5 working days. — [AVSTTR Standards of Service 2012](https://avsttr.org.uk/wp-content/themes/avsttr/forms/Standards-of-Service-August-2012.doc)

### Inferences
- The cost a buyer avoids by moving to AI is about $100–150 per meeting-hour, plus minimums and late-cancel penalties. For a council with 280 meeting-hours a year (Sauk County figure), that is about $28k–42k/yr of human CART versus about $15k for Granicus AI (Elko). This is the ROI story mSUBS can tell.
- Selling points against CART: no minimum booking, no cancellation penalty, and the ability to start the stream on its own.

### Gaps
- No verified **Australian** or **Indian** human live-captioner hourly rates were found. India has very few stenographic CART providers, and I found no published rate cards. Not researched for lack of search budget.
- No 2025–26 AU or US private-market CART rate cards beyond public contracts. Remote CART at "$75–185/hr" appeared in one search summary without a clear source attribution, so it is excluded as unverified.

---

## 4. Courts and legislatures using AI transcription (India, US, UK, AU)

### Takeaway
India's Supreme Court, Kerala's courts and the Lok Sabha have all put AI transcription into production between 2023 and 2025. None of the awards I found has public pricing. This validates Indian-language legal and parliamentary ASR, but these flagship buyers are served by TERES, Adalat.AI and MeitY's Bhashini.

### Cited Findings
- **Supreme Court of India**: invited bids in May 2023 for AI tools to transcribe arguments, starting with Constitution Bench matters and possibly extending to all matters. — [Bar & Bench](https://www.barandbench.com/news/litigation/supreme-court-invites-bids-artificial-intelligence-solutions-transcribe-arguments-proceedings); [SC notice PDF 23 May 2023](https://main.sci.nic.in/pdf/TN/23052023_062513.pdf). Live AI transcription (TERES) began 21 Feb 2023 in the Maharashtra political-crisis bench, and transcripts were vetted by lawyers before upload. — [ThePrint](https://theprint.in/judiciary/a-huge-resource-in-a-first-sc-uses-ai-for-live-transcription-of-its-hearings/1387496). A Feb 2026 PIB document says the system is being extended gradually to regular hearing days. — [PIB doc Feb 2026](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026211785401.pdf)
- **Kerala High Court**: circular dated **25 Sep 2025** mandates Adalat.AI speech-to-text for witness depositions in all courts from **1 Nov 2025**. It followed a pilot from **1 Feb 2025** in four Ernakulam trial courts. Fallback tools must be approved by the HC Directorate of IT. — [Bar & Bench](https://www.barandbench.com/news/kerala-high-court-mandates-all-courts-in-state-to-adopt-ai-tool-to-record-witness-depositions); [Onmanorama](https://www.onmanorama.com/news/kerala/2025/10/01/adalat-ai-kerala-high-court.html); [HC circular](https://dpo-india.com/Resources/RTBF_in_Indian_Courts/Mandatory-Recording-Witness-Depositions-Adalat.AI.tool.pdf)
- **Lok Sabha**: MoU with MeitY for **Sansad Bhashini** (AI translation, transcription, data access). In July 2025 an AI verbatim-transcription tool was announced to run **in parallel with** human verbatim reporters; coverage reports say **12 languages**. A separate claim of interpretation across all 22 scheduled languages is unverified and conflicts with this. — [WebIndia123 Jul 2025](https://news.webindia123.com/news/Articles/India/20250714/4338283.html); [NFA Post](https://thenfapost.com/lok-sabha-secretariat-meity-sign-moy-to-launch-sansad-bhashini-for-ai-powered-multilingual-proceeding-support-platform/); [IPU](https://www.ipu.org/innovation-tracker/story/parliament-india-embraces-linguistic-diversity)
- **Sansad TV**: an MIB advisory (Oct 2026) on "Courtesy: Sansad TV" credits. No captioning tender was found; the only GeM bid seen was for vehicle hire (GEM/2025/B/6201115). — [exchange4media](https://www.exchange4media.com/media-tv-news/mib-asks-private-tv-channels-to-prominently-credit-sansad-tv-for-parliamentary-footage-158975.html); [Sansad TV notice](https://sansadtv.nic.in/wp-content/uploads/2025/05/Indicative-advertisment.pdf)
- **UK Parliament**: live subtitling contract GSV2051, £2M–8M, 5 years to 8 Nov 2025. — [Bidstats](https://bidstats.uk/tenders/2020/W32/732233988)
- **Australia**: federal DPS "Live Captioning Services (APP)" A$5.0M (28 Jun 2022). NSW Parliament uses AI-Media for all chamber and committee broadcasts. — [AskTender](https://asktender.com.au/awards/buyers/department-of-parliamentary-services/); [NSW answers](https://files.parliament.nsw.gov.au/fileapi/ParlFiles/GetArtifact/Answers%20to%20supplementary%20questions%20-%20Hon%20Matthew%20Mason-Cox%20MLC%20-%20The%20Legislature.pdf?serverRelativeUrl=%2Flcdocs%2Fother%2F16918%2FAnswers+to+supplementary+questions+-+Hon+Matthew+Mason-Cox+MLC+-+The+Legislature.pdf)

### Inferences
- The Indian pattern is **AI-first with human vetting**: lawyers vet SC transcripts, and Lok Sabha AI runs in parallel with reporters. This matches mSUBS's hybrid Enterprise edition and supports leading with "AI + human review" for legislative and court buyers.
- Parliamentary captioning contracts in mature markets are multi-million and multi-year (UK £2–8M/5 yrs; AU A$5M). These are enterprise tenders where mSUBS would need a local partner.

### Gaps
- Not found: Kerala Legislative Assembly or other state assemblies' AI transcription; Rajya Sabha specifics; Indian High Court tenders with values; US state legislature AI captioning contracts. The search budget ran out before these could be searched.

---

## 5. Education: university live captioning procurement and pricing

### Takeaway
US universities buy through **multi-vendor convenience contracts** (NC State, WA SBCTC, Georgia Tech with 24 vendors at a $200K ceiling each, Iowa State, UConn, the VHEAP consortium). Prices run $65–135/hr for CART and $0.60–0.75/min for live AI/hybrid captioning. Disability services buy per accommodation, and IT/accessibility offices hold the contract.

### Cited Findings
- NC State "captioning convenience contract": AI-Media CART $65/hr, AST remote CART $110/hr, 3Play live caption correction $0.60/min. — [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/)
- WA community colleges (SBCTC) negotiated contracts with several vendors for live CART and video captioning: Verbit $135/hr human, $88.20/hr AI + human; ACS $79 remote, $150 onsite. — [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx)
- VHEAP (Virginia higher-ed accessibility partners) contract UVA-AGR-2203: live English captioning $0.75–0.67/min, tiered (amended 2024). — [Agreement](https://vheap.org/wp-content/uploads/2022/11/Verbit-signed.pdf); [Amendment](https://vheap.org/wp-content/uploads/2024/11/Amendment_001-Verbit_final.pdf)
- Iowa State: Verbit, $66/hr, term ended 30 Jun 2026, so it is due for re-bid or renewal. — [ISU](https://www.procurement.iastate.edu/contract/verbit)
- UConn: Karasch $93/hr remote CART, term ended 30 Jun 2026 with renewal options. — [UConn award](https://purchasing-procurement.media.uconn.edu/wp-content/uploads/sites/49/gravity_forms/9-29f2a33b0ee54b7f9e538e8d4dccd0a5/2023/04/Contract-Award-Karasch-Associates-Professional-Services-for-the-Deaf-and-HoH.pdf)
- Georgia Tech: real-time human captioning awarded to 3Play plus 23 vendors including Verbit, $200K per vendor. — [BidBanana](https://bidbanana.thebidlab.com/contract/PNnR3zHFhkwzY8vCMfa4)
- A shared public spreadsheet lists closed-captioning service vendors (contents not reviewed). — [Google Sheet](https://docs.google.com/spreadsheets/d/1ThGE57SU-HPoWbO5cNCHM4C-B0hsr3kLd0DaWdg3gGA/edit)

### Inferences
- Several 2021–2026 university contracts expired on 30 Jun 2026 (ISU, UConn), and the ADA Title II deadline is now Apr 2027 or Apr 2028. 2026–27 is therefore a re-procurement window. Multi-award convenience contracts are relatively easy to join as one more vendor (Georgia Tech had 24).
- For Indian universities the decision unit is likely the Equal Opportunity Cell / disability cell plus IQAC or IT. This is unverified inference, as no Indian university procurement was found.

### Gaps
- UK (Jisc/SUPC frameworks, university STTR tenders), Australian universities and Indian universities (UGC accessibility guidelines, GeM purchases) were not researched because the search budget ran out.

---

## 6. Laws and mandates creating buying pressure, with dates

### Takeaway
The strongest dated driver is the **US ADA Title II web rule**. DOJ moved its compliance dates by one year, to **26 Apr 2027** (public entities serving 50,000 or more) and **26 Apr 2028** (smaller entities). The technical standard is still WCAG 2.1 AA, which includes live captions. In India, MIB's OTT accessibility guidelines (6 Feb 2026) **exempt live content**, so Indian live-captioning pressure comes from RPwD-Act-based public-body obligations and courts and legislatures modernising, not from a live-caption mandate.

### Cited Findings
- **ADA Title II (US)**: the 2024 DOJ rule set WCAG 2.1 AA for state and local government web content and mobile apps. A DOJ **interim final rule of 20 Apr 2026** extended compliance to **26 Apr 2027** (≥50k population) and **26 Apr 2028** (smaller entities and special districts), with the substance unchanged. Comments were accepted to about 22 Jun 2026. — [DOJ IFR PDF (ada.gov)](https://www.ada.gov/assets/pdfs/2026-ifr.pdf); [Jackson Lewis](https://www.jacksonlewis.com/insights/doj-extends-public-entities-compliance-deadline-ada-related-website-accessibility-hhss-may-2026-deadline-still-looms); [Accessible.org](https://accessible.org/news/doj-extends-ada-title-ii-web-compliance-deadline/). The original first deadline was **24 Apr 2026**; one law-firm piece says 22 Apr, likely a typo. — [Consumer Fin. Services Law Monitor](https://www.consumerfinancialserviceslawmonitor.com/2026/04/doj-extends-title-ii-ada-web-accessibility-rule-compliance-deadlines-for-state-and-local-governments/)
- **HHS Section 504 web rule (US)**: a separate **May 2026** deadline for HHS-funded entities, which HHS had not extended according to Jackson Lewis. This affects public hospitals and some universities. — [Jackson Lewis](https://www.jacksonlewis.com/insights/doj-extends-public-entities-compliance-deadline-ada-related-website-accessibility-hhss-may-2026-deadline-still-looms)
- Vendors are already marketing on these dates (BoxCast: "ADA Title II captioning for public meetings: what to do before the 2027 and 2028 deadlines"). — [BoxCast](https://www.boxcast.com/blog/how-to-comply-with-ada-title-ii-captioning-requirements)
- **WCAG 2.1 AA includes Success Criterion 1.2.4 Captions (Live)** (background knowledge, standard text). — [W3C Understanding SC 1.2.4](https://www.w3.org/WAI/WCAG21/Understanding/captions-live.html)
- **India – MIB OTT accessibility guidelines**: draft 7 Oct 2025; final issued **6 Feb 2026** under the RPwD Act 2016. They require at least one hearing-accessibility feature (e.g. CC) and one visual-accessibility feature on new content, with a **36-month implementation period**. **Live and deferred-live content, audio-only media and short-form content are exempt.** These guidelines extend the TV accessibility standards of 2019. — [MIB final guidelines PDF](https://mib.gov.in/sites/default/files/2026-02/finalized-accessibility-guidelines-for-ott-platforms_0.pdf); [MIB draft](https://mib.gov.in/sites/default/files/2025-10/draft-guidelines-2.pdf); [Indian Broadcasting World](https://www.indianbroadcastingworld.com/govts-ott-accessibility-guidelines/); [Fox Mandal](https://foxmandal.in/news/accessibility-guidelines-issued-to-ott-platforms/). The 30% in 12 months / 100% in 24 months figures come from the **draft** and may not survive in the final text.
- **Rights of Persons with Disabilities Act 2016 (India)**: the MIB OTT guidelines were issued under it. — [MIB final PDF](https://mib.gov.in/sites/default/files/2026-02/finalized-accessibility-guidelines-for-ott-platforms_0.pdf). (Background, not re-verified this session: s.42 of the Act requires the government to take measures so audio-visual media content is accessible, including captioning — [India Code, RPwD Act](https://www.indiacode.nic.in/handle/123456789/2155).)
- **European Accessibility Act**: applies from **28 Jun 2025** under Directive (EU) 2019/882 (background knowledge, not re-verified this session). It covers private-sector products and services such as audiovisual media services, e-commerce and banking, not public meetings directly. — [EUR-Lex 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj)
- **UK PSBAR 2018** (Public Sector Bodies (Websites and Mobile Applications) Accessibility Regulations): requires WCAG AA for public-sector websites. As I understand it, **live time-based media is exempt** (background knowledge, not re-verified). — [legislation.gov.uk SI 2018/952](https://www.legislation.gov.uk/uksi/2018/952/contents)

### Inferences
- In the US, buying pressure peaks **Q1 2027** for large cities, counties and state universities, and **Q1 2028** for small towns and special districts. Budgets for FY2027 (often starting 1 Jul 2026) are being set now. mSUBS's US pitch should be "compliant before 26 Apr 2027".
- In the UK, PSBAR probably does not force live captions (live exemption, to verify). UK pressure comes more from the Equality Act duty to make reasonable adjustments and from individual requests (Access to Work, DSA).
- In India there is **no hard dated live-captioning mandate** for public meetings. Selling arguments will be the RPwD Act, transparency and multilingual access (Sansad Bhashini sets the example), plus records and minutes efficiency.

### Gaps
- Not verified this session: the PSBAR live-media exemption text, EAA scope for public-sector broadcast, the RPwD Act section text, India's 2019 TV accessibility standards details, Canada's ACA/ADA rules, and Australia's DDA requirements. These were searched only partly or not at all because the budget ran out.

---

## 7. Decision-makers, procurement routes, contract sizes and pain points buyers state

### Takeaway
Contract sizes cluster at **$15k–$45k/yr** for a US county or town (AI or human captioning), **$675k over 3 years** for a big city (LA), **$200k ceilings** per vendor on university multi-awards, and **£2–8M / A$5M** for national parliaments. The pain points buyers state are platform reliability, cost per hour and minimums, accuracy needing staff review, and the clerk effort to turn transcripts into minutes.

### Cited Findings
- Contract sizes:
  - Elko County: $15k/yr for 250 hrs AI. — [Elko](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility)
  - Sauk County: $36.4k/yr for 280 hrs. — [Sauk](https://www.co.sauk.wi.us/node/87541)
  - Sonoma County: ~$30.5k/yr (calc). — [Sonoma](https://sonoma-county.granicus.com/MetaViewer.php?view_id=2&clip_id=743&meta_id=230713)
  - Clarksville: eScribe $41,279 over 26 months. — [Clarksville](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions)
  - LA: $675k over 3 years. — [LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf)
  - Georgia Tech: $200k per vendor. — [BidBanana](https://bidbanana.thebidlab.com/contract/PNnR3zHFhkwzY8vCMfa4)
  - UK Parliament: £2–8M. — [Bidstats](https://bidstats.uk/tenders/2020/W32/732233988)
  - AU DPS: A$5.0M. — [AskTender](https://asktender.com.au/awards/buyers/department-of-parliamentary-services/)
- Procurement routes:
  - City council report and recommendation after an evaluation committee (LA: the evaluation committee plus the IT agency recommended TPUSA). — [LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf)
  - County board approval of a vendor contract (Elko, Sauk).
  - Statewide master contracts that agencies buy from (Maine statewide captioning/CART, Massachusetts MCD08). — [Maine](https://www.maine.gov/dafs/bbm/procurementservices/reports/statewide-contracts/captioning); [Mass](https://www.mass.gov/doc/mcd08-cart-captioning-rates/download)
  - State-agency RFA (NCDHHS). — [NCDHHS](https://www.ncdhhs.gov/rfa-cart-captioning-services/open)
  - University convenience or multi-award contracts and consortia (VHEAP).
  - GSA Schedule / Carahsoft for federal. — [Carahsoft Verbit](https://carahsoft.com/verbit)
  - UK Find a Tender / PPCS. — [Find a Tender PDF](https://www.find-tender.service.gov.uk/Notice/024715-2022/PDF)
  - AusTender (all Commonwealth contracts ≥A$10k are published). — [Helm DPS](https://helmtender.com.au/buyers/department-of-parliamentary-services)
  - India: HC administrative orders (Kerala Directorate of IT) and MoUs (Lok Sabha–MeitY), not open tenders.
- Decision-makers seen in sources: city clerk and IT/ITA (LA); county commissioners with staff reviewing captions (Elko); town staff and council (Clarksville, Lakeville minutes subcommittee); university procurement plus accessibility/disability offices (NCSU digital accessibility, SBCTC accessibility); HC Directorate of IT and eCourts (Kerala); Lok Sabha Secretariat with MeitY. The baseline Segments sheet adds communications officers, legislative secretaries and court administrators.
- **Pain points buyers state:**
  - **Reliability**: Clarksville staff cited recurring Granicus livestream failures and recommended eScribe "citing reliability and captions". — [Clarksville](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions)
  - **Lock-in cost**: Clarksville still owed Granicus $7,448.52 for the final year. — same
  - **Accuracy needs human checking**: Elko staff review AI captions. — [Elko](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility). SC transcripts are vetted by lawyers. — [ThePrint](https://theprint.in/judiciary/a-huge-resource-in-a-first-sc-uses-ai-for-live-transcription-of-its-hearings/1387496)
  - **Transcripts are not minutes**: Lakeville's subcommittee noted a human still has to convert a transcript into official minutes; its baseline is $75 per meeting. — [Lakeville](https://citizenportal.ai/articles/6590805/massachusetts/plymouth-county/town-of-lakeville/lakeville-panel-weighs-ai-transcription-and-meeting-management-tools-to-reduce-meeting-minute-costs)
  - **Captioning is an add-on fee on top of platform contracts**: La Cañada Flintridge (CivicPlus); St. Augustine coverage noted captioning streaming video "is not free". — [LCF](https://lacanadaflintridge-ca.granicus.com/MetaViewer.php?view_id=4&clip_id=1640&meta_id=56220); [Swagit/Historic City News](https://swagit.com/historic-city-news-st-augustine-fl/)
  - **Rising human rates**: LA's council captioning rate went from $87 to $102 in 2021, then to $120/hr in 2025. — LA contract sources above.
  - **What counts as compliant**: civic broadcasters are unsure whether auto-captions satisfy the rules. — [Switchboard Live](https://switchboard.live/blog/captioning-for-civic-broadcasts-what-actually-counts-as-compliant)

### Inferences
- mSUBS public-meeting offer, mapped to the stated pains (inference):
  - flat per-meeting or annual hour block priced under Granicus AI's ~$60/hr
  - no minimum or cancellation penalty
  - live correction / review hold (mSUBS staging already has live editing)
  - transcript → draft minutes export
  - QR/browser Live Text, so no dependence on the streaming platform
- A plausible US entry price card (inference, to validate): AI live text/captions at about $0.40–0.60/min ($24–36/hr); human-reviewed live at about $1.00–1.25/min; human CART passed through by quote at about $2/min.

### Gaps
- Stated RFP pain points come from staff reports, not full RFP texts. Requirement lists (e.g. ≥98–99% accuracy clauses, latency, FCC-quality language, data residency) could not be extracted because fetching was blocked.
- Indian buyer pain points and procurement routes (GeM category for "transcription services", CPPP tenders for assemblies) were not verified.
- **To complete this file:** allow the hosts cityclerk.lacity.org, maine.gov, mass.gov, mn.gov and citizenportal.ai, raise the search budget, then research GSA rates, Canada, the UK Public-i/universities, AU universities, GeM/CPPP and US state legislatures.
