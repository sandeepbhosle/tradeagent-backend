# Broadcast and enterprise live-captioning competitors of mSUBS (Phase 2: verify, correct, extend)

Date checked for every item below: 29-Nov-2026 unless a different date is stated.

Method and limits (read first):
- Vendor websites could NOT be opened directly in this session. Direct page loads of www.ai-media.tv, www.enco.com and announcements.asx.com.au were refused by the session's network ("host not allowed"). Every finding comes from web-search excerpts of vendor pages, vendor PDFs, press releases, trade press and public procurement files. "Verified (vendor page)" below means the claim appeared on a vendor-owned URL in a search excerpt. It does NOT mean the full page or the technical documentation was read. "Advertised (press)" means a press release or trade article only. "Not publicly verified" means nothing was found.
- Verbatim quotes are limited to short phrases that appeared in search excerpts. The homepage headlines in the baseline workbook (e.g. ENCO "Accurate. Secure. Proven") could not be re-checked live.
- No accounts, trials, uploads or quote requests were made.
- Currency: USD unless stated. AI-Media reports in AUD (ASX). Its FY26 figures are shown as "$" in the sources and are assumed to be A$. Confirm before quoting.

---

## 1. Corrections to the Phase 1 baseline (brand, ownership, double counting)

### Takeaway
Four baseline rows need changes. Captionmax belongs to 3Play Media, not Verbit. Screen Subtitling Systems is part of BroadStream, and BroadStream was bought in Sep-2026 by Planetcast, an Indian company. AppTek's broadcast product is OmniCaption 300; no product called "Omniscribe" was found. Verbit's roll-up covers five captioning and transcription brands. Red Bee is still shown as Ericsson-owned; no sale was found.

### Cited Findings
- **Verbit roll-up (count once as "Verbit"):** VITAC was acquired in May 2021. One report gives a price of US$50M — [TV Technology](https://www.tvtechnology.com/news/verbit-acquires-vitac-captioning-provider); [VentureBeat](https://venturebeat.com/business/verbit-acquires-transcription-service-provider-vitac/). Automatic Sync Technologies (AST, which owns the CaptionSync brand) was announced on 14-Dec-2021 — [PRWeb](https://www.prweb.com/releases/Verbit_Announces_Acquisition_of_Automatic_Sync_Technologies/prweb18307226.htm). Take Note (UK market-research transcription) followed in Mar-2022 — [TechCrunch](https://techcrunch.com/2022/03/03/verbit-acquires-take-note-to-further-its-global-expansion-efforts/). U.S. Captioning Company, a closed-captioning provider for national TV networks, followed in May-2022 — [PR Newswire](https://prnewswire.com/news-releases/verbit-acquires-us-captioning-company-an-industry-leading-closed-captioning-provider-for-national-tv-networks-301545412.html). Take 1, a European media services firm, was also acquired — [MultiLingual](https://multilingual.com/verbit-acquires-media-services-provider-take-1/).
- AST/CaptionSync is described as a GSA-schedule captioning provider (Carahsoft listing) — [Carahsoft](https://carahsoft.com/verbit).
- **Captionmax is NOT Verbit.** 3Play Media acquired Captionmax, including National Captioning Canada, in Feb-2022 — [Business Wire](https://businesswire.com/news/home/20220215005456/en/3Play-Media-Acquires-Captionmax); [3Play blog](https://www.3playmedia.com/blog/3play-media-welcomes-captionmax-ncc). The baseline row "CaptionMax: candidate" should be merged into 3Play Media.
- **Screen Subtitling Systems → BroadStream → Planetcast.** BroadStream bought Screen Subtitling Systems (UK, maker of the Polistream encoder) in 2018. VoCaption was described as its "first new product launch since the acquisition of Screen Subtitling Systems" — [IBC](https://www.ibc.org/create-and-produce/ai-enables-automated-captioning-and-subtitling-solution-from-broadstream/5939.article). Planetcast acquired BroadStream on 11-Sep-2026; terms were undisclosed. BroadStream became the base of Planetcast's new Products Division, led by BroadStream CEO David Bowes — [Advanced Television](https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/); [Dealroom](https://dealroom.co/news/150248-planetcast-buys-broadstream-to-launch-new-products-division/).
- **Red Bee Media = the "Ericsson-era" vendor.** Ericsson bought Red Bee in 2014 — [SVG](https://www.sportsvideo.org/2014/05/13/ericsson-completes-acquisition-of-red-bee-media/). In 2017 it renamed Ericsson Broadcast and Media Services as Red Bee Media, a separate legal entity. In 2018 Ericsson sold 51% of Media Solutions to One Equity Partners but kept Red Bee — [Ericsson press release](https://www.ericsson.com/en/press-releases/2018/1/ericsson-concludes-strategic-review-of-media-solutions-and-red-bee-media); [SVG](https://www.sportsvideo.org/2018/01/31/ericsson-sells-off-majority-stake-in-media-solutions-business-will-retain-red-bee-media/).
- **AppTek:** the broadcast live product is the OmniCaption 300 appliance. No product called "Omniscribe" was found — [AppTek](https://www.apptek.ai/solutions/live-closed-captioning-appliance); [PR Newswire](https://prnewswire.com/news-releases/apptek-launches-new-state-of-the-art-broadcast-ready-live-automatic-captioning-appliance-301549491.html).
- **ENCO's encoder** is marketed as "DoCaption EN848", a 1RU SDI encoder — [TV Technology](https://www.tvtechnology.com/equipment/enco-to-introduce-docaption-en848-closed-caption-encoder-at-nab-show-ny); [ENCO datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf).
- **Shared ASR engine:** Speechmatics is the speech engine behind Red Bee's live automatic subtitling — [Broadcast](https://www.broadcastnow.co.uk/tech/red-bee-media-creates-live-automatic-subtitling-system/5132784.article). It also powers NCI's CaptionSentry — [Speechmatics case study](https://speechmatics.com/product/case-studies/nci) — and Screen Systems' live captioning — [Speechmatics](https://www.speechmatics.com/news/screen-systems-achieves-long-held-ambition-live-automatic-captioning-speechmatics-technology/).

### Inferences
- Planetcast (India) now owns a broadcast caption encoder (Polistream), an AI live-caption product (VoCaption) and a playout system (OASYS). For Indian broadcasters this is the most direct "broadcast-grade" competitor to mSUBS. Phase 1 did not list it.
- Several "competitors" are service wrappers around the same third-party ASR, mainly Speechmatics. Their advantage is workflow, broadcast plumbing and human backup, not the speech model. mSUBS's own Telugu and mixed-language models are a real difference on accuracy, but only if mSUBS can also deliver into broadcast plumbing.

### Gaps
- Red Bee's ownership after 2018 could not be confirmed. No 2025–26 sale was found.
- Whether Planetcast will keep VoCaption and Polistream as named products is not yet stated.

---

## 2. Per-company records

### 2.1 AI-Media (ASX: AIM). Products: LEXI suite, iCap, Alta, encoders (EEG heritage)

**Products and features**

| Feature | Status | Evidence |
|---|---|---|
| Live AI captions (LEXI Text) | Verified (vendor page) | [ai-media.tv broadcast](https://ai-media.tv/industry/broadcast/) |
| Speaker ID; AI caption placement to avoid on-screen graphics (LEXI 3.0) | Advertised (press) | [TV Technology](https://www.tvtechnology.com/news/ai-media-unveils-lexi-30-automatic-captioning-solution) |
| Live translation: Alta up to 6 languages per channel when configured in iCap | Verified (vendor page) | [Alta page](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta) |
| Live translation: LEXI language count | Conflicting | Brochures say "over 50" or "over 30" languages — [brochure](https://landing.ai-media.tv/hubfs/Ai-Media/NEW-AI-Media-Brochure-US_Digital_Spreads%20(1).pdf?hsLang=en); [AAP](https://www.aap.com.au/aapreleases/globenewswire8831119/) |
| Voice translation (LEXI Voice); LEXI Voice Encoder outputs up to 5 voice languages | Verified (vendor page) and press | [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/); [SVG NAB 2026](https://www.sportsvideo.org/2026/04/15/nab-2026-ai-media-launches-lexi-text-encoder-and-lexi-voice-encoder/) |
| CEA-708 (US) and OP-47/DVB Teletext (UK/AU/EU) on Alta | Verified (vendor page) | [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta) |
| CEA-608/708 from newsroom teleprompter text (LEXI Encoder UHD592) | Verified (vendor page) | [caption delivery](https://www.ai-media.tv/our-products/caption-delivery) |
| SDI encoders; IP transport (MPEG-TS, SMPTE 2110, SRT, CDI) on Alta | Verified (vendor page) | [SDI](https://www.ai-media.tv/our-products/caption-delivery/sdi-input); [IP encoders](https://www.ai-media.tv/our-products/caption-delivery/ip-caption-encoders) |
| RTMP | Verified that Alta does NOT support it; RTMP is in Falcon | [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta) |
| File outputs scc, srt, vtt, ttml, dfxp, stl, docx | Verified (vendor brochure) | [brochure](https://landing.ai-media.tv/hubfs/Ai-Media/NEW-AI-Media-Brochure-US_Digital_Spreads%20(1).pdf?hsLang=en) |
| Human captioning ("dedicated human services"; "Premium Recorded" captioner-fulfilled) | Verified (vendor page) | [ai-media.tv/captioning](https://www.ai-media.tv/captioning); [LEXI Recorded](https://ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-recorded/) |
| QR / browser audience view | Not publicly verified | The baseline also left this unconfirmed |
| NER / quality method: "LEXI Text Lab", claimed >98.9% accuracy; 98.7% average for LEXI 3.0 | Advertised (vendor claim) | [LEXI ASR page](https://www.ai-media.tv/lexi-asr/); [Streaming Media](https://www.streamingmedia.com/Articles/Editorial/Spotlights/Discover-LEXI-3.0-The-Future-of-Automatic-Captioning-159037.aspx) |

**Short claims (verbatim, from excerpts)**
- "Avoid captioning management headaches with AI-Media's dedicated human services." — https://www.ai-media.tv/captioning
- "Up to 6 languages can be supported on one Alta channel" — https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta
- LEXI Voice "priced at just $30 USD/ hr per language with an active LEXI subscription" — https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/

**Pricing**
- LEXI Recorded (VOD AI captions) costs "from $0.20USD per minute", about US$12 per hour — [LEXI Recorded](https://ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-recorded/).
- LEXI Voice (live AI voice translation) costs US$30 per hour per language, on top of an active LEXI subscription — [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/).
- LEXI Text (live AI captions) per-hour price: not publicly disclosed. No figure was found.
- LEXI Text Encoder and LEXI Voice Encoder (launched NAB 2026) are sold as "Hardware-as-a-Subscription". A NAB-only promotion gave 3 months free. No list price was found — [GlobeNewswire](https://www.globenewswire.com/de/news-release/2026/04/14/3273612/0/en/AI-Media-Unveils-LEXI-Text-Encoder-and-LEXI-Voice-Encoder-in-Major-Product-Milestone-at-NAB-2026.html).
- FY26 (year to 30-Jun-2026, assumed A$): ARR A$36.0M, up 50%. Total revenue A$60.2M, down 7%. SaaS revenue A$34.1M, up 42%. Technology revenue A$44.8M. Legacy (human) services A$15.4M, down 35% from A$23.8M. ARR gross margin 85%; group gross margin 73% — [LetsDataScience summary](https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61); [ASX FY26 release](https://announcements.asx.com.au/asxpdf/20260827/pdf/0738wzz4272v91.pdf), which could not be opened directly.
- LEXI's share of minutes on the iCap network was 68.5% in June 2026, up from 11% in 1H21. "8,000+ installed encoders". 1,143 encoders sold in FY25 vs 843 in FY24. AMER Broadcast produced 55% of FY26 revenue. All top-20 customers were retained for a fifth year. The company is in 46 countries — [investorpa FY26 presentation](https://investorpa.com/announcement/333519/) (via search summary).
- 1H FY26: LEXI delivered 54.0M minutes — [ASX 1H26](https://announcements.asx.com.au/asxpdf/20260226/pdf/06wrz8vty6dl1c.pdf) (via search summary).
- Revenue per hour or ARPU: not disclosed in the excerpts found. Gap.

**Customer acquisition**
- Trade shows: NAB 2025 (LEXI Voice launch), NAB 2026 (encoders), IBC2026, ISE 2026 for AV, BroadcastAsia — [SVG](https://www.sportsvideo.org/2026/09/08/ibc-2026-ai-media-to-showcase-multilingual-ai-captioning-and-translation-platform/); [AAP ISE](https://www.aap.com.au/aapreleases/globenewswire9645089/); [AI-Media BroadcastAsia](https://ai-media.tv/knowledge-hub/insights/1200-2).
- OEM/partners: PlayBox Neo bundles ALTA 2110 and LEXI Text — [TV Technology](https://www.tvtechnology.com/news/playbox-neo-partners-with-ai-media-on-captioning-and-voice-translation). AVE is a rental partner in Australia — [IBC](https://ibc.org/people-purpose/news/ai-media-taps-ave-as-rental-partner-in-australia/22842). Lightning International for FAST — [IBC](https://www.ibc.org/ott-streaming/news/ai-media-ties-with-lightning-international-on-fast/21913).
- Main channel: the installed-encoder base. Encoders put LEXI "directly inside customer infrastructure", then LEXI minutes flow through iCap (from the FY26 presentation summary above).

**Segments and named customers:** broadcast (AMER Broadcast is the largest segment), government, enterprise and events. No named broadcaster customers were found in this pass. Gap.

**Strengths for a buyer:** the full broadcast stack in one vendor (SDI and IP encoders, iCap network, 608/708 and OP-47/Teletext). Very large installed base. Low AI unit prices.
**Weaknesses for a buyer:** human services are shrinking (legacy revenue down 35%). Live LEXI Text price is opaque. Accuracy figures are self-measured. Indian languages are not highlighted in any source found.

---

### 2.2 Verbit (includes VITAC, AST/CaptionSync, U.S. Captioning, Take Note, Take 1)

**Products and features**

| Feature | Status | Evidence |
|---|---|---|
| Captivate: live ASR for broadcast | Verified (vendor page) | [get.verbit.ai/captivate](https://get.verbit.ai/captivate); [Captivate for media](https://verbit.ai/solutions-real-time/captivate/captivate-for-media/) |
| Speaker ID for live ASR broadcast captions (Jun-2025) | Advertised (press) | [SVG](https://www.sportsvideo.org/2025/06/13/verbit-launches-industry-first-speaker-identification-for-live-asr-broadcast-captions/) |
| Disfluency removal, atmospherics/sound effects, automatic caption positioning | Advertised (press) | same SVG article |
| 608/708 embedded delivery, "FCC-compliant live Captivate captions" | Verified (vendor partner page) | [Verbit × Wowza](https://verbit.ai/partners-integrations/wowza) |
| RTMP streams with CEA-608 decoding | Verified (vendor press) | [Business Wire 2023](https://www.businesswire.com/news/home/20230329005132/en) |
| Encoder integration: VITAC–ENCO partnership (hardware encoders and cloud captioning, Apr-2024) | Advertised (press) | [SVG](https://www.sportsvideo.org/2024/04/17/nab-2024-vitac-and-enco-form-strategic-partnership-to-expand-caption-encoding-and-delivery-options-for-broadcasters/) |
| Captivate Post (31-Mar-2026); Captivate Post Plus adds human review | Advertised (press) | [MultiLingual](https://multilingual.com/verbit-launches-post-ai-powered-captioning-for-media-production/) |
| AI dubbing from captions (Deepdub eTTS partnership, Sep-2025) | Advertised (press) | [PR Newswire](https://www.prnewswire.com/il/news-releases/verbit-and-deepdub-partner-to-automate-multilingual-dubbing-at-scale-powered-by-deepdubs-etts-technology-302548868.html) |
| Human live captioning (VITAC stenographers) | Verified (acquisition record); current human rate card not found | [TV Technology](https://www.tvtechnology.com/news/verbit-acquires-vitac-captioning-provider) |
| Live translation language count; DVB/Teletext; QR audience view | Not publicly verified in this pass | The baseline cites Venue QR; not re-checked |

**Short claims (verbatim)**
- Captivate is "tailor-made for the broadcast media market" — https://get.verbit.ai/captivate
- Speaker ID is "a first-of-its-kind feature for live ASR broadcast captioning" — https://www.sportsvideo.org/2025/06/13/verbit-launches-industry-first-speaker-identification-for-live-asr-broadcast-captions/
- "2,500+ Enterprise clients" — https://info.verbit.ai/ibc-2026

**Pricing**
- A self-serve plan is reported at US$29/month with a 20-hour cap. Enterprise contracts are reported to average about US$33,000 a year, up to about US$75,000 (Vendr data cited by Sonix). Both figures come from Sonix, a competitor, and could not be confirmed on verbit.ai — [Sonix](https://sonix.ai/resources/verbit-pricing/).
- Procurement: Iowa State University lists a competitively bid Verbit contract — [ISU procurement](https://www.procurement.iastate.edu/contract/verbit). A search summary gave US$66 per hour, but the service type (live or post-production) was not visible. Treat as unconfirmed.
- LSU used VITAC for remote real-time English captioning (2021). The rate table was not visible — [LSU](https://lsu.edu/administration/ofa/procurement/a-z-policies-procedures/captioning.php).
- Verbit says it can be contracted through the GSA Schedule. No public GSA rate was found — [Verbit industries](https://verbit.ai/industries).
- Captivate broadcast pricing: not publicly disclosed.

**Customer acquisition:** IBC 2025 and IBC 2026 stands with booth landing pages — [info.verbit.ai/ibc-2026](https://info.verbit.ai/ibc-2026). Partnerships with Wowza, ENCO (via VITAC) and Deepdub. Public-sector and education channels (GSA via Carahsoft; university contracts). Self-serve plan for low-volume users.

**Segments:** broadcast and media (VITAC, U.S. Captioning), education (AST), legal, government, market research (Take Note). Named broadcasters: not found in this pass.

**Strengths:** the deepest mix of AI and human in US broadcast (VITAC human captioners plus Captivate ASR plus human-review tiers). Encoder partnerships. FCC-focused features.
**Weaknesses:** many brands make the offer confusing. No public broadcast rate card. Little evidence on live translation breadth.

---

### 2.3 ENCO Systems (enCaption, enTranslate, enSpeak, DoCaption EN848, CloudCap)

| Feature | Status | Evidence |
|---|---|---|
| Live AI captioning; automatic language detection across any combination of 50 languages (IBC2026) | Advertised (press, Sep-2026) | [SVG](https://www.sportsvideo.org/2026/09/09/ibc-2026-enco-debuts-automatic-language-detection-and-voice-translation/); [ENCO blog](https://enco.com/blog/enco-unveils-multilingual-live-captioning-advances-and-voice-translation-at-ibc2026) |
| On-prem Linux enCaption Sierra with built-in enTranslate | Advertised (press) | same |
| Live translation: 34 languages (2023), 46 (later ENCO blog); current count unclear | Conflicting | [ENCO blog](https://www.enco.com/blog/foreign-language-captions-add-value-to-local-tv-content) |
| enSpeak: real-time translated AI voice | Advertised (press) | [Radio World](https://www.radioworld.com/tech-and-gear/products/enco-adds-real-time-voice-translation-for-broadcast-and-av) |
| enTranslate Mobile: captions and translation on phones and browsers for venues (QR/browser) | Advertised (press); the baseline marks it verified | [ENCO ISE 2026](https://enco.com/blog/enco-to-present-multilingual-translation-technology-for-mobile-devices-at-ise-2026) |
| EN848 SDI encoder: CEA-608-E, CEA-708-E, SMPTE ST-334-1/-2, 608→708 up-conversion, built-in server for enCaption ASR, and cloud human or AI providers that listen to encoder audio | Verified (vendor datasheet) | [EN848 datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf) |
| CloudCap caption delivery network for captioning services | Advertised (press, NAB) | [TV Technology](https://www.tvtechnology.com/news/nab-show-enco-debuts-cloudcap-delivery-network-for-captioning-services) |
| Raptor cloud captioning for live streaming | Advertised (press) | [TV Technology](https://www.tvtechnology.com/news/enco-introduces-raptor-cloud-based-captioning-for-live-streaming-video) |
| Human captioning | Partner-supplied (VITAC/Verbit as cloud partners) | [SVG](https://www.sportsvideo.org/2024/04/17/nab-2024-vitac-and-enco-form-strategic-partnership-to-expand-caption-encoding-and-delivery-options-for-broadcasters/) |

**Pricing**
- Not publicly disclosed. Indirect evidence:
  - The Connecticut General Assembly (Joint Committee on Legislative Management) signed an "Automated Closed Captioning" contract with ENCO Systems (biznet bid 22204, contract JCLM21REG0009) for 24/7 captioning of CT-N. The rate section was not visible in excerpts — [CT contract PDF](https://www.biznet.ct.gov/SCP_Documents/Results/22204/Contract_Automated%20Closed%20Captioning%20FINAL%20-%20signed.pdf).
  - The City of San Jose said its enCaption4 units "would pay for themselves in under two years" compared with human captioners (city claim) — [SVG](https://www.sportsvideo.org/2020/10/21/san-joses-civic-center-television-taps-enco-for-automated-captioning/).
  - Cablecast/Tightrope customers get "special pricing" — [SVG](https://www.sportsvideo.org/2020/05/11/enco-strikes-partnership-with-tightrope-media-systems-for-automated-closed-captioning/).

**Customer acquisition:** demo requests on the product page ([enco.com/products/docaption](https://enco.com/products/docaption)). Trade shows: NAB, NAB NY 2026 (where ENCO supplied the show's live stage captioning and translation), IBC2026, ISE 2026 — [SVG](https://sportsvideo.org/2026/11/10/enco-provides-live-captioning-and-voice-translation-at-nab-show-new-york). OEM and channel partners: Tightrope/Cablecast, VITAC.

**Named customers (public):** San Jose Civic Center TV; KTBS-TV3/KPXJ-TV21 Louisiana — [SVG](https://www.sportsvideo.org/2020/02/26/louisianas-ktbs-tv3-kpxj-tv21-launch-live-captioning-with-enco/); Connecticut General Assembly/CT-N (contract above).

**Strengths:** on-prem AI plus its own SDI encoder from one vendor. Strong in government and public meetings. Fast feature cadence (auto language ID, voice translation).
**Weaknesses:** no public prices. Language counts are inconsistent. Human quality depends on partners.

---

### 2.4 Red Bee Media (Ericsson-owned managed services; Subito, ARC)

- **Live subtitling:** Red Bee runs both human and automatic live subtitling. Its access sheet says it delivers "the highest quality and accuracy for multi-language accessibility in real-time using both human and machine-based options" — [Red Bee Access 2-pager (2022)](https://www.redbeemedia.com/app/uploads/2022/07/Red-Bee-Access-2-pager-1.pdf). Status: verified (vendor PDF). Respeaking is not named in the excerpts found.
- **Automatic live subtitling:** Speechmatics ASR feeds the Subito Live platform. Red Bee claims about 95% accuracy. Red Bee's own position is that regulated TV should still get human subtitles (~99%), with automatic subtitling suited to online and social content — [Broadcast](https://www.broadcastnow.co.uk/tech/red-bee-media-creates-live-automatic-subtitling-system/5132784.article). Status: advertised (press).
- **ARC (AI subtitling)** integrates with Subito. BT Sport used ARC for 200 extra subtitled hours — [ARC datasheet 2021](https://www.redbeemedia.com/app/uploads/2021/01/ARC_Datasheet_2021.pdf); [SVG Europe](https://www.svgeurope.org/blog/headlines/red-bee-media-partners-with-speechmatics-for-new-live-automatic-subtitling-solution/?print=1).
- **Scale (dated):** over 200,000 caption hours a year including 70,000+ live (2021). A later undated page says 230,000+ hours, 100,000+ of them live — [datasheet 2021](https://redbeemedia.com/access_services_datasheet_2021).
- **Pricing evidence:** a BBC access services award to Red Bee Media Ltd of £29.3M (range £28.6M–£29.3M), dated 12-Mar-2018, via the Tussell aggregator. Not confirmed on a BBC notice — [Tussell](https://client.tussell.com/award_notices/86569-65556e405ce4864217917e24d2d5e5a0-bbc-access-services). The 2012 BBC deal covered more than 60,000 hours a year of subtitling, audio description and signing — [Red Bee](https://redbeemedia.com/?p=2779). No per-hour price was found.
- **Named customers:** BBC, Sky (live subtitling) — [TVBEurope](https://www.tvbeurope.com/production-post/sky-signs-up-red-bee-media-for-live-subtitling); BT Sport; PBS39 (US) — [IBC](https://ibc.org/manage/pbs39-implements-ai-enabled-automatic-real-time-captioning-from-red-bee-media/7343.article).
- **Acquisition:** multi-year managed-service contracts with large broadcasters. Regulator engagement (responses to Ofcom consultations on live subtitling quality) — [Red Bee Ofcom response](https://www.ofcom.org.uk/siteassets/resources/documents/consultations/uncategorised/8038-subtitling/responses/red-bee-media.pdf).
- **Strengths:** the incumbent for regulated UK and Nordic TV. Human plus AI under one SLA. Deep experience with Ofcom quality measurement.
- **Weaknesses:** not a product a buyer can try. Fully contract-based. Its automatic accuracy claim (95%) is modest.

---

### 2.5 Telestream (Stanza, Vantage Timed Text, Timed Text Speech, Qualify, EDC)

- Stanza launched in Jan-2022 as subscription captioning and subtitling software built on the Telestream Media Framework — [TV Technology](https://www.tvtechnology.com/news/telestream-launches-the-stanza-captioning-and-subtitling-solution).
- Timed Text Speech AI transcription covers 100+ languages. A Feb-2026 release says "up to 128 languages" across Vantage and Stanza — [SVG](https://www.sportsvideo.org/2026/02/26/telestream-advances-production-ready-ai-across-its-product-portfolio/).
- A 2026 "AI Caption" brief describes one speech-to-text engine shared by Stanza (edit and translate), Vantage (automation), Qualify (sync QC) and EDC (cloud Speech-to-Caption) — [Telestream solution brief PDF](https://www.telestream.com/wp-content/uploads/2026/07/ai-caption-solution-brief.pdf).
- Status: file-based captioning is verified (vendor PDF and press). A live caption insertion product was not found. Live SDI or 608/708 caption insertion: not publicly verified.
- Pricing: Stanza is "subscription-based" with a "low-cost entry point"; no figure was found.
- **Strength:** fits inside existing Vantage transcoding and QC chains. **Weakness:** a file-based and QC tool rather than a live-caption competitor.

### 2.6 Digital Nirvana (Trance, MetadataIQ)

- Trance is described as "an enterprise-level, cloud-based transcription, closed captioning, and translation workflow" with side-by-side editing of the original and the translation — [TV Technology](https://www.tvtechnology.com/the-wire-blog/digital-nirvana-introduces-trance); [NAB Amplify](https://amplify.nabshow.com/?p=24535).
- MetadataIQ is SaaS speech-to-text and video-intelligence metadata for Avid PAM/MAM, including content being created live — [SVG](https://www.sportsvideo.org/2021/11/22/ibc-2021-digital-nirvana-previews-slate-of-new-products/).
- Live captions on air, 608/708 and encoder integration: not publicly verified.
- Pricing: not publicly disclosed. A US$0.09/min figure on directory sites belongs to a different product (Line 21) — [SourceForge](https://sourceforge.net/software/compare/Line-21-vs-Trance).
- Acquisition channel: NAB 2026 attendance — [digital-nirvana.com](https://digital-nirvana.com/2026/02/13). Avid and Grass Valley MAM integrations.
- **Assessment:** an adjacent VOD/metadata competitor, not a live broadcast-caption rival. Note: Digital Nirvana has a large Indian operation (not verified in this pass).

### 2.7 BroadStream (now Planetcast Products Division): VoCaption, Polistream, SubCaptioner, OASYS

- VoCaption: live ASR captions "in 31 languages, reducing dependency on human captioners" (verbatim, BroadStream description) — [IABM booth](https://theiabm.org/member-booth/broadstream-solutions-inc). Broadcast Pix pages say "over 50 languages", so the count conflicts — [Broadcast Pix](https://broadcastpix.com/?p=13957).
- Inputs: Line-in, AES or SDI. Deployed standalone, integrated with playout, or in the cloud — [2020 datasheet](https://theiabm.org/wp-content/uploads/2020/03/VoCaption.pdf); [SoftwareOne](https://platform.softwareone.com/product/vocaption/PCP-2832-5274). Status: verified (vendor datasheet, dated 2020).
- Polistream is a subtitle and caption encoder for broadcast and IP outputs — [SoftwareOne](https://platform.softwareone.com/product/polistream/PCP-3842-0221). SubCaptioner covers file-based captions — [OTTVerse](https://ottverse.com/broadstream-announces-subcaptioner-a-new-automated/).
- Partner and OEM: Broadcast Pix integrated VoCaption into its live production systems (May-2023) — [Broadcast Pix](https://broadcastpix.com/?p=15617).
- Pricing: not publicly disclosed.
- Ownership: Planetcast (India) acquired BroadStream on 11-Sep-2026 — [Advanced Television](https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/).
- **Strength:** combines playout, encoder and AI captions. **Weakness:** smaller AI engine story. The 31-language set may not cover Indian languages (not verified).

### 2.8 VoiceInteraction (Audimus.Media)

- Automatic live closed captioning, on-prem, with live translation (English↔Spanish) and speaker differentiation. Languages: "over 30" or "40" depending on the source — [TV Technology](https://www.tvtechnology.com/equipment/ais-legacy-for-media-production-can-be-found-in-closed-captioning); [TVNewsCheck](https://tvnewscheck.com/?p=233289).
- Output can be muxed into MPEG-TS as DVB-Teletext, DVB-Subtitling or ARIB. IP input and output via SMPTE ST 2110-30/-40 on a DELTACAST card — [TV Technology](https://www.tvtechnology.com/equipment/voiceinteraction-selects-deltacast-card-to-move-its-live-captioning-platform-to-ip). Status: advertised (press).
- Claims "more than 150" US TV stations as users (vendor marketing).
- Pricing: not publicly disclosed. Acquisition through NAB every year (the 7.0 suite was shown at NAB) — [TVNewsCheck](https://tvnewscheck.com/tech/article/nab-show-voiceinteraction-to-showcase-7-0-product-suite/).

### 2.9 AppTek (OmniCaption 300)

- An on-premises appliance for "real-time, fully automated, same-language live closed captions". Launch PR says 30+ languages; AppTek's own page lists English, Spanish and Arabic for live, with Chinese and Portuguese in pre-release. Trained on news, sports and weather. Outputs .srt, .stl, .scc. Claimed 40–80% savings versus manual captioning and "up to 95%" accuracy with training — [PR Newswire](https://prnewswire.com/news-releases/apptek-launches-new-state-of-the-art-broadcast-ready-live-automatic-captioning-appliance-301549491.html); [AppTek](https://www.apptek.ai/cc-appliance).
- No 2026 broadcast partnership was found. Pricing: not publicly disclosed (quote-only). Acquisition is mainly OEM and research presence (IWSLT 2026, TAUS 2026 per LinkedIn).

### 2.10 National Captioning Institute (NCI)

- Human live captioning plus CaptionSentry ASR, built on Speechmatics. CaptionSentry usage grew 21% in 2022 and 99% in 2023 — [Speechmatics case study](https://speechmatics.com/product/case-studies/nci).
- Lightning Captions: classroom ASR with live transcription and translation — [Speech Technology](https://www.speechtechmag.com/Articles/News/Speech-Technology-News/National-Captioning-Institute-Launches%C2%A0Lightning-Captions-170622.aspx).
- At NAB 2025, Harmonic's XOS processor was set up to carry NCI ASR or human caption data, an encoder-free path — [SVG](https://www.sportsvideo.org/2025/03/28/nab-2025-nci-and-harmonic-join-forces-to-make-captioning-easier-than-ever/).
- Pricing: not publicly disclosed. No NCI GSA price list was found. No acquisition of NCI was found.

### 2.11 Captionmax → 3Play Media (merged; do not count separately)

- 3Play list price (as published on 3Play pages and reported in search summaries): Live Professional (human) Captioning US$2.50/min (US$150/hr) plus a prep-time fee. Live Auto Captioning US$0.60/min (US$36/hr) — [3Play pricing list](https://www.3playmedia.com/Pricing-List/).
- Contract rates: Minnesota state cost sheet US$2.30/min (US$138/hr) for human live — [MN cost data](https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf). Harvard US$1.70/min (US$102/hr) — [3Play Harvard](https://www.3playmedia.com/harvard/).

### 2.12 Aberdeen Broadcast Services

- AI/ASR live captioning through the customer's existing caption encoder (Link Electronics Orion tested). "98%+ Accuracy, Low Latency, $40/hr." — https://aberdeen.io/ai-captioning-for-link-electronics-encoders/
- On the main ASR page: "$20-$40/hr. Based on volume & features" — https://aberdeen.io/abercap-asr/
- Human writers are guaranteed at "200 words per minute with 98% accuracy"; premium human captions up to 99.5%. No human rate is published — [Aberdeen live captioning](https://aberdeen.io/abercap/live-captioning/).
- Dual-stream ASR plus machine-translation captioning with Link Electronics — [TV Technology](https://www.tvtechnology.com/news/link-aberdeen-roll-out-dual-streaming-translation-captioning).
- **Correction to baseline:** Aberdeen DOES publish an AI rate range. The baseline said "no public rate card".

### 2.13 Link Electronics (encoders and ASR appliances)

- Voyavox automated real-time speech-to-text, shown at NRB 2026, preset for Link encoders — [TV Technology](https://www.tvtechnology.com/platform/broadcast/link-electronics-to-feature-new-real-time-speech-to-text-captioning-at-nrb-convention).
- ACE-2000 automated captioning engine — [TV Technology](https://tvtechnology.com/equipment/link-electronics-debuts-ace2000-automated-captioning-engine). Orion and Gemini dual closed-caption encoders — [TV Technology](https://www.tvtechnology.com/news/link-electronics-unveils-gemini-dual-closed-caption-encoder).
- Pricing: not publicly disclosed.

### 2.14 Comprompter (Caption Central)

- Newsroom-text plus voice captioning workstation (v2.0 at NAB 2015 used the Nuance engine). Caption Central Multi serves up to 8 users. Self-reported accuracy: 70–85% untrained, 95% trained — [TV Technology](https://www.tvtechnology.com/equipment/comprompter-releases-caption-central-v2).
- Current status in 2026: not publicly verified (all coverage found is from 2008–2016).

### 2.15 Other broadcast-caption vendors found in this pass
- **Planetcast** (India): see BroadStream. A new direct competitor in India and South Asia.
- **WiseDV WiseCaption**: AI live sports captioning for broadcast (Dec-2025) — [SVG](https://www.sportsvideo.org/2025/12/07/wisedv-launches-wisecaption-an-ai-powered-live-sports-captioning-for-broadcast).
- **Harmonic** (XOS) as a caption-ingest platform via NCI — see 2.10.
- **SyncWords + StreamVX**: multilingual AI subtitle pipeline for live broadcast and OTT — [TVBEurope](https://www.tvbeurope.com/media-consumption/streamvx-and-syncwords-partner-on-multilingual-ai-powered-subtitle-pipeline-for-live-broadcast-and-ott). SyncWords is in the baseline already.

---

## 3. Who has the strongest broadcast integration and the best AI + human combination?

### Takeaway
AI-Media has the strongest broadcast integration: its own SDI and IP encoders, the iCap network, 8,000+ installed encoders, CEA-708 and OP-47/Teletext. ENCO is second, with an SDI encoder and on-prem AI. The best AI plus human combination is Verbit (Captivate ASR with VITAC and U.S. Captioning human captioners, plus human-review tiers) for US broadcast, and Red Bee for UK and Europe. AI-Media is moving away from human services.

### Cited Findings
- AI-Media: 8,000+ installed encoders, and 68.5% of iCap minutes are already LEXI (AI) — [investorpa FY26](https://investorpa.com/announcement/333519/). Alta supports CEA-708, OP-47/DVB Teletext, SMPTE 2110 and SRT — [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta). Legacy services revenue fell 35% to A$15.4M — [LetsDataScience](https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61).
- ENCO EN848 handles CEA-608-E/708-E and SMPTE 334, and takes human or AI cloud captioners — [datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf).
- Verbit: Captivate has speaker ID, disfluency removal and positioning — [SVG](https://www.sportsvideo.org/2025/06/13/verbit-launches-industry-first-speaker-identification-for-live-asr-broadcast-captions/). Captivate Post Plus adds human review — [MultiLingual](https://multilingual.com/verbit-launches-post-ai-powered-captioning-for-media-production/). Verbit owns VITAC and U.S. Captioning — [PR Newswire](https://prnewswire.com/news-releases/verbit-acquires-us-captioning-company-an-industry-leading-closed-captioning-provider-for-national-tv-networks-301545412.html).
- Red Bee: human subtitles for regulated TV and automatic subtitles for online content. 100,000+ live hours a year (dated) — [Broadcast](https://www.broadcastnow.co.uk/tech/red-bee-media-creates-live-automatic-subtitling-system/5132784.article); [datasheet](https://redbeemedia.com/access_services_datasheet_2021).
- VoiceInteraction: DVB-Teletext, DVB-Sub, ARIB and ST 2110 — [TV Technology](https://www.tvtechnology.com/equipment/voiceinteraction-selects-deltacast-card-to-move-its-live-captioning-platform-to-ip).

### Inferences
- In broadcast, the encoder is the gatekeeper. AI-Media (iCap), ENCO (EN848/CloudCap) and Link (Orion/Gemini, with Aberdeen) each tie AI captioning to hardware already in the rack. A newcomer usually enters as a caption source feeding one of these encoders, not by replacing them.
- Human backup matters most where captions are regulated (FCC in the US, Ofcom in the UK). That is where Verbit, Red Bee, NCI and 3Play keep human captioners.

### Gaps
- No independent accuracy or NER benchmark comparing vendors was found.
- Named broadcaster customers for AI-Media and Verbit were not found in this pass.

---

## 4. What do broadcasters pay per hour for live AI captions vs human/respeaker captions?

### Takeaway
Public evidence puts live AI captions at about US$20–40 per hour and live human captions at about US$100–180 per hour in US public contracts. Human costs roughly 3–6 times more. No public per-hour rate was found for the large broadcast contracts (AI-Media, Verbit, Red Bee, ENCO), and no UK respeaker per-hour rate was found.

### Cited Findings
| Item | Price | Type | Source |
|---|---|---|---|
| Aberdeen ASR via encoder | US$20–40/hr; US$40/hr on the Link page | AI live | [aberdeen.io/abercap-asr](https://aberdeen.io/abercap-asr/); [Link page](https://aberdeen.io/ai-captioning-for-link-electronics-encoders/) |
| 3Play Live Auto Captioning | US$0.60/min (US$36/hr) | AI live | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) |
| AI-Media LEXI Voice | US$30/hr per language, plus LEXI subscription | AI voice translation | [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/) |
| AI-Media LEXI Recorded | from US$0.20/min (US$12/hr) | AI VOD | [LEXI Recorded](https://ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-recorded/) |
| 3Play Live Professional (list) | US$2.50/min (US$150/hr) plus prep | Human live | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) |
| 3Play, Minnesota state | US$2.30/min (US$138/hr) | Human live | [MN cost data](https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf) |
| 3Play, Harvard | US$1.70/min (US$102/hr) | Human live | [3Play Harvard](https://www.3playmedia.com/harvard/) |
| Minnesota real-time captioning contract | US$150/hr onsite (2-hr minimum); US$120/hr remote | Human live, videoconferences and broadcasts/webcasts | [MN contract](https://mn.gov/admin/assets/ParadigmContract_tcm36-524378.pdf) |
| Washington State contract 15422, VZP Digital (12/6/2024) | US$101.18/hr remote; US$90.23/hr post-production | Human | [WA DES](https://apps.des.wa.gov/contracting/15422p_VZP.pdf) |
| Maine statewide contract | US$125/hr remote, 1-hr minimum | Human | [Maine](https://www.maine.gov/dafs/bbm/procurementservices/reports/statewide-contracts/captioning) |
| NC State University | US$180/hr events; US$65/hr CART for individuals | Human | [NCSU](https://accessibility.ncsu.edu/?p=226) |
| BBC access services (Red Bee), 2018 | £29.3M award, covering subtitling, AD and signing | Managed | [Tussell](https://client.tussell.com/award_notices/86569-65556e405ce4864217917e24d2d5e5a0-bbc-access-services) |
| Nebraska live captioning RFP | Required live human stenographers; automated solutions excluded | Policy | [Nebraska DAS](https://das.nebraska.gov/materiel/purchasing/6676/vitac%20tech%20prop.pdf) |

### Inferences
- An mSUBS live AI price for broadcasters has public anchors at about US$20–40/hr for same-language captions and about US$30/hr per extra translated language (AI-Media LEXI Voice is voice, not text, but it is the nearest per-language anchor).
- Some public bodies (e.g. Nebraska) still require human captioners for regulated or legislative live content. A hybrid AI plus human-review tier is needed to compete in those bids.

### Gaps
- No public LEXI Text, Captivate, enCaption or VoCaption live per-hour or licence price was found.
- No UK respeaker per-hour rate and no AusTender award value was found. The Parliament House captioning tender DPS22000229 was found, but the winner and value were not shown — [AusTender](https://www.tenders.gov.au/Atm/Show/39e02406-4765-45f4-b86b-ed56531ca217).
- The ENCO Connecticut contract's rate schedule was not visible.
- The AI-Media FY26 annual report could not be opened, so revenue per hour is not available.
- No GSA eLibrary price list for VITAC or NCI was found.

---

## 5. Which features would mSUBS need to match to sell to broadcasters?

### Takeaway
To sell to broadcasters, mSUBS needs, in order:
1. A certified way to get captions into the broadcast chain: CEA-608/708 through an encoder (partner first), plus OP-47/DVB Teletext or DVB-Sub for Europe, India and APAC markets that use them.
2. IP transport into the encoder: SRT, MPEG-TS and SMPTE 2110.
3. Broadcast caption behaviour: speaker ID, automatic placement around graphics, disfluency removal.
4. A published accuracy method, NER for Ofcom-style buyers.
5. An on-prem or appliance option.
6. A human or respeaker fallback with a 24/7 SLA.

Its existing strengths (Indian languages, mixed-language speech, live editing with a review hold, QC rules) match nothing the competitors advertise for Indian languages. That is the wedge, especially now that Planetcast owns a broadcast stack in India.

### Cited Findings
- Encoder and standards parity: AI-Media Alta (CEA-708, OP-47/Teletext, 2110, SRT) — [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta). ENCO EN848 (608/708, ST-334) — [datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf). VoiceInteraction (DVB-Teletext, DVB-Sub, ARIB, ST 2110) — [TV Technology](https://www.tvtechnology.com/equipment/voiceinteraction-selects-deltacast-card-to-move-its-live-captioning-platform-to-ip).
- Partner-path evidence:
  - EN848 accepts "human or AI-powered captioning services" that listen to the encoder's audio and return caption data — [ENCO coverage](https://www.tvtechnology.com/news/nab-show-enco-debuts-cloudcap-delivery-network-for-captioning-services).
  - Aberdeen delivers ASR "through your existing caption encoder" — [Aberdeen](https://aberdeen.io/ai-captioning-for-link-electronics-encoders/).
  - Harmonic XOS carries NCI captions — [SVG](https://www.sportsvideo.org/2025/03/28/nab-2025-nci-and-harmonic-join-forces-to-make-captioning-easier-than-ever/).
- Caption behaviour: Verbit speaker ID, disfluency removal and positioning — [SVG](https://www.sportsvideo.org/2025/06/13/verbit-launches-industry-first-speaker-identification-for-live-asr-broadcast-captions/). AI-Media AI placement and speaker ID — [TV Technology](https://www.tvtechnology.com/news/ai-media-unveils-lexi-30-automatic-captioning-solution).
- Automatic language switching: ENCO detects language changes across 50 languages (Sep-2026) — [SVG](https://www.sportsvideo.org/2026/09/09/ibc-2026-enco-debuts-automatic-language-detection-and-voice-translation/). This is directly relevant to mSUBS's mixed-language claim.
- Voice translation: AI-Media LEXI Voice and ENCO enSpeak — [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/); [Radio World](https://www.radioworld.com/tech-and-gear/products/enco-adds-real-time-voice-translation-for-broadcast-and-av).
- Quality measurement: Ofcom's live subtitling quality statement sets the UK measurement framework — [Ofcom QoS statement](https://www.ofcom.org.uk/__data/assets/pdf_file/0017/51731/qos-statement.pdf). Red Bee argued about speed versus delay versus editing trade-offs — [Red Bee response](https://www.ofcom.org.uk/siteassets/resources/documents/consultations/uncategorised/8038-subtitling/responses/red-bee-media.pdf).
- US caption-display deadline: the FCC requires caption display settings to be readily accessible by 1-Aug-2026 — summary on the [TV Technology captioning tag](https://www.tvtechnology.com/tag/captioning).
- On-prem demand: ENCO Sierra (Linux on-prem) — [SVG](https://www.sportsvideo.org/2026/09/09/ibc-2026-enco-debuts-automatic-language-detection-and-voice-translation/). AppTek OmniCaption 300 appliance — [AppTek](https://www.apptek.ai/cc-appliance). AI-Media and VoiceInteraction also offer on-prem.

### Inferences
- **Fastest route:** become a certified cloud caption source for the ENCO EN848/CloudCap, Link Electronics and Harmonic XOS encoders (and possibly AI-Media iCap) instead of building hardware. Aberdeen and NCI prove that route works.
- **Must-have before broadcaster pilots:** speaker change markers, positioning around lower thirds, 608 roll-up/paint-on modes, latency figures, a published NER or WER method per language, a 24/7 support SLA, and redundant ingest.
- **Differentiators to lead with:** Telugu and Hindi accuracy, code-mixed speech, live editing with a hold. No competitor publicly advertises an Indian-language model or live human correction inside the AI stream in a comparable way (absence of evidence, not proof).
- **Watch Planetcast:** it now has playout, an encoder and AI captions under one Indian owner. A partnership or a head-to-head is likely in Indian broadcast deals.

### Gaps
- Indian broadcast caption rules (MIB accessibility standards) and the formats Indian broadcasters require (608/708 vs DVB/Teletext) were not researched in this pass.
- Whether AI-Media's iCap accepts third-party caption sources on commercial terms was not verified.
- No competitor's Indian-language live coverage was verified, either way.
