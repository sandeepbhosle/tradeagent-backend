# mSUBS wins by selling proof, not price

mSUBS should not enter the market as the cheapest captioning engine. It should enter as the provider whose Indian-language and mixed-language accuracy is measured and published, and whose human editors can correct live lines before viewers see them. The evidence supports that position on three counts. First, the market has distinct price layers that buyers do not mix, and live and recorded (VOD) prices must never be compared.

| Layer | Price range | Sources |
|---|---|---|
| Raw speech-recognition APIs | **US$0.0017–0.0077/min** | Section 8.4 |
| Recorded (VOD) AI subtitle tools | **US$0.03–0.25/min** | Section 8.2 |
| Live AI captions | **US$0.27–1.00/min**, e.g. 3Play automatic live US$0.60/min (US$36/hr) | [3Play pricing list](https://www.3playmedia.com/Pricing-List/); [StreamText](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing) |
| Live human or hybrid captions | **US$0.60–2.50/min**, e.g. 3Play live human US$2.30–2.50/min (US$138–150/hr) | [3Play pricing list](https://www.3playmedia.com/Pricing-List/); [MN cost data](https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf) |
| Recorded human captions | **US$1.00–2.50/min** | Section 8.2 |
| Recorded human translated subtitles | **US$6.49–15.99/min** | [Rev calculator](https://www.rev.com/apps-and-tools/pricing-calculator) |

Second, the Phase 1 rate card prices mSUBS live captions at $0.08/min, about **one-third of the lowest published live-caption price** (StreamText $0.27). That throws away margin without winning trust. It also prices the API at 3–15 times what suppliers charge, which is the wrong way round. Third, no global captioning vendor found in this research publishes Indian-language accuracy or names an Indian broadcaster customer. Independent tests show global APIs failing on Tamil and struggling on Telugu, Malayalam and Kannada ([Voice of India, arXiv 2604.19151](https://arxiv.org/pdf/2604.19151)). mSUBS's Telugu result (7.1% CER) is an **internal result on mSUBS's own test set**. That creates an opening, but it is not yet proof of leadership. Running mSUBS on the same public benchmark is the route to a fair comparison.

**The recommended plan sells in three commercial markets:**

- **Self-service AI.** Live Text, Live Caption and VOD.
  - Live captions: about **US$0.25/min (₹15)**.
- **Live multilingual.** Live Translate.
  - Each translated language: **US$0.10–0.20/min**.
- **Broadcast and enterprise.** OTT and broadcast delivery, monitored live correction, and Hybrid.
  - Each proposal is priced separately from the self-serve rates. It is built from integration, channel hours, languages, redundancy, monitoring, SLA and human staffing.
  - Each proposal is quoted in two tiers: AI-only and human-corrected.
  - Human-corrected live captions: **US$0.90/min (₹65)**.
  - Human-reviewed recorded translated subtitles: **US$2.50/min (₹150)**.

All of these keep 50–90% estimated gross margin in both the own-GPU and cloud-fallback cost cases.

**How to win and what to fix first:**

- Win customers through side-by-side tests on the buyer's own feed, partner encoders and NPFP subcontracting, not discounts.
- Close four gaps before any broadcast or studio sale:
  - caption insertion (CEA-608/708);
  - a published NER/WER method;
  - TPN;
  - redundant capacity.

**Scope of this report.** This is **Round 2** of the mSUBS intelligence programme. It covers the whole platform: packaging, pricing and selling. Round 1 (Live OTT and Broadcast) covered what mSUBS must build to become broadcast-ready. The two are connected workstreams:

- Round 1's engineering gaps gate the "Broadcast and enterprise" market here.
- This report's pricing and acquisition plan funds and sequences that work.

**Limits.**

- **Sources.** Every competitor figure here comes from search-engine extracts, because direct access to vendor sites, review sites and procurement portals was blocked. Spot-check each figure before external use.
- **Regulation.** Every regulatory reference (FCC, Ofcom, ADA, EAA, India MIB) needs jurisdiction-specific legal validation before mSUBS makes any compliance claim.

**Reading conventions.**
- **FX:** USD 1 = INR 93.35 (FBIL reference rate, 19-Nov-2026, via the [MSEI RBI reference-rate archive](https://www.msei.in/markets/currency/historical-data/rbireferenceratearchives)). The Phase 1 workbook used ₹92.51; every INR figure in this report has been recomputed at 93.35.
- **INR list prices:** the "India list" prices are domestic recommendations. They are not FX conversions of the USD prices.
- **Evidence labels:**
  - **Published**: a price on the vendor's own page, seen in a search extract.
  - **Contract**: a figure from a public procurement document.
  - **Third-party**: a figure reported by a reviewer, tracker or competitor.
  - **Estimate**: this report's own calculation.
  - **Not publicly verified**: nothing was found.
- **Company-supplied:** mSUBS capabilities come from Infoesearch's own product work and have not been independently verified.
- **Dates:** every figure was checked on 29-Nov-2026 unless the table says otherwise.

---

## 1. Executive summary: four price layers, one underpriced rate card, one open lane

### 1.1 What competitors sell and charge, in one view

The market is not one market. **ASR suppliers** (Deepgram, Speechmatics, AssemblyAI, Soniox, Sarvam) sell raw recognition at fractions of a cent: AssemblyAI streaming is $0.15/hr, Soniox $0.12/hr real-time, Sarvam ₹30/hr ([AssemblyAI](https://www.assemblyai.com/pricing.md); [Soniox](https://soniox.com/pricing); [Sarvam docs](https://docs.sarvam.ai/api/pricing)).

**Self-serve subtitle SaaS** (Rev, Happy Scribe, Sonix, Maestra, Descript) sells AI captions on two models. Pay-as-you-go costs **$0.17–0.25/min**. Subscriptions fall to **$0.03–0.09/min** at volume: Happy Scribe Business, for example, is $89 for 6,000 minutes ([Sonix on Happy Scribe](https://sonix.ai/resources/happy-scribe-pricing/)).

**Live AI caption services** cluster in a narrow band:

| Vendor | Live AI price | Source |
|---|---|---|
| StreamText | $0.27/min | [StreamText support](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing) |
| Aberdeen | $20–40/hr | [Aberdeen](https://aberdeen.io/abercap-asr/) |
| 3Play Live Auto | $0.60/min | [3Play](https://www.3playmedia.com/Pricing-List/) |
| Granicus (county contract, AI with staff review) | about $60/hr | [Elko County](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility) |

**Multilingual event AI** is priced in one of two ways:

| Model | Vendor | Price | Source |
|---|---|---|---|
| Per language output | SyncWords | $30/hr per output | [SyncWords](https://www.syncwords.com/pricing/) |
| All languages included | Wordly | $1,500 for 10 hours | [Wordly](https://www.wordly.ai/pricing) |

**Live human captioning (CART)** in US public contracts clears at **$65–147/hr** remote ([Mass MCD08](https://www.mass.gov/doc/mcd08-cart-captioning-rates/download)). **Studio subtitle origination** (recorded) for Netflix runs about **$7–10/min** in common languages and **$9/min** for English into Hindi ([Netflix NPFP](https://npfp.netflixstudios.com/program-conditions)).

**Live vs recorded warning.** 3Play's recorded caption price ($2.50/min, four-day turnaround) and Rev's recorded AI price ($0.25/min) are **not live rates**. 3Play's live rates are separate: automatic live is $0.60/min (about $36/hr), and live professional (human) is $2.50/min (about $150/hr) plus a prep fee. A Minnesota contract prices live human at $2.30/min (about $138/hr) ([3Play pricing list](https://www.3playmedia.com/Pricing-List/); [MN cost data](https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf)). Every price row in this report is labelled Live or Recorded.

### 1.2 What mSUBS should do

**Two connected workstreams.**
- **Round 1 (Live OTT and Broadcast)** defined the engineering needed for broadcast readiness:
  - CEA-608/708 caption insertion through an encoder partner;
  - OTT packager delivery;
  - a published NER method;
  - TPN;
  - two-region capacity;
  - a staffed correction-desk pilot.
- **Round 2 (this report)** packages, prices and sells the whole platform.

The broadcast market in this report opens only as Round 1's gaps close.

**Three commercial markets.**

| Market | Products | How it is priced | How it is sold |
|---|---|---|---|
| 1. Self-service AI | Live Text, Live Caption, VOD Transcription/Subtitles, Studio workspace, API | Published per-minute rates and subscriptions | Product-led: free minutes, card checkout |
| 2. Live multilingual | Live Translate (source captions + per-language add-ons; all-language cap) | Published per-minute, per-language rates; event packs | Self-serve plus event/AV partners |
| 3. Broadcast and enterprise | OTT/broadcast delivery, monitored live correction, Hybrid (AI + human review) for live and recorded | **Proposal pricing only**, built from integration fee, channel hours, languages, redundancy, monitoring, SLA and human staffing, in an AI-only tier and a human-corrected tier | Sales-led, POC-gated |

**Editions.** **mSUBS AI** covers markets 1 and 2. **mSUBS Enterprise** covers market 3. **Studio** is the shared workspace, not a SKU. **Hybrid** is the quality layer in market 3.

**What to charge: self-serve and live multilingual.** Raise live AI prices from the Phase 1 levels to market-aligned levels:

| Product (all live) | Recommended price |
|---|---|
| Live Text | $0.15/min |
| Live Caption | $0.25/min |
| Live Translate, per added language | $0.10–0.20/min, capped at $1.20/min |

**What to charge: Hybrid.** Price the human layer where mSUBS's cost advantage is structural: Indian-staffed review. Compare live with live, and recorded with recorded.

| Product | Mode | mSUBS price | Competitor price |
|---|---|---|---|
| Hybrid AI + live human correction | Live | $0.90/min | 3Play live correction $0.60; Verbit hybrid $1.47; human CART $1.08–2.45 |
| Human-reviewed captions | Recorded | $1.00/min | Rev human $1.99; 3Play $2.50 list |
| Human-reviewed translated subtitles (Tier A) | Recorded | $2.50/min | Rev Global Subtitles $6.49+ |

**What to charge: broadcast.** Broadcast is never sold off the self-serve card. See section 14.3 for the proposal structure.

**How to position.** Lead with "AI plus human quality, measured per language". Use Indian and code-switched speech as the proof point, and only once mSUBS has published comparable benchmark results, for example on the Voice of India test set. State the human desk as the safety net. Do not claim 99.8% until an NER method is published per language.

**How to win customers.**
- Run a side-by-side test on the buyer's own feed.
- Make billing transparent: no expiring credits, no seat traps.
- Partner with encoder vendors for broadcast, and with NPFP vendors for studio work.
- Run a Wordly-style referral and resale programme for AV companies.
- Build programmatic SEO pages for Indian language pairs.

### 1.3 Corrections to the Phase 1 baseline workbook

The baseline (00_baseline_workbook.md) was a useful seed, but this round's research corrects it in at least 20 places. Use the newer figures.

| # | Baseline said | Corrected finding | Source |
|---|---|---|---|
| 1 | Captionmax is a separate candidate (Verbit-adjacent) | Captionmax and National Captioning Canada belong to **3Play Media** (Feb 2022) | [Business Wire](https://businesswire.com/news/home/20220215005456/en/3Play-Media-Acquires-Captionmax) |
| 2 | BroadStream / Screen Subtitling not listed as Indian threat | **Planetcast (India) acquired BroadStream on 11-Sep-2026**, gaining VoCaption, the Polistream encoder and OASYS playout | [Advanced Television](https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/) |
| 3 | SDI Media / Iyuno "consolidation not verified" | Iyuno merged with BTI (2019) and bought 100% of SDI Media (Mar 2021) | [PR Newswire](https://www.prnewswire.com/in/news-releases/iyuno-completes-acquisition-of-sdi-media-and-announces-new-company-as-iyuno-sdi-group-806636559.html) |
| 4 | Dotsub "status to revalidate" | **Ceased operations in 2023** | [Slator](https://tech.slator.com/?p=90082) |
| 5 | SyncWords pricing "not publicly disclosed" | **$30/hr PAYG per language per output**; $27/hr (60 h/yr); $22.50/hr (500 h/yr) | [SyncWords pricing](https://www.syncwords.com/pricing/) |
| 6 | 3Play pricing "not publicly disclosed" | Published list: **$2.50/min** English captions, $0.60/min live auto, $2.50/min live human | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) |
| 7 | Aberdeen "no public rate card" | **$20–40/hr** ASR; $40/hr via Link encoders | [Aberdeen](https://aberdeen.io/abercap-asr/) |
| 8 | MyClearText "custom quote" | AI from **£40/hr**, human from **£175/hr** (page may be old) | [MyClearText](https://www.mycleartext.com/) |
| 9 | AssemblyAI realtime $0.30/hr | **$0.15/hr** streaming; $0.27/hr with diarization | [AssemblyAI](https://www.assemblyai.com/pricing.md) |
| 10 | Deepgram $0.0048/min "listed" | $0.0048 is a promotional streaming rate; regular streaming $0.0077, batch $0.0043 | [Deepgram](https://deepgram.com/pricing) |
| 11 | Speechmatics Enhanced RT $0.40/hr | $0.43/hr (third-party tracker) | [activepieces](https://www.activepieces.com/blog/speechmatics-pricing-2026-plans-rates-and-limits.md) |
| 12 | Rev Global Subtitles "Hindi $6.49" | $6.49 is Spanish/Italian; Hindi **not verified** among the 17 languages | [Rev calculator](https://www.rev.com/apps-and-tools/pricing-calculator) |
| 13 | Amberscript "€490 / 300 h annual" | Not confirmed; current ladder €19/5 h, €29/10 h, €49/25 h, PAYG €10/h | [Sonix on Amberscript](https://sonix.ai/resources/amberscript-pricing/) |
| 14 | CaptionHub "volume from $0.20/min" | Not reconfirmed; Enterprise **$3,565/month** published | [CaptionHub](https://www.captionhub.com/pricing-tiers) |
| 15 | Smartcat "$1,200/yr" | Possibly stale after the July-2026 four-tier restructure (up to ~$60K/yr) | [PricingSaaS](https://pricingsaas.com/companies/smartcat/diffs/2026W29) |
| 16 | Sonix PAYG only | Now Core $275/yr, Advanced $50/mo (20 h), Pro $80/mo (40 h) | [Sonix calculator](https://sonix.ai/transcription-cost-calculator) |
| 17 | AppTek "Omniscribe" | Product is **OmniCaption 300**; no "Omniscribe" found | [AppTek](https://www.apptek.ai/solutions/live-closed-captioning-appliance) |
| 18 | ZOO Digital at zooudigital.com | Domain typo; correct is **zoodigital.com** | [ZOO Digital](https://www.zoodigital.com) |
| 19 | Videolinq "$0.25/min captions" | $0.25/min is the rate "to use EDIT"; Videolinq's own pages contradict each other on whether automated captions are charged | [Videolinq](https://www.videolinq.com/marketing-capterra-closed-captioning?utm_videolinq=capterra) |
| 20 | GRT Captioning active (globalrealtimecaptioning.com) | Only a 2019 archived site found; treat as possibly inactive | [Wayback](https://webcf.waybackmachine.org/web/20190925184211/http://www.grtcaptioning.com) |
| 21 | Rate card: Live Caption $0.08/min, Live Text $0.05/min | **Underpriced** against every published live-caption price ($0.27–1.00/min) | This report, sections 9 and 14 |
| 22 | Rate card: ASR API $0.025/min | **3–15× supplier list prices**; defensible only on measured Indic accuracy | [Soniox](https://soniox.com/pricing); [Sarvam](https://docs.sarvam.ai/api/pricing) |
| 23 | Live translation COGS $0.012/target | Too low if cloud MT is used: Google NMT is about $0.018/target-minute | [Google Translate pricing](https://cloud.google.com/translate/pricing?authuser=0) |
| 24 | Indian OTT accessibility (draft): 6 months / 30% libraries in 12 months | **Final MIB guidelines (6-Feb-2026): 36 months, live content exempt, libraries "best effort"** | [MIB final PDF](https://mib.gov.in/sites/default/files/2026-02/finalized-accessibility-guidelines-for-ott-platforms_0.pdf); [Social Samosa](https://www.socialsamosa.com/industry-updates/mib-mandates-captions-audio-description-ott-platforms-11094126) |
| 25 | US ADA Title II deadline April 2026 | Moved by DOJ interim final rule to **26-Apr-2027** (≥50k population) and **26-Apr-2028** (smaller) | [DOJ IFR](https://www.ada.gov/assets/pdfs/2026-ifr.pdf) |

### 1.4 Five commercial decisions this report recommends

| Decision | Recommendation | Main evidence |
|---|---|---|
| Lead product | Live Caption + Live Translate (markets 1–2), with monitored live correction sold in market 3 | Live AI band $0.27–1.00/min; live hybrid anchors $0.60–1.47/min ([NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/); [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx)) |
| Lead segments (first 90 days) | Live events/AV partners, OTT library captioning for Indian languages, public bodies and universities | MIB OTT rules ([Social Samosa](https://www.socialsamosa.com/industry-updates/mib-mandates-captions-audio-description-ott-platforms-11094126)); ADA Title II re-procurement ([DOJ](https://www.ada.gov/assets/pdfs/2026-ifr.pdf)) |
| Broadcast | Sell only as a partner-encoder POC until 608/708 output is certified | Encoders are the gatekeeper (AI-Media 8,000+ installed encoders: [investorpa](https://investorpa.com/announcement/333519/)) |
| Studios | Subcontract technology + QC to NPFP/PLV vendors while getting TPN | Netflix rejects machine-only assets ([2016 card](https://lafibre.info/images/tv/201612_netflix_remuneration_traduction.pdf)) |
| Proof | Publish NER/WER per language before using any accuracy number | Competitor claims (98.9%, 99%, 95%+) are all self-measured ([AI-Media](https://www.ai-media.tv/lexi-asr/); [Rev](https://www.rev.com/services)) |

---

## 2. Global competitor list: 60 brands collapse to about 45 independent competitors

Several brands in the Phase 1 universe turn out to belong to other companies. Counting them once changes the picture:

- **Verbit** is a roll-up of five captioning and transcription brands.
- **3Play Media** owns Captionmax.
- **Iyuno** owns SDI Media and BTI.
- **Planetcast** now owns BroadStream and, through it, Screen Subtitling Systems.

Several ASR "competitors" are really suppliers to the competitors. Speechmatics, for example, powers Red Bee's live automatic subtitling, NCI's CaptionSentry and Screen Systems' live captioning ([Broadcast](https://www.broadcastnow.co.uk/tech/red-bee-media-creates-live-automatic-subtitling-system/5132784.article); [Speechmatics NCI](https://speechmatics.com/product/case-studies/nci)).

| # | Competitor (count once) | Owner / brands folded in | Category | Overlap with mSUBS | Status / note | Source |
|---|---|---|---|---|---|---|
| 1 | AI-Media (ASX: AIM) | LEXI suite, iCap, Alta, EEG encoders, ACS | Broadcast + enterprise live captions | Live, broadcast, translate, VOD | Active; FY26 ARR 36.0M (company-reported; currency probably AUD) | [LetsDataScience](https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61) |
| 2 | Verbit | VITAC, AST/CaptionSync, U.S. Captioning, Take Note, Take 1, cielo24 (per VHEAP doc) | AI + human captioning | Live, broadcast, VOD, education, legal | Active | [TV Technology](https://www.tvtechnology.com/news/verbit-acquires-vitac-captioning-provider); [PR Newswire](https://prnewswire.com/news-releases/verbit-acquires-us-captioning-company-an-industry-leading-closed-captioning-provider-for-national-tv-networks-301545412.html) |
| 3 | 3Play Media | Captionmax, National Captioning Canada | Accessibility captioning, AD, dubbing | VOD, live, human | Active | [Business Wire](https://businesswire.com/news/home/20220215005456/en/3Play-Media-Acquires-Captionmax) |
| 4 | ENCO Systems | enCaption, enTranslate, enSpeak, EN848, CloudCap | On-prem AI captions + encoder | Live, government, broadcast | Active | [ENCO datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf) |
| 5 | Red Bee Media | Ericsson-owned; Subito, ARC | Managed broadcast access services | Broadcast live subtitling | Active; post-2018 ownership not re-confirmed | [Ericsson](https://www.ericsson.com/en/press-releases/2018/1/ericsson-concludes-strategic-review-of-media-solutions-and-red-bee-media) |
| 6 | Planetcast (India) | BroadStream: VoCaption, Polistream, SubCaptioner, OASYS; Screen Subtitling Systems | Playout + encoder + AI captions | **Direct Indian broadcast rival** | Acquired 11-Sep-2026 | [Advanced Television](https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/) |
| 7 | Telestream | Stanza, Vantage Timed Text, Qualify, EDC | File-based captioning + QC | VOD, QC | Live insertion not verified | [Telestream brief](https://www.telestream.com/wp-content/uploads/2026/07/ai-caption-solution-brief.pdf) |
| 8 | VoiceInteraction | Audimus.Media | On-prem broadcast ASR | Live broadcast | Active | [TV Technology](https://www.tvtechnology.com/equipment/voiceinteraction-selects-deltacast-card-to-move-its-live-captioning-platform-to-ip) |
| 9 | AppTek | OmniCaption 300 | Broadcast ASR appliance / OEM | Live broadcast | Active | [AppTek](https://www.apptek.ai/cc-appliance) |
| 10 | National Captioning Institute | CaptionSentry, Lightning Captions | Human + ASR captioning | Live, education | Active | [Speechmatics NCI](https://speechmatics.com/product/case-studies/nci) |
| 11 | Aberdeen Broadcast Services | AberCap ASR, human captioning | Human + AI live captions | Live, broadcast, faith | Active | [Aberdeen](https://aberdeen.io/abercap-asr/) |
| 12 | Link Electronics | Orion/Gemini encoders, Voyavox, ACE-2000 | Encoders + ASR | Broadcast plumbing (possible partner) | Active | [TV Technology](https://www.tvtechnology.com/platform/broadcast/link-electronics-to-feature-new-real-time-speech-to-text-captioning-at-nrb-convention) |
| 13 | Digital Nirvana | Trance, MetadataIQ | VOD captioning / metadata | VOD, media ops | Live on-air not verified | [TV Technology](https://www.tvtechnology.com/the-wire-blog/digital-nirvana-introduces-trance) |
| 14 | SyncWords | Events, Broadcast, Live API, Vocalics | Live multilingual AI | Live translate, broadcast, OTT | Active | [SyncWords](https://www.syncwords.com/pricing/) |
| 15 | Wordly | Wordly AI Translation | Event AI interpretation | Live translate, events | Active | [Wordly](https://www.wordly.ai/pricing) |
| 16 | StreamText | AI auto-captioner, CART platform | Live text delivery | Live text | Active | [StreamText](https://streamtext.net/features-and-pricing/) |
| 17 | Videolinq | Live captions/translation | Live stream captioning | Live caption / translate | Active | [Videolinq help](https://intercom.help/videolinq/en/articles/4717628-do-you-provide-closed-captioning-service) |
| 18 | KUDO | AI Speech Translator + interpreter marketplace | Event AI + human interpretation | Live translate (voice) | Active | [KUDO](https://kudoway.com/pricing) |
| 19 | Interprefy | Interprefy AI, RSI | Event interpretation | Live translate | Active | [Interprefy FAQ](https://www.interprefy.com/faq) |
| 20 | Clevercast | Live AI speech translation | Streaming + AI | Live translate | Active | [Clevercast](https://www.clevercast.com/live-ai-speech-translations/) |
| 21 | spf.io | Live AI captions/translation | Events, faith | Live translate | Active | [spf.io](https://www.spf.io/solutions/conferences/) |
| 22 | Boostlingo | AI Pro, RSI network | Interpreting + AI | Live translate | Active | [Boostlingo](https://boostlingo.com/solutions/multilingual-events/ai-captioning/) |
| 23 | Streamlingo | AI translated hours | Events (low cost) | Live translate | Active (possible match for "Lingotion") | [Streamlingo](https://streamlingo.net/pricing) |
| 24 | Maestra | Live + VOD subtitles | Self-serve live/VOD | Live, VOD | Active; homepage now leads with meetings/events | [Maestra](https://maestra.ai/) |
| 25 | Rev | Rev.com, Rev.ai | Self-serve AI + human | VOD, API | Active | [Rev services](https://www.rev.com/services) |
| 26 | Happy Scribe | AI + human subtitles | Self-serve VOD | VOD | Active | [eesel](https://www.eesel.ai/blog/happyscribe-pricing) |
| 27 | Amberscript | AI + human | Self-serve VOD (EU) | VOD | Active | [Sonix on Amberscript](https://sonix.ai/resources/amberscript-pricing/) |
| 28 | Sonix | AI transcription | Self-serve VOD | VOD | Active | [Sonix](https://sonix.ai/transcription-cost-calculator) |
| 29 | Simon Says | AI transcription, on-prem option | Post-production | VOD | Active | [FlashCut](https://flashcut.dev/compare/simon-says) |
| 30 | Trint | AI transcription | Newsrooms | VOD | Active | [Sonix on Trint](https://sonix.ai/resources/trint-pricing/) |
| 31 | Descript / Kapwing / VEED | Editors with captions | Creator video editors | VOD (creator) | Active | [shade.inc](https://shade.inc/blog/descript-pricing-2026-plans-media-minutes-ai-credits-alternatives) |
| 32 | Checksub / Rask AI | AI subtitles + dubbing | Creator localization | VOD translate | Active | [Rask](https://www.rask.ai/pricing) |
| 33 | Amara | Subtitle editor + On Demand | Collaborative VOD | VOD | Active | [Amara](https://amara.org/subtitling-platform/) |
| 34 | CaptionHub | Transcribe/Translate/Publish, Timbra | Enterprise subtitle workflow | VOD, agencies | Active | [CaptionHub](https://www.captionhub.com/pricing-tiers) |
| 35 | Smartcat / Matesub (Translated) | TMS / subtitle editor | Localization platforms | VOD translate | Active | [PricingSaaS](https://pricingsaas.com/companies/smartcat/diffs/2026W29) |
| 36 | Iyuno | SDI Media, BTI Studios; CLOE | Global media localization | OTT/studio subtitles | Active | [PR Newswire](https://tools.prnewswire.com/en-us/live/20823/release/20260331EN24432) |
| 37 | ZOO Digital | ZOO India (Mumbai, Chennai) | OTT localization | OTT subtitles, India | Active; Chennai facility | [ZOO Chennai](https://www.zoodigital.com/news/zoo-digital-expands-operations-in-india-with-new-cutting-edge-chennai-facility/) |
| 38 | TransPerfect Media | Plint, MediaNEXT | Global localization | OTT subtitles | Active | [TransPerfect](https://www.transperfect.com/solutions/media/subtitling) |
| 39 | Deluxe / Pixelogic / Visual Data / Keywords | Studio localization | OTT/studio | Subtitles | Active | [Deluxe](https://www.bydeluxe.com/technology) |
| 40 | Prime Focus Technologies (India) | CLEAR Localize | Managed OTT localization | OTT, India | Active; 40,000+ hours/yr claimed | [Slator](https://tech.slator.com/how-prime-focus-technologies-localizes-over-40000-hours-of-media-content-annually/) |
| 41 | Indian AI language vendors | Sarvam, Gnani (Vachana), Reverie, Krutrim, Bhashini (Govt) | ASR / MT APIs | Supplier + API competitor | Active | [Sarvam](https://sarvam.ai/api-pricing); [Business Today](https://www.businesstoday.in/tech-today/news/story/gnaniai-launches-multilingual-speech-model-vachana-stt-as-india-pushes-sovereign-ai-516737-2026-02-18) |
| 42 | Indian creator subtitle tools | Captiq, IndianSubtitles, AutoCap, Dubverse | Low-price VOD subtitles | VOD (creator) | Active | [Captiq](https://www.captiq.io/); [IndianSubtitles](https://www.indiansubtitles.com/pricing/) |
| 43 | Indian court/legislature AI | TERES (Supreme Court), Adalat.AI (Kerala), Sansad Bhashini (Lok Sabha) | In-house / mandated tools | Courts, legislatures | Active | [Bar & Bench](https://www.barandbench.com/news/kerala-high-court-mandates-all-courts-in-state-to-adopt-ai-tool-to-record-witness-depositions) |
| 44 | Public-meeting platforms | Granicus/Swagit, CivicPlus, BoxCast, eScribe | Meeting streaming with captions | Public meetings | Active | [CivicPlus](https://www.civicplus.help/meetings-select/docs/closed-captioning-transcription-translation-overview) |
| 45 | Platform bundles (substitutes) | Microsoft Teams Premium, Zoom, Google Meet, Otter | Built-in meeting captions | Meetings | Active | [Teams Premium](https://www.microsoft.com/en-ww/microsoft-teams/premium) |
| 46 | Human CART/STTR providers | 121 Captions, MyClearText, Karasch, Viscardi, TPUSA, Paradigm, Complete Communication | Human live captioning | Live (accessibility) | Active | [121 Captions](https://www.121captions.com/selecting-your-ideal-live-video-captioning-service/live-captioning-services/) |
| 47 | Global ASR suppliers (not end-user competitors) | Speechmatics, Deepgram, AssemblyAI, Gladia, Soniox, Google, AWS, Azure, OpenAI, ElevenLabs (partial) | ASR infrastructure | Supplier / fallback | Active | [05 cost basis sources](https://docs.speechmatics.com/administration/plans) |
| — | Dotsub | — | VOD subtitles | — | **Closed 2023** | [Slator](https://tech.slator.com/?p=90082) |
| — | GRT Captioning, Aptent, Caption Tek, Comprompter, "Lingotion" | — | Human/legacy | — | Possibly inactive or not found; Not publicly verified | [Wayback GRT](https://webcf.waybackmachine.org/web/20190925184211/http://www.grtcaptioning.com) |

---

## 3. Feature matrix: integration and human backup separate the leaders, not the speech model

Legend: **V** = Verified on a vendor-owned page, help centre, datasheet or marketplace (seen as a search extract). **A** = Advertised in press or third-party material only. **NPV** = Not publicly verified. The mSUBS row is **company-supplied**.

| Company | Live STT / captions | Live translation (languages) | QR / browser audience | Broadcast insertion (608/708, Teletext) | IP / stream protocols | VOD subtitles & formats | Human layer | Indian languages | On-prem | API | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **mSUBS** (company-supplied) | Have | Have (count NPV) | NPV / to confirm | **Missing** | YouTube relay; SRT/HLS/MediaLive missing | Have (SRT/VTT, SDH/CC, QC, delivery packages) | Enterprise review + live review hold; desk capacity unconfirmed | Telugu 7.1% CER (internal test set; not comparable to public benchmarks yet); Hindi; code-switched | Desktop app; no on-prem server stated | Have | Infoesearch |
| AI-Media | V (LEXI Text) | V Alta up to 6/channel; LEXI 30–50 (conflict) | NPV | V CEA-708, OP-47/DVB Teletext | V SDI, 2110, SRT, MPEG-TS; RTMP via Falcon | V scc, srt, vtt, ttml, dfxp, stl | V human services (shrinking) | A Hindi in LEXI Translate; no Indian customer named | V (LEXI Local) | V | [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta); [AI-Media India](https://www.ai-media.tv/knowledge-hub/insights/automated-captions-indian-broadcasters/) |
| Verbit | V Captivate | NPV | A Venue QR (baseline) | V 608/708 via Wowza; A ENCO partnership | V RTMP with 608 | A Captivate Post | V VITAC/U.S. Captioning human | NPV | NPV | NPV | [Verbit × Wowza](https://verbit.ai/partners-integrations/wowza) |
| 3Play Media | V live auto + human | NPV | NPV | NPV | V YouTube live postback (baseline) | V 40+ integrations | V human-verified tiers | NPV | NPV | V | [3Play](https://www.3playmedia.com/Pricing-List/) |
| ENCO | V/A enCaption | A 50 langs auto-detect (IBC2026) | A enTranslate Mobile QR | V EN848: CEA-608-E/708-E, ST-334 | A CloudCap, Raptor | V sidecar files | Partner (VITAC) | NPV | A Sierra on-prem | NPV | [SVG](https://www.sportsvideo.org/2026/09/09/ibc-2026-enco-debuts-automatic-language-detection-and-voice-translation/) |
| Red Bee | V human + automatic | A multi-language | NPV | V managed | V managed | V ARC | V human (~99% target) | NPV | Managed | No | [Red Bee 2-pager](https://www.redbeemedia.com/app/uploads/2022/07/Red-Bee-Access-2-pager-1.pdf) |
| Planetcast / BroadStream | V VoCaption (2020 datasheet) | A 31 vs 50+ (conflict) | NPV | A Polistream encoder | V SDI/AES/line-in | A SubCaptioner | NPV | NPV | V standalone/playout | NPV | [IABM](https://theiabm.org/member-booth/broadstream-solutions-inc) |
| VoiceInteraction | A | A EN↔ES | NPV | A DVB-Teletext, DVB-Sub, ARIB | A ST 2110 | NPV | NPV | NPV | A | NPV | [TV Technology](https://www.tvtechnology.com/equipment/voiceinteraction-selects-deltacast-card-to-move-its-live-captioning-platform-to-ip) |
| AppTek | V appliance | NPV (same-language) | NPV | NPV | NPV | V srt, stl, scc | NPV | NPV | V appliance | V/OEM | [AppTek](https://www.apptek.ai/cc-appliance) |
| Aberdeen | V ASR via encoder | A EN/ES dual stream | A (baseline) | V via customer's encoder | NPV | NPV | V human writers (98% at 200 wpm) | NPV | No | NPV | [Aberdeen](https://aberdeen.io/ai-captioning-for-link-electronics-encoders/) |
| SyncWords | V/A | A 60+ live; 100+; 163 (conflict) | A QR web page | A EIA-608, DVB, Teletext (baseline) | A SRT, HLS, RTMP(S), CMAF; <2 s on SRT | A | A human CART add-on | A Hindi page | NPV | V Live API | [SyncWords broadcast](https://www.syncwords.com/solutions/broadcast/) |
| Wordly | V | A 60+ | A QR / link, no account | NPV | NPV | No | No | A Hindi | No | A APIs | [Wordly blog](https://www.wordly.ai/blog/translation-services-for-conferences) |
| StreamText | V | A 130+ | A browser viewer | A cloud encoding service | NPV | Transcript | Platform for human CART | NPV | No | NPV | [StreamText ASR](https://streamtext.net/automatic-captions/) |
| Videolinq | V | V up to 20 outputs per workflow | A QR | A CEA-608 (baseline) | V RTMP from Zoom | V 60+ VOD | No (customer's own) | NPV | No | NPV | [Videolinq help](https://intercom.help/videolinq/en/articles/4717628-do-you-provide-closed-captioning-service) |
| KUDO | A | A 70+, unlimited per hour | A no app/account | NPV | NPV | No | V human interpreter marketplace | NPV | No | NPV | [KUDO](https://kudo.ai/solutions/live-events-speech-translation/) |
| Interprefy | A | A 80+ | A QR / link | NPV | A 80+ platforms | No | V human RSI | NPV | No | NPV | [Interprefy captions](https://www.interprefy.com/solutions/multilingual-live-captions-and-subtitles) |
| Clevercast | V | V 8 languages per AI set | V on-site large screen | NPV | V streaming platform | No | No | NPV | No | NPV | [Clevercast](https://www.clevercast.com/pricing-plan-on-site/) |
| Maestra | V (baseline) | V (baseline) | V QR / link (baseline) | NPV | A OBS, vMix (baseline) | A | No | NPV | No | A (Premium) | [Maestra blog](https://maestra.ai/blogs/best-ai-subtitle-generators) |
| Rev | No live | No | No | No | No | V all formats per order; YouTube/Vimeo auto-pull | V human $1.99 | Hindi NPV | No | V Rev.ai | [Rev integrations](https://www.rev.com/resources/how-revs-most-popular-integrations-work) |
| Happy Scribe | No | No | No | No | No | A; SCC/STL/TTML NPV | V proofreading | A Hindi subtitling page | No | A | [Happy Scribe Hindi](https://www.happyscribe.com/professional-subtitling/hindi) |
| Sonix | No | No | No | No | No | V SRT, VTT, SCC, TTML, STL, DFXP, CAP | No | NPV | No | V | [Sonix exports](https://sonix.ai/features/automated-transcription/exports) |
| CaptionHub | A Timbra (baseline) | A | NPV | NPV | NPV | A | A linguist workflow | NPV | A VPC | A | [CaptionHub](https://www.captionhub.com/pricing-tiers) |
| ZOO / Iyuno / TransPerfect | No | No | No | No | No | V studio delivery | V linguists | V Indian sourcing (ZOO India, Pixelogic jobs) | No | Platform | [ZOO India](https://www.zoodigital.com/news/zoo-digital-launches-zoo-india) |
| Sarvam / Gnani / Reverie | API only | Sarvam translate in-call | No | No | A LiveKit plugin (Gnani) | No | No | V 22 (Sarvam); 10 + Hinglish (Gnani) | NPV | V | [Sarvam](https://www.sarvam.ai/speech-to-text); [LiveKit](https://docs.livekit.io/agents/models/stt/plugins/gnani/) |

**What the matrix means.** The vendors that win broadcast deals own or partner with the encoder: AI-Media's iCap and Alta, ENCO's EN848, and Link Electronics with Aberdeen. The vendors that win regulated work keep human captioners, as Verbit, Red Bee, NCI and 3Play do.

mSUBS's company-supplied strengths sit in columns where nobody else has published evidence: Indian-language accuracy, code-switched speech, live correction with a hold, and QC rule IDs. Its weaknesses sit in exactly the columns that gate broadcast and studio revenue: broadcast insertion, IP delivery and an on-prem option.

---

## 4. Website and product investigation: every site sells an outcome first and a feature list second

All sites were investigated through search extracts. Direct page loads of ai-media.tv, verbit.ai, 3playmedia.com, syncwords.com, wordly.ai, rev.com, happyscribe.com, amberscript.com, rask.ai, checksub.com and maestra.ai all failed under the session's network policy. Hero text below is the page title or heading as indexed, not the rendered page.

| Company | What the site sells first | Pricing transparency | Primary CTA | Trial / entry | Notable page architecture | Source |
|---|---|---|---|---|---|---|
| SyncWords | "Make every live moment speak every language"; one feed in, every audience out | Published PAYG $30/hr and annual tiers | "Book a meeting" (DPP London banner) | Per-event pricing, no annual commitment | /solutions/broadcast, /news, /live-shopping, /products/events | [SyncWords](https://syncwords.com) |
| AI-Media | "AI-Powered Broadcast Captioning Solutions"; LEXI accuracy 98.9% | Partial: LEXI Recorded from $0.20/min, LEXI Voice $30/hr | Demo / Cloud Services portal | LEXI Translate free 10-hour trial | /industry/broadcast, /industry/events, /lexi-asr | [AI-Media](https://ai-media.tv/industry/broadcast/); [LEXI Translate](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf) |
| Verbit | Transcription, captioning and AI insights platform; Title II compliance | Self-service "from $0.15/min"; enterprise quote | "Start Your Free Trial" / "Contact us" | 5-day trial; free 30-minute file | /self-service/vertical/*, /title-ii-webinar-series | [Verbit self-service](https://verbit.ai/self-service) |
| 3Play Media | Accessibility platform; 99% accuracy for legal standards | Public price list (per minute) | Demo library | Free trial (Capterra, third-party) | /resources/industry-studies, State of ASR | [3Play demos](https://www.3playmedia.com/demos/) |
| Wordly | All languages for one price; no attendee account | Entry pack only ($1,500/10 h) | Buy pack / sales | Not publicly verified | Cvent marketplace, Zoom/Teams apps | [Wordly](https://www.wordly.ai/pricing) |
| ENCO | "Accurate. Secure. Proven" (baseline) | None | Demo request | Demo licence | Product pages per product | [ENCO](https://enco.com/products/docaption) |
| Rev | "Transcripts, Captions, and Subtitles — Done Right"; 95%+ AI guaranteed | Fully published | Order / start free | 45 free AI min/month | Service pages + calculator | [Rev services](https://www.rev.com/services) |
| Happy Scribe | Free subtitle generator, no card | Published tiers | "Get started free" | Free trial, card-free | Programmatic language-pair pages | [Happy Scribe](https://www.happyscribe.com/create-romanian-subtitles-for-english-video) |
| Maestra | "AI Translation & Interpretation for Meetings and Events" | Published plans | Free trial | 1 watermarked minute | Pivot from VOD to live | [Maestra](https://maestra.ai/) |
| CaptionHub | "AI-Powered Subtitling Platform"; "Transcribe. Translate. Publish." | Creator $2.50/min; Enterprise $3,565/mo | Sales | No subscription on Creator | Tiered pricing page | [CaptionHub](https://www.captionhub.com/pricing-tiers) |
| Captiq / AutoCap / IndianSubtitles | "Hindi & Indian Languages", "Hinglish", "Desi Captions" | Published INR | Sign up free | Daily quota / 30 free min | Creator landing pages | [AutoCap](https://www.autocap.in/) |
| ZOO Digital | Credentials: Prime Video PFV, Netflix NPFP, Apple aggregator | Quote | Contact | None | Locations pages (Chennai) | [ZOO](https://www.zoodigital.com) |

**Product investigation findings.**

**Price visibility.** It splits the market into self-serve and sales-led vendors.
- Self-serve vendors publish everything.
- Live and broadcast vendors publish only entry points. The exceptions are SyncWords, StreamText, Aberdeen and 3Play, which publish real rates.
- Third-party commentary notes that with KUDO "a team cannot buy and start the same day without a sales conversation" ([Maestra on KUDO](https://maestra.ai/blogs/kudo-alternatives)). That is friction mSUBS can remove.

**Language counts.** Counts are inflated and inconsistent:

| Vendor | Language-count claims found |
|---|---|
| SyncWords | 60+, 100+ and 163 |
| ENCO | 34, 46 and 50 |
| BroadStream | 31 and 50+ |

([SyncWords](https://www.syncwords.com/products/automated-captions); [ENCO blog](https://www.enco.com/blog/foreign-language-captions-add-value-to-local-tv-content)). A short list of languages with measured accuracy would read as more credible than another "100+".

**India.** No global competitor site found leads with Indian languages. AI-Media publishes one India-broadcaster article citing 63M Deaf or hard-of-hearing people, but names no Indian customer ([AI-Media](https://www.ai-media.tv/knowledge-hub/insights/automated-captions-indian-broadcasters/)).

---

## 5. Hands-on product testing: none was performed

**No competitor accounts were created and no audio or video was uploaded. No trial, quote request or signup was made, in this round or in Phase 1.** Everything in this report about how products behave comes from public pages, help centres, datasheets, marketplace listings, press and procurement documents. All of it was seen as search-engine extracts, because direct page fetches were blocked. Nothing here is a measured latency, accuracy or usability result. The table records only what public material says about the first-use journey.

| Vendor | Publicly described first-use journey | Card required | Source |
|---|---|---|---|
| Rev | Free tier 45 AI min/month; YouTube/Vimeo Auto Pull charges card on file | Not established | [Rev order](https://www.rev.com/order) |
| Sonix | 30 minutes free | No card (stated) | [Sonix](https://sonix.ai/features/automated-subtitles) |
| Verbit self-service | 5-day trial; free 30-minute file | Not established | [Verbit](https://verbit.ai/self-service) |
| Maestra | 1 minute of subtitles with watermark; export needs signup; live transcript "no download, no account" (baseline) | Not established | [Maestra blog](https://maestra.ai/blogs/best-ai-subtitle-generators) |
| Trint | 7 days, 3 files, first 5 minutes of each | Not established | [Sonix on Trint](https://sonix.ai/resources/trint-pricing/) |
| Amberscript | Conflicting: 10 free minutes vs immediate payment prompt | Conflicting | [bestreviews](https://bestreviews.net/amberscript-reviews/) |
| AI-Media LEXI Translate | Free 10-hour trial | Not established | [LEXI Translate](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf) |
| Boostlingo AI Pro | "Basic" 1 hour free | Not established | [Boostlingo](https://boostlingo.com/solutions/multilingual-events/ai-captioning/) |
| Wordly | Zoom app requires a linked Wordly account "with available minutes" | Purchase first | [Wordly help](https://help.wordly.ai/zoom/getting-started/installation) |
| Teams Premium | One-month free trial (third-party) | Not established | [Livelingo](https://www.livelingo.io/guides/teams-meeting-translation) |
| IndianSubtitles / Captiq | 30 free minutes / daily free quota | Not established | [IndianSubtitles](https://www.indiansubtitles.com/pricing/) |

**Recommended next step (not performed).** Run the bake-off the baseline proposed: 50–100 minutes of identical audio in English, Hindi, Telugu, Tamil and code-switched speech, across 8–10 vendors. Measure WER/NER, p50/p95 latency, diarization and human edit time. This is the single most valuable piece of evidence mSUBS can create.

---

## 6. Social media and marketing intelligence: trade shows, compliance webinars and LinkedIn carry the enterprise funnel

No ad-library data was collected; the Google, LinkedIn and Meta ad libraries were unreachable. Follower counts are Phase 1 snapshots from 27-Nov-2026 and were not re-checked. No campaign performance figures exist publicly, and none are inferred.

| Competitor | Social channels (snapshot) | 2026 campaigns, events and lead magnets | Partner / channel model | Source |
|---|---|---|---|---|
| 3Play Media | LinkedIn 10.3k; YouTube 1.65k subs, 327 videos (baseline) | State of Captioning (latest found 2024), State of ASR 2025 + webinar; IBC 2026 dubbing campaign | Alliance, Reseller, Tech partners; 40+ integrations | [SOC 2024](https://go.3playmedia.com/soc-2024); [3Play partners](https://www.3playmedia.com/company/partners-program/) |
| Verbit | LinkedIn 29.0k (baseline) | NAB 2026 suite meetings; InfoComm 2026; CSUN; ADA Title II webinar series ("Campus Complete") | Microsoft marketplace; Carahsoft/GSA | [Verbit NAB 2026](https://info.verbit.ai/nab-2026); [Title II series](https://verbit.ai/title-ii-webinar-series/) |
| AI-Media | Not visible | NAB 2026 encoder launch (Hardware-as-a-Subscription; 3 months free at NAB); IBC 2026; ISE 2026; BroadcastAsia | Channel partner, LEXI Preferred Partner, tech partner (Grass Valley AMPP, PlayBox Neo), rental (AVE) | [GlobeNewswire](https://www.globenewswire.com/de/news-release/2026/04/14/3273612/0/en/AI-Media-Unveils-LEXI-Text-Encoder-and-LEXI-Voice-Encoder-in-Major-Product-Milestone-at-NAB-2026.html); [AI-Media partners](https://www.ai-media.tv/company/become-a-partner/channel-partner) |
| SyncWords | LinkedIn 2.1k (baseline) | NAB 2026 inside Ant Media's booth, plus AWS/Ateme/Bitmovin booths; DPP London; "Dub it, Sub it, Bank it" webinar | DeepL and AWS co-marketing | [SyncWords NAB](https://www.syncwords.com/blog/syncwords-nab-2026); [AWS blog](https://aws.amazon.com/blogs/media/multi-language-automatic-captions-and-audio-dubbing-made-possible-for-live-events-with-aws-media-services-and-syncwords) |
| Wordly | Not visible | Cvent marketplace; claims 4,000+ customers in 120 countries | Referral + reseller tiers; partners Encore, Freeman, Welocalize | [Wordly partners](https://www.wordly.ai/partner-program) |
| KUDO | Not visible | Language partner at ISE 2026, Digital Enterprise Show, Sports World Congress, LocWorld | AV-integrator reseller programme | [KUDO ISE](https://kudo.ai/newsroom/press-release/kudo-technology-partner-ise-2026/) |
| ENCO | Not visible | Supplied live captions and voice translation at NAB Show New York 2026; IBC2026; ISE 2026 | Tightrope/Cablecast OEM, VITAC | [SVG](https://sportsvideo.org/2026/11/10/enco-provides-live-captioning-and-voice-translation-at-nab-show-new-york) |
| Speechmatics | YouTube 2.22k subs, 256 videos (baseline) | Developer tutorials | AI-Media upstream partnership | [AI-Media x Speechmatics](https://www.ai-media.tv/knowledge-hub/insights/ai-media-and-speechmatics-announce-strategic-partnership-to-evolve-captioning-and-language-services-technologies/) |
| Happy Scribe | Not visible | Programmatic SEO; AppSumo | Affiliate up to 30% recurring, 60-day cookie | [Happy Scribe affiliate](https://happyscribe.com/affiliate) |
| Amberscript | Not visible | Referral 10% off for both parties | Awin affiliate (15% or 30%, conflicting) | [Amberscript](https://www.amberscript.com/en/affiliate-program/) |
| Rev | Not visible | Affiliate dashboard | $20–40 per order (third-party, conflicting) | [Rev blog](https://www.rev.com/blog/?p=8279) |
| BoxCast / Granicus | Not visible | ADA Title II 2027/2028 deadline content | Platform bundle | [BoxCast](https://www.boxcast.com/blog/how-to-comply-with-ada-title-ii-captioning-requirements) |

**Marketing intelligence takeaways.**

**Regulation is the strongest campaign hook of 2026.** Verbit's whole webinar series hangs on ADA Title II. BoxCast markets straight at the 2027 and 2028 deadlines. 3Play's own survey says **55% of automatic live-caption users cite inaccuracy as their top challenge** ([3Play SOC 2024](https://go.3playmedia.com/hubfs/WP%20PDFs/2024%20State%20of%20Captioning%20Report%20by%203Play%20Media_Remediated.pdf)). That figure argues directly for mSUBS's hybrid desk. Re-check it against the PDF before quoting.

**Partner booths are the low-cost trade-show model.** Verbit used a hotel suite, and SyncWords exhibited inside a partner's booth.

**The research report is the lead magnet nobody holds for India.** 3Play owns "State of ASR" for English. No competitor publishes an Indian-language equivalent.

---

## 7. Competitor USPs and exact marketing quotations

Every quote below is short and was **taken from search-engine extracts**; none was seen on the rendered page. Rows marked "baseline" were carried forward from the Phase 1 workbook (27-Nov-2026) and were not re-checked. Spot-check every line before public use.

| Company | Product | Quote | URL | Core USP | Customer benefit | Marketing angle | Extract flag |
|---|---|---|---|---|---|---|---|
| SyncWords | Homepage | "Make every live moment speak every language" | https://syncwords.com | Live multilingual reach | New audiences, live | Outcome-first | Search extract |
| SyncWords | Homepage | "One feed in, every audience out." | https://syncwords.com | Fits the existing stack | Low integration risk | No rip-and-replace | Search extract |
| SyncWords | Events | "No transcoding. No demand to replace the vendors you already trust." | https://www.syncwords.com/products/events/ | Stack-neutral | No migration | Risk reversal | Baseline |
| SyncWords | Pricing | "pay as you go at $30/hour, or pre-pay an annual subscription to scale your rate down" | https://www.syncwords.com/pricing/ | Transparent rate | Budget certainty | Price transparency | Search extract |
| Wordly | Platform | "over 60 languages and 4 products for one fixed price" | https://www.wordly.ai/translation-software | All languages, one price | Predictable event budget | Bundling | Search extract |
| Wordly | Blog | "Attendees join a live session in seconds by scanning a QR code or opening a link, with no Wordly account needed." | https://www.wordly.ai/blog/translation-services-for-conferences | Zero attendee friction | Easy adoption | Friction removal | Search extract |
| KUDO | Homepage | "Unlimited languages per hour" | https://kudo.ai/ (via translated page) | All-language AI | Scale languages freely | Bundling | Search extract (via translated page) |
| AI-Media | LEXI toolkit | "consistently over 98.9% accuracy" | https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit | Accuracy number | Compliance confidence | Quantified proof (self-measured) | Search extract |
| AI-Media | Captioning | "Avoid captioning management headaches with AI-Media's dedicated human services." | https://www.ai-media.tv/captioning | Managed human service | Less internal effort | Outsourcing | Search extract |
| AI-Media | Alta | "Up to 6 languages can be supported on one Alta channel" | https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta | Multilingual broadcast | Fewer encoders | Engineering efficiency | Search extract |
| Verbit | Captivate | "tailor-made for the broadcast media market" | https://get.verbit.ai/captivate | Broadcast-specific ASR | Fit for FCC workflows | Specialisation | Search extract |
| Verbit | LinkedIn | "AI-powered and human-backed transcription, captions & more" | https://www.linkedin.com/company/verbit-ai/ | Hybrid AI + human | Quality assurance | Hybrid trust | Baseline |
| Verbit | Self-service | "AI captioning starting at just $0.15 per minute" | https://verbit.ai/self-service | Low entry price | Cheap trial | Price anchor | Search extract |
| 3Play Media | LinkedIn | "Where Innovation Meets Media Accessibility" | https://www.linkedin.com/company/3play-media/ | Category owner | One accessibility vendor | Category leadership | Baseline |
| Rev | Services | "Transcripts, Captions, and Subtitles — Done Right" | https://www.rev.com/services | Quality + simplicity | Trust | Reliability | Search extract |
| Rev | AI captions | "95+% accuracy in five minutes or less" | https://www.rev.com/services/ai-captions | Speed + accuracy | Fast turnaround | Quantified speed | Baseline |
| ENCO | enCaption | "Accurate. Secure. Proven" | https://www.enco.com/products/encaption | Trust and security | Procurement safety | Risk reduction | Baseline |
| CaptionHub | Platform | "Transcribe. Translate. Publish." | https://www.captionhub.com/ | End-to-end workflow | One tool | Simplicity | Baseline |
| Clevercast | AI translation | "AI captions come free with AI speech translation" | https://www.clevercast.com/live-ai-speech-translations/ | Bundle | Captions at no extra cost | Bundling | Search extract |
| StreamText | ASR | "Realtime Translation into 130+ Languages" | https://streamtext.net/automatic-captions/ | Language breadth | Reach | Breadth claim | Search extract |
| 121 Captions | Education | "captioning word for word with only a 1 second time lag" | https://www.121captions.com/captioning-services-what-we-do/captions-for-education/ | Human verbatim, low lag | Accessibility-grade | Human quality | Search extract |
| Aberdeen | Link encoders | "98%+ Accuracy, Low Latency, $40/hr." | https://aberdeen.io/ai-captioning-for-link-electronics-encoders/ | Uses existing encoder; priced | No new hardware | Price + compatibility | Search extract |
| Happy Scribe | Generator | "free to try… no credit card required" | https://www.happyscribe.com/subtitle-generator?locale=es | Free trial | No risk | Product-led | Search extract |
| Maestra | Live help | "No download, no account is required to try." | https://help.maestra.ai/live/transcription | Zero-friction trial | Instant use | Product-led | Baseline |
| Microsoft | Teams Premium | "AI-powered translation from 40 spoken languages" | https://www.microsoft.com/en-us/microsoft-365/blog/?p=269059 | Bundled in Teams | No extra vendor | Platform bundle | Search extract |
| Iyuno | CLOE | keeps "human expertise central" | https://tools.prnewswire.com/en-us/live/20823/release/20260331EN24432 | AI + human localisation | Studio-grade quality | Hybrid | Search extract |
| ZOO Digital | Results | "a structural growth market for media localisation" | https://www.investegate.co.uk/announcement/rns/zoo-digital-group--zoo/final-results/9694694 | Scale localisation | Capacity | Investor framing | Search extract (secondary) |
| Captiq | Homepage | "AI Video Caption Generator for Hindi & Indian Languages" | https://www.captiq.io/ | Indian languages, cheap | Low price | Local language | Search extract (title) |
| AutoCap | Homepage | "Hinglish & Indian Language Auto Caption Generator" | https://www.autocap.in/ | Hinglish | Creator fit | Local language | Search extract (title) |

The quotes show three positioning territories already occupied:

| Territory | Who holds it |
|---|---|
| Live multilingual reach | SyncWords, Wordly |
| Quantified accuracy | AI-Media, Rev |
| Hybrid trust | Verbit, Iyuno |

"Indian languages" is held only at the creator price point (Captiq, AutoCap). **The professional, QC-grade Indian-language position is unclaimed.**


---

## 8. Competitor pricing database

**Every row is labelled LIVE or RECORDED in its section heading and Service column; never compare across the two.**

**Separating published prices from estimates.** "Published price" is the figure as found. "Effective price per minute" is this report's conversion: hourly rate ÷ 60, or package ÷ allowance with the allowance fully used. Subscription prices are labelled as subscriptions. Public-contract rates are labelled "contract"; they are negotiated prices paid by named buyers, not list prices. Every row was verified as a **search extract on 29-Nov-2026** unless marked otherwise, and none was read on the live page. ASR and MT supplier rows are included because they set mSUBS's cost floor. They are not comparable with end-user caption prices.

### 8.1 LIVE: captions, translation, CART and public-meeting services (every row is a live rate)

| Company | Product | Service | AI/Human | Pricing model | Published price | Effective price per minute | Minimum commitment | Currency | Source | Verified date |
|---|---|---|---|---|---|---|---|---|---|---|
| StreamText | AI auto-captioner | Live captions to browser | AI | Per minute | $0.25 ASR + $0.02 audio = $0.27/min | 0.27 | Not publicly verified | USD | [StreamText support](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing) | 29-Nov-2026 |
| StreamText | CART text platform | Text delivery only (excl. captioner) | Platform | Per minute, tiered | $0.09 → $0.06/min (50,000+ min/mo) | 0.06–0.09 + captioner | Volume tiers | USD | [StreamText](https://streamtext.net/features-and-pricing/) | 29-Nov-2026 |
| 3Play Media | Live Auto Captioning | Live captions | AI | Per minute (list) | $0.60/min | 0.60 | Not publicly verified | USD | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) | 29-Nov-2026 |
| 3Play Media | Live Professional Captioning | Live captions | Human | Per minute + prep fee (list) | $2.50/min | 2.50 + prep | Prep fee | USD | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) | 29-Nov-2026 |
| 3Play Media | Live human (Minnesota) | Live captions | Human | Contract | $2.30/min | 2.30 | Contract | USD | [MN cost data](https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf) | 29-Nov-2026 |
| 3Play Media | Live human (Harvard) | Live captions | Human | Contract | $1.70/min | 1.70 | Contract | USD | [3Play Harvard](https://www.3playmedia.com/harvard/) | 29-Nov-2026 |
| 3Play Media | Live caption correction (NC State) | Human correcting AI live | Hybrid | Contract | $0.60/min | 0.60 | Contract | USD | [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/) | 29-Nov-2026 |
| Aberdeen | AberCap ASR | Live captions via encoder | AI | Per hour | $20–40/hr | 0.33–0.67 | Volume/features | USD | [Aberdeen](https://aberdeen.io/abercap-asr/) | 29-Nov-2026 |
| Aberdeen | ASR via Link encoders | Live broadcast captions | AI | Per hour | $40/hr | 0.67 | Not publicly verified | USD | [Aberdeen Link](https://aberdeen.io/ai-captioning-for-link-electronics-encoders/) | 29-Nov-2026 |
| AI-Media | LEXI Text | Live AI captions | AI | Subscription (portal) | Not publicly disclosed | Not publicly verified | Subscription | USD | [LEXI Text one-pager](https://www.ai-media.tv/wp-content/uploads/LEXI_Text_OnePager-4.pdf) | 29-Nov-2026 |
| AI-Media | LEXI Voice | Live AI voice translation | AI | Per hour per language | $30/hr per language + active LEXI subscription | 0.50 per language | LEXI subscription | USD | [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/) | 29-Nov-2026 |
| AI-Media | LEXI Translate | Live translated captions | AI | Per hour | "affordable per-hour rates"; free 10-hour trial | Not publicly verified | No monthly minimum | USD | [LEXI Translate](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf) | 29-Nov-2026 |
| AI-Media | LEXI remote transcription (WA State) | Live transcription | AI | Contract (Feb-2026) | $93.14 first hour | 1.55 | Contract | USD | [WA DES](https://apps.des.wa.gov/contracting/15422p2.26_AIMedia.pdf) | 29-Nov-2026 |
| AI-Media / ACS | CART (NC State; WA SBCTC) | Live captions | Human | Contract | $65/hr; $79 remote, $150 onsite | 1.08; 1.32; 2.50 | Contract | USD | [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/); [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx) | 29-Nov-2026 |
| AI-Media | Ai-Live | Live captions + translation | Human | Per hour | $89/hr; +$25/hr per extra language | 1.48 (+0.42/lang) | 1 hr, 30-min increments | USD | [vheap.org (third-party)](https://vheap.org/ai-media/) | Undated schedule |
| Verbit | Remote CART (WA SBCTC) | Live captions | Human | Contract | ≈$135/hr | 2.25 | Contract | USD | [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx) | 29-Nov-2026 |
| Verbit | AI + human remote (WA SBCTC) | Live captions | Hybrid | Contract | $88.20/hr | 1.47 | Contract | USD | [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx) | 29-Nov-2026 |
| Verbit | Live English captioning (VHEAP/UVA) | Live captions | AI/hybrid (tier unstated) | Contract, tiered | $0.75 → $0.67/min | 0.67–0.75 | Contract | USD | [VHEAP amendment](https://vheap.org/wp-content/uploads/2024/11/Amendment_001-Verbit_final.pdf) | 29-Nov-2026 |
| Verbit | Iowa State contract | Captioning (type not visible) | Unconfirmed | Contract | $66/hr | 1.10 | Term ended 30-Jun-2026 | USD | [ISU](https://www.procurement.iastate.edu/contract/verbit) | 29-Nov-2026 |
| Verbit | Captivate (broadcast) | Live broadcast captions | AI | Quote | Not publicly disclosed | Not publicly verified | Quote | USD | [Verbit](https://get.verbit.ai/captivate) | 29-Nov-2026 |
| SyncWords | PAYG | Live captions/subtitles/dubs | AI | Per hour per language per output | $30/hr | 0.50 per output | None | USD | [SyncWords pricing](https://www.syncwords.com/pricing/) | 29-Nov-2026 |
| SyncWords | Standard annual | Same | AI | Annual prepay | 60 h/yr at $27/hr = $1,620 | 0.45 per output | $1,620/yr | USD | [SyncWords pricing](https://www.syncwords.com/pricing/) | 29-Nov-2026 |
| SyncWords | 500 h/yr tier | Same | AI | Annual prepay | $22.50/hr | 0.375 per output | 500 h/yr | USD | [SyncWords pricing](https://www.syncwords.com/pricing/) | 29-Nov-2026 |
| Wordly | Starter pack | Live translation, all languages | AI | Hour pack | ~$1,500 / 10 h, valid 12 months | 2.50 (all languages) | 10-hour pack | USD | [Wordly pricing](https://www.wordly.ai/pricing) | 29-Nov-2026 |
| Wordly | Pro / Corporate / Enterprise | Same | AI | Hour packs (25–500+ h) | Not publicly disclosed | Not publicly verified | Pack | USD | [Lingou review](https://lingou.de/en/blog/wordly-review) | 29-Nov-2026 |
| Clevercast | AI hours | Live speech translation + captions (8 languages per set) | AI | Per hour | €120/hr per set of 8 AI languages | €2.00 | Not publicly verified | EUR | [Clevercast](https://www.clevercast.com/live-ai-speech-translations/) | Page ~700 days old |
| Clevercast | On-site plan | Large-screen live transcript/translation | AI | 30-day plan | €490 incl. 5 AI h; extra €100/h | €1.63–1.67 | €490 | EUR | [Clevercast on-site](https://www.clevercast.com/pricing-plan-on-site/) | 29-Nov-2026 |
| Clevercast | Single-language webinar | Live captions | AI | Per hour | €60/hr extra AI | €1.00 | 2 h per order | EUR | [Clevercast SL webinar](https://www.clevercast.com/pricing-sl-webinar/) | 29-Nov-2026 |
| Clevercast | Single-language enterprise | Live captions | AI | 30-day plan + overuse | from €190/30 days; overuse €90/h | €1.50 overuse | €190 | EUR | [Clevercast SL enterprise](https://www.clevercast.com/pricing-sl-enterprise/) | 29-Nov-2026 |
| Videolinq | EDIT | Live/VOD captions | AI + customer editor | Per minute | $0.25/min ($15/h) | 0.25 (scope unclear) | Volume on request | USD | [Videolinq](https://www.videolinq.com/marketing-capterra-closed-captioning?utm_videolinq=capterra) | 29-Nov-2026 |
| Streamlingo | PAYG | Live AI translation | AI | Per AI-translated hour | €22/hr; €330/15 h; 50 listeners free per language | €0.37 per language | None | EUR | [Streamlingo](https://streamlingo.net/pricing) | 29-Nov-2026 |
| spf.io | Conferences | Live captions/translation | AI | Subscription | from $199/month; faith plans from $1,200/yr | Not publicly verified | Monthly/annual | USD | [spf.io](https://www.spf.io/solutions/conferences/) | 29-Nov-2026 |
| Live Caption AI | Professional | Live captions to phones via QR | AI | Subscription | $19.99/mo incl. 8 h/mo translation | ~0.04 at full use | Monthly | USD | [Live Caption AI](https://next.livecaptionai.com/pricing) | 29-Nov-2026 |
| MyClearText | AI / human | Live captions | AI / Human | Per hour | AI from £40/h; human from £175/h | £0.67 / £2.92 | Not publicly verified | GBP | [MyClearText](https://www.mycleartext.com/) | Page possibly ~4 years old |
| KUDO / Interprefy / Boostlingo | AI speech translation | Live translation | AI (+human) | PAYG / annual / quote | Not publicly disclosed (Boostlingo: 1 h free) | Not publicly verified | Sales-led | USD | [KUDO](https://kudoway.com/pricing); [Interprefy](https://www.interprefy.com/faq) | 29-Nov-2026 |
| Microsoft | Teams Premium | Live translated captions (meetings) | AI | Per user per month (annual) | $10.00/user/mo | ~0 marginal | Annual | USD | [Teams Premium](https://www.microsoft.com/en-ww/microsoft-teams/premium) | 29-Nov-2026 |
| Zoom | Translated captions | Meetings | AI | Add-on per user | $5/user/mo; included in Business Plus/Enterprise (third-party) | ~0 marginal | Monthly | USD | [Inclutra](https://www.inclutra.com/knowledge/zoom-translated-captions/) | 29-Nov-2026 |
| Otter.ai | Pro | Meeting transcription | AI | Subscription | $16.99/mo or $8.33/mo annual (1,200 min) | ~0.007 | Monthly/annual | USD | [Castmagic (third-party)](https://www.castmagic.io/blog/otter-ai-pricing) | 29-Nov-2026 |
| Granicus | AI captions + staff review (Elko County) | Public-meeting captions | AI | Contract | $15,000/yr for 250 h | ≈1.00 | 3-year deal | USD | [Citizen Portal](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility) | 2026 |
| Granicus | Captioning (Sauk County) | Public-meeting captions | Human (older) | Prepaid per meeting-hour | $130/hr | 2.17 | Prepaid hours | USD | [Sauk County](https://www.co.sauk.wi.us/node/87541) | c. 2019 |
| Swagit (Granicus) | CaptionLive EN + ES | Board meetings | Human-assisted | Per meeting | $750 per additional meeting | n/a | Per meeting | USD | [Swagit quote](https://www.boarddocs.com/ca/conejo/Board.nsf/files/CXEV2P7EA7D3/$file/Swagit%20-%20Granicus%20Quote%20-%209_27_2022.pdf) | 2022 |
| BoxCast | Advanced plan | Captioned streaming | AI | Subscription | $109–249/mo; "unlimited" captions (vendor claim) | ~0 marginal | Monthly | USD | [G2 BoxCast](https://www.g2.com/products/boxcast/pricing) | 29-Nov-2026 |
| eScribe | Livestreaming (Clarksville, IN) | Meetings incl. unlimited captioning | AI | Contract | $41,279 over 26 months | n/a | 26 months | USD | [Citizen Portal](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions) | 2026 |
| CivicPlus | Meetings captioning | Machine, live and human captions | AI/Human | Per minute (in-product) | Not publicly disclosed | Not publicly verified | Platform contract | USD | [CivicPlus help](https://www.civicplus.help/meetings-select/docs/closed-captioning-transcription-translation-overview) | 29-Nov-2026 |
| TPUSA | City of Los Angeles | Council captioning | Human | Contract (recommended) | $120/hr; $675k 3-yr ceiling | 2.00 | 1-hr minimum | USD | [LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf) | Jul-2025 |
| AST (Verbit) | Maine statewide | Remote CART | Human | Contract | $130/hr; $180 ES/FR | 2.17; 3.00 | Not stated | USD | [Maine AST](https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/inline-files/AST%20BP54_IT%20for%20CART%20pricing.pdf) | c. 2024 |
| Viscardi Center | Minnesota | CART | Human | Contract | $136/hr remote; on-site $175.50/hr | 2.27; 2.93 | 3-hr on-site minimum ($526.50) | USD | [MN Viscardi](https://mn.gov/admin/assets/Cost%20Data%20Viscardi%20Center_tcm36-569458.pdf) | 29-Nov-2026 |
| Karasch | UConn | Remote CART | Human | Contract | $93/hr | 1.55 | Contract | USD | [UConn](https://purchasing-procurement.media.uconn.edu/wp-content/uploads/sites/49/gravity_forms/9-29f2a33b0ee54b7f9e538e8d4dccd0a5/2023/04/Contract-Award-Karasch-Associates-Professional-Services-for-the-Deaf-and-HoH.pdf) | 2023 award |
| Multiple | Massachusetts MCD08 | CART | Human | Contract tiers | $108–147/hr + $65 prep + $10/hr remote | 1.80–2.45 | Statewide contract | USD | [Mass MCD08](https://www.mass.gov/doc/mcd08-cart-captioning-rates/download) | 29-Nov-2026 |
| VZP Digital | Washington State 15422 | Remote real-time / post-production | Human | Contract | $101.18/hr; $90.23/hr | 1.69; 1.50 | Contract | USD | [WA DES](https://apps.des.wa.gov/contracting/15422p_VZP.pdf) | 6-Dec-2024 |
| UK STTR (Access to Work table) | Palantypist STTR | Live captions | Human | Per hour | ≈£120/hr (low confidence) | ≈£2.00 | Not stated | GBP | [CDN AtW](https://creativediversitynetwork.com/wp-content/uploads/2025/03/AtW-CDN-ATW-Rates-of-Pay.pdf) | Mar-2025 |

### 8.2 RECORDED (VOD): transcription, captions and subtitles (no row here is a live rate)

| Company | Product | Service | AI/Human | Pricing model | Published price | Effective price per minute | Minimum commitment | Currency | Source | Verified date |
|---|---|---|---|---|---|---|---|---|---|---|
| Rev | AI captions | VOD captions | AI | PAYG | $0.25/min; 45 free AI min/mo | 0.25 | None | USD | [Rev order](https://www.rev.com/order) | 29-Nov-2026 |
| Rev | Human captions | VOD captions | Human | PAYG | $1.99/min (99%+ claimed) | 1.99 | None | USD | [Rev services](https://www.rev.com/services) | 29-Nov-2026 |
| Rev | Global Subtitles | Translated subtitles | Human | Per minute by language | $6.49 (ES/IT) – $15.99 (JA/KO); 17 languages | 6.49–15.99 | None | USD | [Rev calculator](https://www.rev.com/apps-and-tools/pricing-calculator) | 29-Nov-2026 |
| Rev | Essentials / Pro | AI subscription | AI | Per seat per month | $29.99 (5,000 min); Pro $47.99 (up to 10,000 min) | 0.005–0.006 at full use | Monthly | USD | [Rev calculator](https://www.rev.com/apps-and-tools/pricing-calculator); [stackscored](https://www.stackscored.com/pricing/transcription-services/rev/) | 29-Nov-2026 |
| Verbit | Self-service | AI captioning | AI | From per minute | "from $0.15 per minute" (vendor page); $29/mo 20-h plan (reported by Sonix, a competitor; not verified) | 0.15 | Monthly | USD | [Verbit](https://verbit.ai/self-service); [Sonix](https://sonix.ai/resources/verbit-pricing/) | 29-Nov-2026 |
| Verbit | Enterprise | Contracts | AI + human | Annual | ~$33,000/yr average, up to ~$75,000 (third-party: Vendr data reported by Sonix, a competitor; not verified) | Not publicly verified | Annual | USD | [Sonix](https://sonix.ai/resources/verbit-pricing/) | 29-Nov-2026 |
| 3Play Media | English captioning (4-day) | VOD captions | Human-verified | Per minute (list) | $2.50/min; Spanish $4.50; dual EN/ES $5.00; −$0.20 for 10-day | 2.50 | 1 min per file | USD | [3Play pricing list](https://www.3playmedia.com/Pricing-List/) | 29-Nov-2026 |
| 3Play Media | University contracts | VOD captions | Human-verified | Contract | $1.05–2.20/min (USU, OSU, UChicago, Emory) | 1.05–2.20 | Contract | USD | [USU](https://www.usu.edu/accessibility/captions/caption-pricing.php); [UChicago](https://digitalaccessibility.uchicago.edu/?p=2343) | 29-Nov-2026 |
| AI-Media | LEXI Recorded | VOD AI captions | AI | Per minute | from $0.20/min | 0.20 | Not publicly verified | USD | [LEXI Recorded](https://ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-recorded/) | 29-Nov-2026 |
| Happy Scribe | Basic / Pro / Business | AI subscription | AI | Monthly (annual) | $17 ($8.50) / 120 min; $29 ($19) / 600 min; $89 ($59) / 6,000 min | 0.015–0.14 | Monthly | USD | [eesel (third-party)](https://www.eesel.ai/blog/happyscribe-pricing) | 29-Nov-2026 |
| Happy Scribe | Extra AI / human | AI overage; human transcription; human subtitles | AI / Human | Per minute | $0.20; ~$2.00 (Business $1.90); ~$2.25; rush +$1.00 | 0.20; 2.00; 2.25 | None | USD | [Sonix on HS (competitor)](https://sonix.ai/resources/happy-scribe-pricing/) | 29-Nov-2026 |
| Happy Scribe | Hindi professional subtitling | Human subtitles | Human | Per minute | from $2.25/min | 2.25 | None | USD | [Happy Scribe Hindi](https://www.happyscribe.com/professional-subtitling/hindi) | 29-Nov-2026 |
| Amberscript | PAYG / Starter / Pro / Power | AI transcription | AI | Credits / monthly | €10/h; €19/5 h; €29/10 h; €49/25 h | €0.167; €0.063; €0.048; €0.033 | Monthly | EUR | [Sonix on Amberscript](https://sonix.ai/resources/amberscript-pricing/) | Nov-2026 |
| Amberscript | Human transcription | VOD | Human | Per minute | from €1.85/min | €1.85 | Not publicly verified | EUR | [Sonix on Amberscript](https://sonix.ai/resources/amberscript-pricing/) | Nov-2026 |
| Sonix | Standard / Advanced / Pro | AI transcription | AI | PAYG / monthly | $10/h; $50/mo (20 h); $80/mo (40 h); extra $10/h | 0.167; 0.042; 0.033 | None / monthly | USD | [Sonix calculator](https://sonix.ai/transcription-cost-calculator) | 29-Nov-2026 |
| Maestra | PAYG / Basic / Premium / Business | VOD subtitles | AI | Credits / monthly | $12/60 credits; $39/360 min; $79/900 min; $159/1,800 min (translation uses 2×) | 0.20; 0.108; 0.088; 0.088 | Monthly | USD | [Maestra blog](https://maestra.ai/blogs/best-ai-subtitle-generators) | 29-Nov-2026 |
| Simon Says | PAYG; on-prem | AI transcription | AI | Per minute; licence | $0.25/min; on-prem from $2,500 incl. 100 h | 0.25 | None; $2,500 | USD | [FlashCut](https://flashcut.dev/compare/simon-says); [shade.inc](https://shade.inc/blog/best-transcription-ai-logging-software-for-video-production) | 17-Nov-2026 capture |
| Trint | Starter / Advanced | AI transcription | AI | Per seat | $80/seat/mo ($52 annual), 7 files; $100 ($60) unlimited | Not per-minute | Monthly | USD | [Sonix on Trint](https://sonix.ai/resources/trint-pricing/) | 29-Nov-2026 |
| Descript | Hobbyist / Creator / Business | Editor with captions | AI | Per editor | $24 (600 media min); $35 (1,800); $65 (2,400) monthly | 0.035–0.04 | Monthly | USD | [shade.inc](https://shade.inc/blog/descript-pricing-2026-plans-media-minutes-ai-credits-alternatives) | 29-Nov-2026 |
| Kapwing | Pro / Business | Editor credits | AI | Per member | $24 monthly / 1,000 credits; translation 2 credits/min | 0.024 | Monthly | USD | [vorec](https://vorec.ai/blog/kapwing-pricing) | 3-Nov-2026 |
| Amara | Plus | Subtitle editor + AI | AI / Human | Subscription + per minute | $24/mo (60 AI min); AI from $0.25/min; proofread $1.25/min | 0.25; 1.25 | Monthly | USD | [Amara](https://amara.org/subtitling-platform/) | Apr-2026 blog |
| CaptionHub | Creator & Agency; Enterprise | Subtitle workflow | AI / workflow | Per minute; monthly | $2.50/min; Enterprise $3,565/mo | 2.50 | None; monthly | USD | [CaptionHub](https://www.captionhub.com/pricing-tiers) | 29-Nov-2026 |
| Checksub | Junior / Starter | AI subtitles + dubbing | AI | Monthly | $18 (2 h); $59 (5 h) | 0.15; 0.197 | Monthly | USD | [Checksub](https://www.checksub.com/pricing) | Snippet possibly old |
| Rask AI | Creator / Pro / Business | AI dubbing/translation minutes | AI | Monthly | $39/25 min; $99/100 min; $249/250 min; extra $3/min | 1.56; 0.99; 1.00 | Monthly | USD | [Rask](https://www.rask.ai/pricing) | 29-Nov-2026 |
| Captiq | Creator / Pro Max | Indian-language captions | AI | Monthly | ₹224; ₹390 ("unlimited") | Fair use NPV | Monthly | INR | [Captiq](https://www.captiq.io/) | 29-Nov-2026 |
| IndianSubtitles | PAYG | Indian-language captions | AI | Per minute | ₹1/min launch (₹4 regular); 30 min free | ₹1–4 | None | INR | [IndianSubtitles](https://www.indiansubtitles.com/pricing/) | 29-Nov-2026 |
| AutoCap | Offers | Hinglish captions | AI | Packs | ₹99–1,499 | Not publicly verified | Pack | INR | [AutoCap](https://www.autocap.in/) | 29-Nov-2026 |
| Dubverse | Plans | Subtitles (1 credit/min) + AI voice | AI | Credits | "$29 onwards" (third-party) | Not publicly verified | Monthly | USD/INR | [Techjockey](https://www.techjockey.com/detail/dubverse) | 29-Nov-2026 |

### 8.3 RECORDED: studio / OTT localization and Indian agency rates

| Company | Product | Service | AI/Human | Pricing model | Published price | Effective price per minute | Minimum commitment | Currency | Source | Verified date |
|---|---|---|---|---|---|---|---|---|---|---|
| Netflix (buyer) | NPFP program conditions | Timed-text origination | Human (machine-only rejected) | Per runtime minute by language pair | $7.00 (BR-PT), $10.00 (Castilian ES), $9.00 EN audio → Hindi | 7–10 | May be 10-min runtime minimum | USD | [Netflix NPFP](https://npfp.netflixstudios.com/program-conditions) | Page undated |
| Netflix (buyer) | Japanese | Origination | Human | Per minute | up to ~$30/min (secondary) | ~30 | — | USD | [Swarajya](https://swarajyamag.com/business/the-price-war-in-the-subtitles-business) | Undated |
| Netflix (buyer) | NPV card (2016) | Conformance of existing files | Human | Per runtime | $135/30 min; $270/60 min; $430/feature | ≈4.50 | Per language | USD | [2016 rate card](https://lafibre.info/images/tv/201612_netflix_remuneration_traduction.pdf) | Dec-2016 |
| Talking Type Captions | Captions / other languages | VOD | Human | Per minute | from $1.00 English; from $7.00 other languages | 1.00; 7.00 | — | USD | [Talking Type](https://talkingtypecaptions.com/samples-and-prices/) | 29-Nov-2026 |
| GoLocalise (guide) | Subtitling | Translated subtitles | Human | Per minute (guide) | £8–20 · €10–20 · $12–22 | 12–22 (USD) | — | Multi | [GoLocalise](https://golocalise.com/blog/subtitling-rates-guide/) | 29-Nov-2026 |
| GoTranscript | Indian-language subtitles | Translated subtitles | Human | Per minute | from $12.80/min | 12.80 | — | USD | [GoTranscript](https://gotranscript.com/indian-subtitling-services) | 29-Nov-2026 |
| Semantic Evolution (IndiaMART) | Dubbing and subtitling | Agency | Human | Per minute (list) | ₹2,500/min | ₹2,500 | — | INR | [IndiaMART](https://m.indiamart.com/semantic-evolution/subtitling-service.html) | 29-Nov-2026 |
| Freelance (India) | Tamil creation; Hindi→Tamil translation | Subtitles | Human | Per minute (single bids) | ₹110/min; ₹180/min | ₹110; ₹180 | — | INR | [Freelancer Tamil](https://www.freelancer.com/projects/video-post-editing/tamil-subtitle-editing-for-youtube); [Freelancer Hindi-Tamil](https://www.freelancer.com/projects/tamil-translator/hindi-tamil-movie-dialogue-translation) | 29-Nov-2026 |
| Iyuno / ZOO / TransPerfect / Deluxe / PFT / VerboLabs | Managed subtitling | OTT localization | Human + AI | Quote | Not publicly disclosed | Not publicly verified | Quote | USD | [TransPerfect](https://www.transperfect.com/solutions/media/subtitling) | 29-Nov-2026 |

### 8.4 SUPPLIERS: ASR (live and batch marked) and MT (mSUBS cost floor, not end-user competitors)

| Company | Product | Service | AI/Human | Pricing model | Published price | Effective price per minute | Minimum commitment | Currency | Source | Verified date |
|---|---|---|---|---|---|---|---|---|---|---|
| AssemblyAI | Universal-Streaming | Streaming ASR | AI | Per hour | $0.15/hr; +$0.12/hr diarization | 0.0025 (0.0045 with diarization) | None | USD | [AssemblyAI](https://www.assemblyai.com/pricing.md) | 29-Nov-2026 |
| AssemblyAI | Universal-3.5 Pro | Batch ASR | AI | Per hour | $0.21/hr | 0.0035 | None | USD | [AssemblyAI](https://www.assemblyai.com/pricing.md) | 29-Nov-2026 |
| Deepgram | Nova-3 mono / multi | Streaming ASR | AI | Per minute | $0.0077 regular ($0.0048 promo); multi $0.0092 ($0.0058 promo) | 0.0048–0.0092 | None | USD | [Deepgram](https://deepgram.com/pricing) | 29-Nov-2026 (conflict) |
| Speechmatics | Melia 1 RT / batch | ASR | AI | Per hour | $0.20/hr RT; from $0.12/hr batch; Enhanced RT $0.43/hr | 0.0020–0.0072 | $100 one-time credit | USD | [Speechmatics](https://speechmatics.com/speech-to-text) | 29-Nov-2026 |
| Soniox | Async / RT | ASR + in-call translation | AI | Per hour | $0.10/hr async; $0.12/hr RT; ~$0.18/hr RT + translation | 0.0017–0.0030 | None | USD | [Soniox](https://soniox.com/pricing) | 29-Nov-2026 |
| Google Cloud | STT V2 Standard / Dynamic Batch | ASR | AI | Per minute, tiered | $0.016; batch $0.003–0.0024 | 0.016; 0.0024–0.003 | None | USD | [Google STT](https://cloud.google.com/speech-to-text/pricing/) | 29-Nov-2026 |
| Amazon | Transcribe | ASR | AI | Per minute | $0.006 batch / $0.010 streaming vs $0.024 T1 (**conflict**) | 0.006–0.024 | None | USD | [AWS](https://aws.amazon.com/transcribe/pricing/) | Unresolved |
| Azure | AI Speech | ASR | AI | Per hour | $1.00/hr RT; $0.18/hr batch (third-party) | 0.0167; 0.003 | 5 h/mo free | USD | [developersdigest](https://www.developersdigest.tech/models/speech/azure) | 29-Nov-2026 |
| Rev.ai | Reverb / Whisper / human | ASR API | AI / Human | Per hour / minute | ~$0.20/hr Reverb; Whisper $0.005/min; human $1.99/min | 0.0033; 0.005 | 5 free hours | USD | [rev.ai](https://www.rev.ai/pricing) | 29-Nov-2026 |
| Sarvam AI | STT | Indian-language ASR | AI | Per hour | ₹30/hr; ₹45/hr with diarization; translate-while-transcribing no surcharge (conflicts with a "₹1.5/min" page) | ₹0.50; ₹0.75 | ₹1,000 free credit | INR | [Sarvam docs](https://docs.sarvam.ai/api/pricing) | 29-Nov-2026 |
| Reverie | STT | Indian-language ASR | AI | Per hour (promo) | ₹19.9/hr with 500-h commitment ("festive offer", undated) | ₹0.33 | 500 h | INR | [Reverie](https://reverieinc.com/speech-to-text-api-festive-offer/) | Undated promo |
| Krutrim | Bhashik speech-to-text translation | ASR + MT | AI | Per hour | ₹24/hr | ₹0.40 | — | INR | [Krutrim](https://docs.cloud.olakrutrim.com/basics/ai-solutions/billing-for-ai-solutions) | 29-Nov-2026 |
| Gnani / Bhashini | Vachana STT / Bhashini | Indian-language ASR | AI | Quote | Not publicly disclosed | Not publicly verified | Sales / PoC only | INR | [Hugging Face](https://huggingface.co/gnani-ai/vachana) | 29-Nov-2026 |
| Google Cloud | Translation NMT | MT | AI | Per million characters | $20/M chars | ≈0.018 per target-minute (900 chars/min, estimate) | 500k chars/mo free | USD | [Google Translate](https://cloud.google.com/translate/pricing?authuser=0) | 29-Nov-2026 |
| DeepL / AWS / LLM | API Pro; Translate; Gemini 2.5 Flash-Lite | MT | AI | Per million chars / tokens | $25/M; $15/M; $0.10/$0.40 per M tokens | ≈0.0225; 0.0135; ≈0.0003 (estimates) | — | USD | [AWS Translate](https://aws.amazon.com/translate/pricing); [aicostcheck](https://aicostcheck.com/compare/gemini-2-5-flash-lite-vs-gpt-4-1-mini) | 29-Nov-2026 |

---

## 9. Per-minute pricing comparison by service type: live AI is a US$0.25–1.00 market, not a US$0.05 one

All figures below are USD per media minute, recalculated from the database above.

**Two scenarios use these assumptions:**
- **"5 languages"** means a source caption track plus 5 translated tracks (6 outputs where the vendor meters per output).
- **"1 language"** means source captions plus 1 translated track.

**Wordly and Clevercast** include all languages (up to 8 for Clevercast) in one price.

| Service type | Lowest published | Typical market band | High end | Examples (source in section 8) | mSUBS recommended list | mSUBS position vs market |
|---|---|---|---|---|---|---|
| LIVE · Live speech-to-text only (text on screen, transcript) | ~0 (Teams/Zoom/Meet bundle); ~0.04 (Live Caption AI app) | 0.27–0.67 | €1.63 (Clevercast on-site) | StreamText 0.27; MyClearText £0.67; Aberdeen 0.33–0.67 | **0.15** | Below managed services, above apps; justified by QR display, Indian languages, transcript/minutes |
| LIVE · Live captions, original language (caption-grade) | 0.27 (StreamText) | 0.33–0.75 | 1.00 (Granicus AI); €1.50 (Clevercast) | 3Play 0.60; VHEAP 0.67–0.75 | **0.25** self-serve (broadcast chain priced by proposal, section 14.3) | Just under StreamText for self-serve; mid-band for broadcast |
| LIVE · Translated, 1 language (source + 1) | ~0.37 per language (Streamlingo €) | 0.75–1.00 (SyncWords 2 outputs × 0.375–0.50) | 2.50 (Wordly pack, any languages) | LEXI Voice 0.50/lang (voice); Ai-Live +0.42/lang | **0.45** | About half of SyncWords PAYG |
| LIVE · Multiple languages (source + 5) | 2.00 (Clevercast €, up to 8) | 2.25–3.00 (SyncWords 6 outputs) | 2.50 (Wordly) | — | **1.00** (cap 1.20 for up to 10) | 40–60% below; sustainable because MT cost is ~0.004–0.019/target |
| RECORDED · VOD transcription (AI) | 0.005 (Rev subscription at full use); ₹1–4 (India) | 0.10–0.25 PAYG | 0.25 (Rev, Simon Says) | Sonix 0.167; Amberscript €0.167 | **0.10** PAYG; 0.05 subscription | Mid-band PAYG; not competing with Rev/HS bulk bundles |
| RECORDED · VOD captions (AI, source language) | 0.015 (Happy Scribe Business at full use) | 0.15–0.25 | 0.25 (Rev AI) | AI-Media 0.20; Verbit 0.15 | **0.15** | Parity with Verbit; QC rules + broadcast formats as differentiator |
| RECORDED · VOD subtitles translated (AI) | ~0.024 (Kapwing credits) | 0.20–0.40 per translated minute | 1.00–3.00 (Rask dubbing-grade) | Maestra 2× credits | **0.15 + 0.10 per target** | Below Maestra PAYG |
| RECORDED · Human-reviewed transcript | €1.85 (Amberscript) | 1.90–2.00 | 2.50 | Happy Scribe ~2.00; Rev 1.99 | **0.80** (AI + review) | ~55% below; India-staffed review |
| RECORDED · Human-reviewed captions | 1.00 (Talking Type); 1.05 (3Play contract) | 1.25–2.20 | 2.50 (3Play list) | Rev 1.99; Amara proofread 1.25 | **1.00** | At the floor of the US band |
| RECORDED · Human-reviewed translated subtitles | ₹110–180 (India freelance ≈1.18–1.93) | 2.25 (HS Hindi) – 6.49 (Rev ES) | 15.99 (Rev JA/KO); 30 (Netflix JA) | GoTranscript Indian 12.80; agencies 10–25 | **2.50** Tier A; 4.50 Tier B (quote) | Far below Rev/agency; above Indian freelance |
| LIVE · Hybrid (AI + live human correction) | 0.60 (3Play live correction, NCSU) | 0.67–1.47 | 1.55 (AI-Media WA) | Verbit 1.47 | **0.90** | Mid-band; positioned as "CART-grade target at hybrid price" only once measured |
| LIVE · CART (human stenographer) | 1.08 (AI-Media NCSU) | 1.55–2.45 | 2.93 on-site (MN) | LA 2.00; Maine 2.17 | **≈2.00 via partner (pass-through + margin)** | Do not build; resell |

**What this means.** The Phase 1 rate card priced Live Text at $0.05 and Live Caption at $0.08. Both sit below every caption-grade comparator. They would signal "cheap tool" to buyers who are paying $0.27–1.00 today, and they would leave **$0.17–0.20 per minute** of margin unclaimed. The real price weapon is the human layer. India-staffed review costs an estimated **$0.06–0.17 per media minute** in labour ([AmbitionBox](https://ambitionbox.com/profile/senior-subtitle-editor-salary); [05 estimate]). That lets mSUBS sell human-reviewed output at about half of US list prices and still keep 55–70% gross margin.

---

## 10. Customer segment comparison: 30 segments in seven groups

The 30 segments below are the user's list, grouped so that segments sharing buyers, products and price anchors sit together. Each segment is still assessed by name.

**How to read the table.**
- **Prices** are USD per minute unless stated, and are labelled live or recorded.
- **Contract size** is shown only where a public document gives it. Otherwise it reads "Not publicly verified" (NPV).
- **Priority:**
  - **P0**: first 90 days.
  - **P1**: 3–9 months.
  - **P2**: opportunistic.
- **mSUBS fit** is company-supplied.

Sources for every figure are in sections 8, 11 and 12.

### 10.1 Group A — Broadcast (segments 1, 8, 9)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Television broadcasters | AI-Media, Verbit/VITAC, ENCO, Red Bee, Planetcast/BroadStream, VoiceInteraction, AppTek, Aberdeen | Live CC into the signal via encoders (608/708, OP-47/Teletext); managed access services; human backup | Encoder integration risk; cost of human backup; opaque broadcast pricing; Indian TV standards weakly enforced | 608/708 via encoder partner; IP transport (SRT/2110); redundancy; 24/7 SLA; speaker ID; positioning; published NER | Broadcast engineering, accessibility/compliance, operations, CTO, procurement | Live AI $20–40/hr (Aberdeen); live human $102–150/hr (3Play contracts/list) | Multi-year channel contracts | BBC access services award £29.3M (2018; covers subtitling, AD and signing; via Tussell aggregator) | **P1.** Partner-encoder parallel-feed tests once Round 1 delivers 608/708. Indian-language channels first. Priced by proposal (14.3). |
| 8 | News broadcasters | VoiceInteraction, AI-Media (LEXI Encoder from teleprompter text), Trint, Digital Nirvana, Comprompter (2026 status NPV) | Live captions from newsroom text + ASR; transcription and archive search | Names and acronyms; breaking-news speed; on-air errors | Live review hold; glossary; fast speaker change; transcripts; 608/708 | News director, broadcast engineering | Live AI $20–40/hr; Trint $52–100/seat/month for transcripts | Continuous; annual | NPV | **P1.** mSUBS's live editing with a review hold is the strongest fit of any segment. |
| 9 | Sports broadcasters | Verbit (Captivate), WiseDV WiseCaption, SyncWords, AI-Media (FAST via Lightning), Red Bee ARC | Live AI captions; multilingual subtitles; dubbing | Player names; crowd noise; rapid commentary | Sports glossary; low latency; multi-language outputs | Rights-holder operations, broadcast engineering | Live: SyncWords $22.50–30/hr per output | Seasonal | NPV (BT Sport used ARC for 200 extra subtitled hours; no price) | **P2.** Needs glossary tooling and broadcast delivery first. |

### 10.2 Group B — OTT, streaming, studios and production (segments 2–7)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | OTT platforms | ZOO Digital (ZOO India), Iyuno, TransPerfect, Deluxe, Prime Focus Technologies, VerboLabs | Recorded subtitles, SDH/CC, dubbing, conformance | MIB 36-month accessibility window (to validate legally); cost of catalogue work; style-guide compliance; security (TPN) | SDH/CC tracks; QC reports; TTML1/IMSC1.1; delivery packages; human sign-off; TPN | Content operations, localization director, engineering, procurement | Recorded: Netflix NPFP origination $7–10/min; conformance ≈$4.50/min; Indian agency ₹hundreds–2,500/min list | Per title; annual volume | NPV | **P0.** Indian-language catalogue SDH/CC "compliance sprints" at $0.85–1.00/min reviewed. |
| 3 | Streaming services (live streams, FAST, live OTT channels) | SyncWords, Videolinq, AI-Media (Falcon/LEXI), StreamText | Live captions/subtitles in RTMP/SRT/HLS/CMAF streams | Latency; integration; per-output metering cost | SRT/HLS/CMAF ingest and caption output; MediaLive/packager delivery; YouTube relay (have) | Streaming engineering, product | Live: $0.25–0.50 per output-minute (Videolinq, SyncWords) | Per channel; monthly | NPV | **P1.** Becomes P0 once OTT packager delivery (Round 1 gap) ships. YouTube relay usable now. |
| 4 | Film studios | Iyuno, Deluxe, TransPerfect, ZOO, Pixelogic (via NPFP/PLV programmes) | Studio-spec subtitles, SDH, dubbing | Content security; quality; machine-only assets rejected | TPN; TTML1/IMSC; per-language style guides; linguist sign-off | Studio localization and post VPs | Recorded: $7–10/min origination (NPFP); Rev Global Subtitles $6.49–15.99 benchmark | Per title | NPV | **P1, indirect.** Subcontract to NPFP/PLV vendors while pursuing TPN. |
| 5 | Television production houses | Simon Says, Trint, Happy Scribe, Rev, Indian agencies | Transcripts, recorded subtitles, delivery files | Turnaround; cost; broadcaster delivery specs | Desktop app (have); formats; QC; speaker labels | Producer, post-producer | Recorded AI $0.17–0.25; human $1.99 (Rev) | Per project | NPV | **P1.** Studio Team plan + reviewed captions. |
| 6 | Post-production companies | Simon Says (on-prem from $2,500 incl. 100 h), Telestream (Vantage/Stanza), Digital Nirvana (Trance) | Transcription, caption QC, file-based captioning inside MAM/transcode chains | Integration with Avid/Vantage; on-prem security; QC rework | QC rule IDs (have); delivery packages (have); local media in desktop app (have); TTML/SCC | Post-production manager, engineering | Recorded AI ≈$0.25; subscription "low-cost entry" (Stanza, no figure) | Per project; annual licence | NPV | **P1.** QC-grade output is the differentiator against creator tools. |
| 7 | Localization agencies | CaptionHub, Smartcat, Matesub, Amara; human freelancers | Subtitle workflow SaaS, TMS, AI drafts | Freelancer cost and quality; throughput; Indian-language capacity | Team workspace; glossary; review queues (have); API; white-label later | Head of localization, operations director | CaptionHub $2.50/min or $3,565/month; Indian freelance ₹110–180/min | Recurring volume | NPV | **P0.** Agency pilots + volume tier; subcontract capacity to NPFP vendors. |

### 10.3 Group C — Public sector (segments 10–14)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | Government departments | ENCO, AI-Media, Verbit (GSA via Carahsoft), Bhashini (India) | Live captions, translation, transcripts | Security and data location; procurement; human-review rules | ISO 27001 (have); data residency; human option; on-prem on demand | IT head, communications officer, accessibility lead, procurement | Live AI ≈$60/hr (Granicus, county); CART $65–147/hr (state contracts) | Annual; per event | NPV (WA contract 15422 gives rates only: $101.18/hr remote human) | **P1.** Government events and departments in India; Live Translate for multilingual briefings. |
| 11 | Public meetings | Granicus/Swagit, CivicPlus, BoxCast, eScribe, StreamText | Captions inside meeting-streaming platforms; AI minutes (CivicPlus, Oct-2026) | Platform reliability; captioning as an add-on fee; booking minimums; turning transcripts into minutes | QR Live Text; transcript → draft minutes; no minimums; human-corrected option | City clerk, IT, communications | Live AI ≈$1.00/min (Granicus); human $102–130/hr; Swagit $750 per meeting | Recurring meetings; annual blocks | Elko County $15,000/yr for 250 h AI; Sauk County ≈$36.4k/yr; Clarksville (eScribe) $41,279 over 26 months | **P0.** Live Text at $0.15/min with per-meeting bundles and no minimum. |
| 12 | Municipal corporations | US: Granicus, CivicPlus, TPUSA (LA); India: no commercial vendor found | Council captioning, archives | Rising human rates (LA $87 → $120/hr); multilingual citizens | Indian-language Live Text; archive; minutes | Commissioner's office, IT, public relations | Live human $120/hr (LA) | Multi-year | City of Los Angeles $675,000 over 3 years (recommended, 2025) | **P0 (India).** Pilot at one municipal corporation in Hindi/Telugu. |
| 13 | Parliamentary and legislative assemblies | Sansad Bhashini (Lok Sabha), AI-Media (NSW Parliament), Red Bee (UK Commons test) | Live subtitling; AI transcription with human reporters | Multilingual members; record accuracy; human vetting | Speaker ID; human correction desk; glossary; security | Legislative secretariat, IT | Proposal-based | Multi-year | UK Parliament GSV2051 £2M–8M / 5 yrs; Australia DPS A$5.0M (2022) | **P1.** State assemblies in India via a hybrid desk; Bhashini-ecosystem partnering. |
| 14 | Courtrooms | TERES (Supreme Court), Adalat.AI (mandated in Kerala courts), Verbit (legal) | Live AI transcription with lawyer/staff vetting | Accuracy of the record; mandated incumbents | Legal vocabulary; speaker ID; human review; regional languages | Court administrators, HC Directorate of IT | NPV (no published award prices) | Mandate/administrative order | NPV | **P2.** Incumbents are mandated; enter only through tenders or partners. |

### 10.4 Group D — Education (segments 15, 16)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 | Educational institutions (schools, colleges, edtech) | Captiq, Rev, Happy Scribe, NCI Lightning Captions, Maestra | Recorded lecture subtitles; classroom live captions | Cost; Indian-language quality | VOD subtitles + translation; Live Text in classrooms | Principal, IT, edtech content head | ₹1–4/min (Indian tools); recorded AI $0.03–0.25 | Term/annual | NPV | **P1.** Indian-language lecture subtitles for edtech producers. |
| 16 | Universities | Verbit, 3Play, AI-Media/ACS, AST, Karasch | CART, live hybrid, recorded captions | Auto captions not accepted as an accommodation; CART minimums; cost | Monitored live correction; CART via partner; Zoom/LMS capture | Disability services, accessibility office, procurement | Live hybrid $0.60–1.47/min; CART $65–135/hr; recorded $1.05–2.20/min | Semester/annual; multi-award contracts | Georgia Tech real-time captioning: $200,000 ceiling per vendor (24 vendors) | **P1.** US multi-award re-procurements; Indian universities (procurement unverified). |

### 10.5 Group E — Events and corporate (segments 17–21)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 17 | Conference organisers | Wordly, KUDO, Interprefy, SyncWords, Clevercast, spf.io | QR multilingual live captions; AI speech translation | Per-language cost; sales-led buying; translation delay | QR page; language picker; glossary; unlimited viewers | Event producer, accessibility lead | Live: $0.375–0.50 per output-minute (SyncWords) to $2.50/min all languages (Wordly) | Per event; packs | Wordly entry pack $1,500 / 10 h | **P0.** Live Translate with a $1.20 cap; $550 event pack. |
| 18 | Event management companies | Wordly (partners Encore, Freeman), KUDO (AV-integrator programme), AI-Media (rental partner AVE) | Resold/white-label caption services | Need for margin and branding; client support burden | Partner programme; co-branded QR; reseller pricing | Managing director, AV director | Reseller discount (terms NPV) | Recurring across clients | NPV | **P0 (channel).** Wordly-style referral and resale tiers. |
| 19 | Corporate meetings | Microsoft Teams Premium, Zoom, Google Meet, Otter | Built-in captions and translation | Weak Indian-language quality; not accepted as accommodation | Bring-your-own-meeting capture; Indian languages | IT, HR | ≈$0 marginal (Teams $10/user/month; Zoom $5/user/month) | Subscription | NPV | **P1.** Only where Indian-language quality beats the bundle. |
| 20 | Corporate town halls | Wordly, AI-Media, Teams Premium | Live translated captions for all-hands | Multilingual workforce; in-room display | Live Translate; branding; QR; transcript | Internal communications, HR | Per event or annual pack | Quarterly/monthly | NPV | **P1.** 60-minute branded trial, then an event pack. |
| 21 | Webinars | Maestra, Wordly (Zoom app), Boostlingo, Videolinq, Clevercast | Live captions/translation in Zoom/Teams/YouTube | Must buy before use (Wordly Zoom app); seat billing | Zoom/Teams capture guides; YouTube relay (have) | Marketing operations | Live: Clevercast €60/h single-language; Maestra plans | Monthly | NPV | **P1.** Self-serve Live Caption at $0.25/min. |

### 10.6 Group F — Community, regulated and service-provider segments (22–25, 30)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 22 | Religious institutions | spf.io, SyncWords (church), Aberdeen | Multilingual live captions for services | Price sensitivity; volunteer operators | Low-cost Live Translate; simple QR | Pastor/priest, media team | spf.io $1,200–1,800/yr | Weekly | NPV | **P2.** Indian multilingual congregations; self-serve only. |
| 23 | NGOs | Wordly (extra 10% NGO/edu discount on Pro and above), Amara (free public workspace), spf.io | Event captions; volunteer subtitling | Budget | Discounted self-serve | Programme/communications lead | Discounted list | Per event/project | NPV | **P2.** Standard self-serve with a modest NGO discount above the floor. |
| 24 | Healthcare organisations | 3Play, Verbit | Accessible video and captions | HHS Section 504 web rule (May-2026, US; validate legally); privacy | Human-reviewed captions; privacy controls | Compliance, communications | Recorded human $1.05–2.50/min | Annual | NPV | **P2.** |
| 25 | Legal organisations | Verbit (legal), Rev, Adalat.AI (courts) | Transcripts, diarization, human review | Accuracy; confidentiality | Diarization (have); human review; security | Practice manager, litigation support | Recorded human $1.99/min (Rev) | Per matter | NPV | **P2.** |
| 30 | Accessibility service providers | StreamText (CART platform), 121 Captions, MyClearText, Aberdeen, NCI, ACS | They buy delivery platforms and ASR, and sell human CART/STTR | Rising labour cost; captioner shortage; minimums | Hybrid tooling; white-label; API; review hold | Owner, operations | StreamText platform $0.06–0.09/min (excluding captioner) | Monthly usage | NPV | **P1 (channel).** Sell the correction-desk tooling and AI drafts to them; buy CART from them. |

### 10.7 Group G — Creators and publishers (segments 26–29)

| # | Segment | Competitors targeting it | Products sold | Pain points | Required features | Decision-makers | Pricing expectations | Purchase frequency | Contract size (verifiable) | Opportunity for mSUBS |
|---|---|---|---|---|---|---|---|---|---|---|
| 26 | Podcasts | Descript, Rev, Sonix, Happy Scribe, Otter | Transcripts, captions for clips | Auto-renewal, credits that expire, refund complaints | Transcripts; rollover minutes | Host/producer | Recorded $0.005–0.25/min | Monthly | NPV | **P2.** Billing-trust terms only. |
| 27 | Digital publishers | Trint, Rev, Happy Scribe, Kapwing | Recorded subtitles, translation, transcripts | Cost at volume; multi-language reach | VOD subtitles + translation; API | Video editor, head of digital | Recorded AI $0.03–0.25 | Monthly volume | NPV | **P1.** Indian-language publishers via Studio Team + API. |
| 28 | YouTube creators | Captiq, AutoCap, IndianSubtitles, Rev (YouTube auto-pull), Checksub, Rask | Cheap captions and translations | Price | Low-cost captions | Creator | ₹1–4/min; ₹224/month "unlimited" | Monthly | NPV | **P2 (price trap).** Do not chase on price. |
| 29 | Social media video producers | Kapwing, VEED, Descript, Checksub, Rask | Editors with burned-in captions | Per-seat pricing; gated features | Burned-in styled captions | Producer/marketer | $16–24/member/month | Monthly | NPV | **P2.** |

**Where the money is.** Group B (OTT and localization), group C (public meetings and municipal corporations) and group E (conferences and event companies) combine three things: verifiable contract sizes or price anchors, short sales paths, and a fit with what mSUBS has built. Group A (broadcast) is the largest prize but is gated by Round 1. Group G is a price trap.

---

## 11. Competitor strengths and weaknesses

| Competitor | Strengths for a buyer | Weaknesses for a buyer | Exploitable by mSUBS? | Source |
|---|---|---|---|---|
| AI-Media | Full broadcast stack (SDI/IP encoders, iCap, 708, OP-47/Teletext); 8,000+ encoders; low AI unit prices; ARR margin 85% (company-reported; currency probably AUD) | Human services shrinking (legacy revenue −35% to 15.4M, company-reported, probably AUD); LEXI Text live price opaque; accuracy self-measured; no named Indian customer | Yes: human-backed hybrid; Indian languages | [LetsDataScience](https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61) |
| Verbit | Deepest US AI + human mix (VITAC, U.S. Captioning); speaker ID; FCC focus; GSA/Carahsoft | Many brands confuse buyers; onboarding called "challenging" (3 reviews); no public broadcast rate card | Partly: clarity, onboarding | [Capterra](https://www.capterra.com/p/205846/Verbit/) |
| 3Play Media | Published prices; 40+ integrations; research lead magnets; human quality | Price at volume ($2.50 list); "high price on accessibility" (one review) | Yes: hybrid at $1.00 | [Capterra ZA](https://www.capterra.co.za/software/173806/3play-media) |
| ENCO | On-prem AI + own SDI encoder; government foothold; fast features (50-language auto-detect) | No public prices; inconsistent language counts; human via partners | Partner, not fight: EN848 takes cloud caption sources | [EN848](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf) |
| Red Bee | Regulated UK/Nordic incumbent; Ofcom expertise | Not try-able; automatic accuracy ~95% | No (out of reach) | [Broadcast](https://www.broadcastnow.co.uk/tech/red-bee-media-creates-live-automatic-subtitling-system/5132784.article) |
| Planetcast / BroadStream | Indian owner with playout + encoder + AI captions | AI engine story small; Indian-language coverage NPV | Yes on accuracy; possible partner | [Dealroom](https://dealroom.co/news/150248-planetcast-buys-broadstream-to-launch-new-products-division/) |
| SyncWords | Published rates; SRT/HLS/RTMP ingest; <2 s SRT latency (claimed); QR; human CART add-on | Per-output metering raises multi-language cost; small review base | Yes: multi-language price | [SyncWords](https://www.syncwords.com/solutions/broadcast/) |
| Wordly | All languages for one price; marketplaces (Zoom, Teams, Cvent); 4,000+ customers claimed | Delay; "high for just needing text"; seat billing unclear (one review); pack must be bought before Zoom use | Yes: per-language + cap; text-only price | [G2 Wordly](https://www.g2.com/products/wordly-ai-powered-interpretation/reviews) |
| KUDO / Interprefy | AI voice + human interpreters; event partnerships | Sales-led; can't buy same day; integration friction (one review) | Yes: self-serve | [Maestra](https://maestra.ai/blogs/kudo-alternatives) |
| Rev | Clear prices; AI → human upsell; integrations | Refund/cancellation complaints; 3.9/5 Trustpilot (aggregator) | Yes for SMB | [checkthat.ai](https://checkthat.ai/brands/rev/reviews) |
| Happy Scribe | Cheap at volume; best support score (G2 10.0) | Human proofreading costly; trial needs registration | Limited | [G2 compare](https://www.g2.com/compare/happyscribe-vs-verbit) |
| Otter / Descript | Cheap; easy | Auto-renewal, refund and credit complaints; Otter has no SRT export (third-party) | Yes: billing trust | [Trustpilot Otter](https://www.trustpilot.com/review/otter.ai) |
| Granicus / CivicPlus / BoxCast | Bundled in council workflow; AI minutes (CivicPlus, Oct-2026) | Reliability failures (Clarksville); captioning as extra fee; lock-in | Yes in standalone deals | [Citizen Portal](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions) |
| ZOO / Iyuno / TransPerfect | NPFP/PLV status; TPN; scale; ZOO in Chennai | Price; ZOO revenue −14.7% FY26 | Partner (subcontract) | [Investegate](https://www.investegate.co.uk/announcement/rns/zoo-digital-group--zoo/final-results/9694694) |
| Sarvam / Gnani / Reverie | Cheap Indic APIs (₹0.33–0.75/min) | No finished caption product; no QR, QC or delivery | Supplier / fallback; API rival | [Sarvam](https://docs.sarvam.ai/api/pricing) |
| Global ASR APIs | Very cheap | Tamil WER 67.8% (Deepgram, telephone set); >100% WER in some AssemblyAI cases | Benchmark marketing | [arXiv 2604.19151](https://arxiv.org/pdf/2604.19151) |
| Human CART providers | Accessibility-grade; accepted as accommodation | Minimums (1–3 h); cancellation fees up to 100%; rising rates (LA $87 → $120/hr) | Yes: hybrid with no minimums | [Inclusivity Group](https://theinclusivitygroup.co.uk/terms-and-conditions-complete-communication/) |

---

## 12. Customer complaints and switching opportunities

The review evidence comes from search snippets, not page reads. Ratings and counts need re-checking, and samples for enterprise and event vendors are very small (Verbit 3 Capterra reviews; Interprefy 3 G2 reviews). Where a "pain" is a procurement observation rather than a review, it is labelled as such. Every "mSUBS advantage" assumes the company-supplied capability is demonstrated in a pilot.

| Competitor | Pain point (evidence) | mSUBS advantage | Switching offer | Target customer | Sales message |
|---|---|---|---|---|---|
| SyncWords | Per-language, per-output metering: 10-language, 8-hour event = $2,640 PAYG ([SyncWords pricing](https://www.syncwords.com/pricing/)) — pricing observation | Per-target pricing that falls with each language, capped at $1.20/min | Run the next multi-language event on mSUBS at the capped rate; first 60 min free | Conference organisers, AV firms | "Add languages without multiplying the bill." |
| Wordly | Delay in audio translation; cost "for just needing text"; seat billing counts brief joiners (one G2 review) ([G2](https://www.g2.com/products/wordly-ai-powered-interpretation/reviews)) | Text-only pricing; unlimited viewers; no seats | Convert unused Wordly hours: match remaining hours at 50% off for 3 months (promotional) | Associations, corporate events | "Pay for the minutes and languages you use. Every attendee is free." |
| KUDO / Interprefy | Sales-led; cannot buy same day ([Maestra](https://maestra.ai/blogs/kudo-alternatives)); integration friction ([G2](https://www.g2.com/products/interprefy/reviews)) | Self-serve start, published rates | Same-day self-serve event with a QR page | Event managers with short lead times | "Book it today, run it tonight." |
| AI-Media | Human services shrinking (legacy −35%, company-reported) ([LetsDataScience](https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61)); live price opaque | Staffed live correction desk; published rates | Parallel-feed 2-hour test against LEXI on the buyer's own feed | Broadcasters, governments needing human backup | "AI speed with an editor on every line that matters." |
| Verbit | Onboarding "quite challenging" (3 reviews) ([Capterra](https://www.capterra.com/p/205846/Verbit/)); many brands | One platform, one contract, Chennai team in IST | Free migration of glossaries and style guides; 60-day overlap | Education, media teams | "One platform, one invoice, one team that answers." |
| 3Play Media | Cost at volume; "high price on accessibility" (one review) ([Capterra ZA](https://www.capterra.co.za/software/173806/3play-media)) | Recorded human-reviewed captions at $1.00 vs 3Play recorded list $2.50 (live: mSUBS hybrid $0.90 vs 3Play live human $2.50) | Price-match test: 100 minutes reviewed at $1.00 with QC report | Universities, corporate video | "The same human review, at less than half the list price." (Use only after a quality comparison.) |
| Rev | Refund and cancellation complaints; Trustpilot 3.9 (aggregator) ([checkthat.ai](https://checkthat.ai/brands/rev/reviews)) | Renewal reminders, pro-rata refunds, minutes roll over | "Switch and keep your balance": credit up to 500 minutes of unused competitor allowance (promotional) | SMBs, media teams | "No surprise renewals. Minutes that don't vanish." |
| Otter / Descript | Auto-renewal without notice; credits expire or are consumed on failed output ([Trustpilot Otter](https://www.trustpilot.com/review/otter.ai); [Trustpilot Descript](https://au.trustpilot.com/review/descript.com)) | No charge for failed jobs; credit rollover | Failed-job guarantee written into terms (permanent) | Creators, small teams | "If the job fails, you don't pay." |
| Happy Scribe | Human proofreading "expensive" ([litmustools](https://litmustools.com/review/happy-scribe/)) | Review only the files that need it, at $0.80–1.00 | Review sampler: 30 min human-reviewed free | Media teams | "AI for volume, human review where it counts." |
| Granicus / CivicPlus | Livestream reliability failures; captioning as an extra fee; lock-in ([Clarksville](https://citizenportal.ai/articles/11335314/Indiana/Clark-County/Clarksville/Staff-recommends-eScribe-to-fix-town-livestreaming-citing-reliability-and-captions); [La Cañada Flintridge](https://lacanadaflintridge-ca.granicus.com/MetaViewer.php?view_id=4&clip_id=1640&meta_id=56220)) — procurement observation | Platform-independent QR Live Text + transcript → draft minutes | Per-meeting bundle under $60/hr AI; no minimum | US councils | "Captions and draft minutes, whatever streaming platform you use." |
| Human CART providers | 1–3 hour minimums; 50–100% cancellation fees; rising rates ([Inclusivity Group](https://theinclusivitygroup.co.uk/terms-and-conditions-complete-communication/); [LA](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf)) | Hybrid desk with no minimums; human CART available through a partner where policy requires it | 15-minute increments; free cancellation up to 24 h | Universities, councils | "Human-checked live captions without booking minimums." |
| Teams / Zoom / Meet | Auto captions not accepted as accommodation; breakout-room gaps ([UMich](https://accessibility.umich.edu/training/videoconferencing); [Living with Hearing Loss](https://livingwithhearingloss.com/2022/03/15/zoom-continues-to-miss-the-boat-on-true-accessibility/)) | Indian languages; in-room QR display; human review | "Bring-your-own-meeting": mSUBS on any platform's audio | Indian enterprises, universities | "Captions your Hindi and Telugu speakers can actually read." |
| Global ASR APIs | Tamil WER 67.8%; >100% WER failures ([arXiv](https://arxiv.org/pdf/2604.19151)) | Own Telugu model (7.1% CER on mSUBS's internal test set, not yet comparable); code-mixed; offer to run the public Voice of India set | Free benchmark on the developer's own audio | Developers, SaaS | "Test us on your hardest Indian audio." |
| Indian creator tools | No QC, no broadcast formats ([Captiq](https://www.captiq.io/)) — feature observation | QC rule IDs, SDH, delivery packages | None (do not compete on price) | Agencies upgrading from creator tools | "When the file has to pass QC, not just appear on YouTube." |
| ZOO / Iyuno / NPFP vendors | Indian freelancers underpaid; "race to the bottom" ([Rest of World](https://restofworld.org/2022/india-translators-netflix/)) — labour-market evidence | Steady, QC-tracked AI-first capacity in Indian languages | Subcontract pilot: one episode set, priced per minute below freelance + QC | NPFP/PLV vendors | "Capacity in 10 Indian languages, with a QC log for every file." |

**Switching mechanics to make permanent.**
- No minimum booking.
- No charge for failed jobs.
- Renewal reminders 7 days before renewal.
- Minutes roll over for 12 months.
- Unlimited viewers.
- Published per-minute rates.

These answer the most repeated public complaints and cost little to honour.

**Switching mechanics to keep promotional and time-boxed.**
- Balance-matching.
- Competitor-hour conversion.
- Free parallel-feed tests.


---

## 13. mSUBS product architecture: two editions, three markets, modules underneath

The user proposed these entry products: mSUBS Live Text, Live Caption, Live Translate, Broadcast, VOD Transcription, VOD Subtitles, Studio, Enterprise and Hybrid. Each is evaluated by name below, and each has its own price in section 14.2. The competitors that grow fastest sell one platform with modular entry points. AI-Media's "mix and match" LEXI toolkit ([AI-Media](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/)) and Rev's AI → human → Global Subtitles ladder ([Rev services](https://www.rev.com/services)) both work this way. The vendors that confuse buyers run many brands with unclear boundaries; Verbit's five acquired brands are the example.

The recommendation is two editions, sold across three commercial markets, with modules underneath. Nine separate products would fragment the price list and the website.

| Proposed product | Keep as an entry SKU? | Role in the architecture | Market | Edition | Rationale and evidence |
|---|---|---|---|---|---|
| mSUBS Live Text | **Yes** | Cheapest live entry: speech to screen, QR link, transcript, draft minutes | 1. Self-service AI | AI | Distinct buyer (councils, town halls) and price anchor ($0.27–0.67/min: StreamText, MyClearText); CivicPlus now ships AI minutes ([Smart Cities World](https://www.smartcitiesworld.net/news/civicplus-launches-ai-generated-meeting-minutes-tool-13339)) |
| mSUBS Live Caption | **Yes** | Caption-styled live output (speaker labels, safe area, SRT/VTT, OBS/YouTube) | 1. Self-service AI | AI | Core live product; market anchor $0.27–0.75/min |
| mSUBS Live Translate | **Yes** | Source captions + per-language add-ons; QR language picker | 2. Live multilingual | AI | Own pricing logic (per-language vs all-language: SyncWords vs Wordly) |
| mSUBS Broadcast | **Yes, but proposal-only** | Delivery into the broadcast/OTT chain via partner encoder or packager; AI-only and human-corrected tiers | 3. Broadcast and enterprise | Enterprise | Gated by Round 1 gaps (608/708, SRT/HLS/MediaLive, redundancy); never on the self-serve card |
| mSUBS VOD Transcription | **Keep as a separately priced output; merge the entry page** into VOD Subtitles as the "transcript" output | Same upload, cheaper output | 1. Self-service AI | AI | Buyers compare file prices, not separate products (Rev, Sonix) |
| mSUBS VOD Subtitles | **Yes** | Timed, QC-checked subtitles, SDH/CC, delivery packages, AI translation | 1. Self-service AI | AI | QC rule IDs and delivery packages are the differentiator against creator tools |
| mSUBS Studio | **No (workspace)** | The editor, review queues and desktop app that every product opens into; sold as seat/minute subscription plans | 1 | Both | A workspace, not a product; Happy Scribe and Maestra sell plans, not "studio" |
| mSUBS Enterprise | **No as a module; yes as the edition** | Contract wrapper: SSO, security pack, SLA, invoicing, dedicated support | 3 | Enterprise | Matches enterprise buying (security packs, SLA) |
| mSUBS Hybrid | **Yes, as a quality layer** | Human review on any module: live (monitored correction desk) or recorded (caption QA, translated subtitle QA) | 3 | Enterprise | Proven upsell path (Rev AI → human; 3Play live correction $0.60/min) |

**Result.** The site and price list show five entry points:

| Entry point | Market | How it is sold |
|---|---|---|
| Live Text | 1 | Self-serve |
| Live Caption | 1 | Self-serve |
| Live Translate | 2 | Self-serve and event packs |
| VOD Subtitles | 1 | Self-serve |
| Broadcast & OTT | 3 | Book a technical test |

Two further layers sit around them:
- **Hybrid** is the quality layer across all five entry points.
- **mSUBS Enterprise** is the commercial wrapper.

The API is a delivery channel for the same modules. It is not a sixth product.

---

## 14. Recommended mSUBS pricing: market-aligned AI, structurally cheaper human, broadcast by proposal

### 14.1 How the prices were set

Prices were set by three rules:

1. **Anchor to published market prices for the same mode.** Compare live with live and recorded with recorded.
2. **Check that both cost cases keep the gross-margin target.** The cases are own-GPU and cloud fallback, both from note 05.
3. **Never price below the floor.** The floor is at least 50% gross margin for AI products and at least 45% for human products.

The INR prices are a separate India list built on Indian anchors:
- Sarvam API: ₹0.50/min.
- Indian creator subtitle tools: ₹1–4/min.
- Freelance human subtitlers: ₹110–180/min.
- Agency list price: up to ₹2,500/min.

Live and translation prices are **per media minute**. Translation adds a charge **per target language**. The **INR cost** in margin checks uses the same rupee-denominated labour and the USD-denominated compute converted at ₹93.35.

**Assumptions that need Infoesearch's internal costs (flagged).**
- Own-GPU live ASR at $0.004/min: one L4-class GPU running 8 large-v3 streams at 50% utilisation. No measured streams-per-GPU figure exists.
- Self-hosted or LLM MT at $0.003 per target-minute.
- A platform, monitoring and support allocation of $0.02/min for live.
- A redundancy reserve of $0.005/min.
- Recorded storage and editor overhead of $0.005–0.035/min.
- Human caption QA at $0.35/min and translated-subtitle QA at $0.65 per target-minute. These are the conservative baseline figures; note 05 estimates India in-house labour at $0.06–0.17/min.
- A live correction desk at $0.30/min. This is conservative against the 05 estimate of $0.08–0.17 for a two-person rotation.

**Cloud-fallback case.**
- ASR at $0.011/min (Deepgram Nova-3 multilingual regular rate plus diarization; Sarvam with diarization is about $0.008).
- MT at $0.018 per target-minute (Google NMT list price).

**Excluded from all margins:** sales, R&D, fixed GPU capital, office and certification costs (TPN). These are gross margins only.

### 14.2 Recommended price card by product (USD global list; INR India list)

| Market | Product | Mode | Unit | Ideal USD | Ideal INR | Min viable USD | Min viable INR | Premium USD | Premium INR | GM target (floor) | Trial allowance | Volume discount | Annual discount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Self-service AI | mSUBS Live Text | Live | per media min | 0.15 | 10 | 0.08 | 8 | 0.25 | 15 | ≥70% (50%) | 60 free live min, one session, no card | −10% at 5k min/mo; −20% at 10k; −30% at 50k | Extra −10% on annual prepay; total cap −35%; never below floor |
| 1 | mSUBS Live Caption | Live | per media min | 0.25 | 15 | 0.12 | 10 | 0.40 | 25 | ≥75% (50%) | Shared 60 free live min | As above | As above |
| 1 | mSUBS VOD Transcription (transcript output) | Recorded | per media min | 0.10 | 6 | 0.04 | 4 | 0.15 | 9 | ≥75% (50%) | 60 free VOD min, no card | As above | As above |
| 1 | mSUBS VOD Subtitles (source; QC rules; SRT/VTT/TTML; SDH) | Recorded | per media min | 0.15 | 8 | 0.06 | 4.5 | 0.25 (broadcast package + QC report) | 15 | ≥75% (50%) | Shared 60 free VOD min | As above | As above |
| 1 | AI subtitle translation | Recorded | per media min per target | 0.10 | 5 | 0.04 | 4 | 0.15 | 8 | ≥70% (50%) | 1 target included in trial | As above | As above |
| 1 | mSUBS Studio plans | Recorded | per month | Starter 19 (200 min); Pro 49 (700 min, 3 seats); Team 149 (2,500 min, 10 seats, review queues, API) | ₹999; ₹2,999; ₹11,999 | Overage floor 0.06 | ₹4.5 | — | — | ≥55% at full use | Trial = free minutes | Overage $0.08 / ₹5 | Two months free on annual (≈ −17%) |
| 1 | ASR API: batch / streaming | Recorded / Live | per audio min | 0.010 / 0.015 | 0.90 / 1.40 | 0.009 / 0.013 (cloud); 0.006 / 0.010 (own GPU only) | 0.85 / 1.25 | 0.015 / 0.020 (Indic, diarization, SLA) | 1.25 / 2.00 | ≥55% (50%) | 500 free min (≈8 h) | Commit tiers from 100k min/mo | Committed-use contract |
| 2 Live multilingual | mSUBS Live Translate: source captions | Live | per media min | 0.25 | 15 | 0.12 | 10 | 0.40 | 25 | ≥75% (50%) | 60 free min incl. 2 targets, ≤100 viewers | As market 1 | As market 1 |
| 2 | Live Translate: per target language | Live | per media min per target | 1st 0.20; 2–4th 0.15; 5–10th 0.10 | 10; 8; 6 | 0.05 | 4 | 0.30 | 15 | ≥80% (50%) | As above | As market 1 | As market 1 |
| 2 | Live Translate: all-language cap | Live | per media min (source + up to 10 targets) | 1.20 | 75 | 0.80 | 55 | 1.60 | 100 | ≥70% (50%) | — | — | — |
| 2 | Event pack | Live | 10 hours, up to 5 targets, 12-month validity | 550 | ₹33,000 | 400 | ₹26,000 | — | — | ≥80% | — | 25-h and 50-h packs at −10% / −20% | Pack itself is prepaid |
| 3 Broadcast & enterprise | mSUBS Hybrid — live (monitored live correction) | Live | per media min | 0.90 | 65 | 0.65 | 60 | 1.25 (24/7, named editors) | 90 | ≥60% (45%) | One 60-min pilot at cost for qualified buyers | −5% at 5k; −10% at 10k; −15% at 50k | −5% |
| 3 | mSUBS Hybrid — recorded: human-reviewed captions | Recorded | per media min | 1.00 | 80 | 0.72 | 66 | 1.50 (24-h turnaround) | 110 | ≥60% (45%) | 10-min reviewed sample + QC report | As above | As above |
| 3 | mSUBS Hybrid — recorded: human-reviewed translated subtitles, Tier A (Indian languages, ES/FR/DE/PT) | Recorded | per media min per target | 2.50 | 150 | 1.30 | 115 | 3.50 (studio spec, second linguist) | 220 | ≥70% (45%) | 10-min sample per language | As above | As above |
| 3 | mSUBS Hybrid — recorded: human-reviewed translated subtitles, Tier B (JA/KO/ZH/AR, rare pairs) | Recorded | per media min per target | Quote ≥4.50 | Quote | Cost + 45% | — | — | — | ≥55% | Sample on request | — | — |
| 3 | mSUBS Broadcast channel (AI-only / human-corrected) | Live | proposal (see 14.3) | 0.50 / 0.90 per channel-min, plus components | 30 / 65 | 0.30 / 0.65 | 18 / 60 | 0.75 / 1.25 | 45 / 90 | ≥80% / ≥55% | 2-hour parallel-feed test; longer POCs paid | 24/7 commit to 0.25 / 0.65 | Multi-year rate lock |
| 3 | Human CART (partner) | Live | per hour | Partner rate + ≥25% | Partner rate + ≥25% | — | — | — | — | ≥20% | — | — | — |
| 3 | mSUBS Enterprise platform fee | — | per month | Starter 299; Growth 799 | ₹19,999; ₹49,999 | 199 | ₹14,999 | Custom | Custom | Covers SSO, admin, security pack, support | — | — | Annual billing |

**Why these numbers.**

**Live Caption at $0.25.** It sits just under StreamText's $0.27 ([StreamText](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing)) and well under 3Play's $0.60 ([3Play](https://www.3playmedia.com/Pricing-List/)), while keeping about 84% gross margin even on cloud fallback.

**Live Translate's falling per-language rate with an all-language cap.** It combines SyncWords' metering with Wordly's ceiling. A 2-hour session in 4 languages is compared below; Wordly includes any number of languages ([SyncWords](https://www.syncwords.com/pricing/); [Wordly](https://www.wordly.ai/pricing)).

| Vendor | 2-hour session, 4 languages |
|---|---|
| mSUBS | $108 |
| SyncWords PAYG | $300 |
| Wordly | $300 |

**Human review is priced at about 40–60% of US list.** That is possible because India-staffed review costs are low. It is **not** a reason to undercut the AI market.

**The India list is about 40–65% of the converted USD list.** Every INR price still clears its floor on the cloud case.

### 14.3 Broadcast and enterprise proposals: priced separately, in two tiers

Broadcast and OTT delivery is never sold off the self-serve card. Every proposal is built from seven components, each quoted separately and each available in an **AI-only** tier and a **human-corrected** tier. All component prices below are this report's recommendations (estimates). No competitor publishes a broadcast rate card: AI-Media LEXI Text, Verbit Captivate, ENCO, VoCaption and Red Bee all quote privately. The nearest public anchors are Aberdeen's $20–40/hr via the customer's own encoder and 3Play's $36/hr live automatic captioning ([Aberdeen](https://aberdeen.io/abercap-asr/); [3Play](https://www.3playmedia.com/Pricing-List/)).

| Component | AI-only tier | Human-corrected tier | Basis / cost driver | Status |
|---|---|---|---|---|
| 1. Integration (one-time, per channel) | $5,000–15,000 (₹4.7–14 lakh): encoder-partner certification, glossary build, failover test | Same + editor onboarding and style guide | Engineering days; requires Round 1's 608/708 partner path | Estimate; set from Infoesearch day rates |
| 2. Channel hours | $0.50/min ($30/hr) scheduled; 24/7 commit $0.25/min (≈$10,800/month) | $0.90/min ($54/hr) scheduled; 24/7 commit $0.65/min (≈$28,000/month) | ASR + delivery; desk staffing | Estimate |
| 3. Languages (per added caption language) | +$0.15/min | +$0.60/min (bilingual editor) | MT cost; bilingual desk | Estimate |
| 4. Redundancy (second region, hot standby) | +20% of channel-hour fee | +20% | Round 1: move from one office GPU to two-region capacity | Estimate; offer only after failover tests pass |
| 5. Monitoring | Included on 24/7; $5/hr on scheduled hours | Included | NOC staffing | Estimate |
| 6. SLA | Standard: business-hours support, uptime target set after load tests | Premium: 24/7 support, service credits | No uptime figure to be promised until Round 1 failover tests pass | Policy |
| 7. Human staffing | — | Named editor per shift; extra editors $20/editor-hour | India desk cost (05: $0.08–0.17/min labour) | Estimate |

**Worked example (estimate).** One regional news channel with 8 live hours a day (14,400 min/month) runs in its source language plus 1 translated caption language, with second-region redundancy. Revenue excludes the one-time integration fee.

| Tier | Revenue | Costs included | Estimated cost | Gross profit | Gross margin |
|---|---|---|---|---|---|
| AI-only | **$10,800/month (₹10.08 lakh)** | Channel cost $0.089/min ($1,282), MT ($274), redundancy capacity ($500, assumption) | ~$2,055 | ~$8,745 | **≈81%** |
| Human-corrected | **$23,040/month (₹21.51 lakh)** | Live desk + compute ($4,882), translated-language desk ($4,320), MT ($274), redundancy ($500) | ~$9,975 | ~$13,065 | **≈57%** |

### 14.4 Four pricing strategies

All prices are USD per media minute unless noted. No strategy goes below the floor in section 14.2. "Aggressive" is time-boxed for launch cohorts, and volume prices need an annual commitment.

| Product | Mode | Aggressive acquisition (launch cohorts, ≤6 months) | Competitive (recommended public list) | Premium enterprise (SLA, security, named support) | Volume / annual (≥10k min/mo, annual commit) | Floor check (cloud cost) |
|---|---|---|---|---|---|---|
| Live Text | Live | 0.10 | 0.15 | 0.25 | 0.10 | 0.039 → ≥61% |
| Live Caption | Live | 0.18 | 0.25 | 0.40 | 0.17 | 0.039 → ≥77% |
| Live Translate, 1st target | Live | 0.12 | 0.20 | 0.30 | 0.12 | 0.019 → ≥84% |
| Live Translate, targets 5–10 | Live | 0.06 | 0.10 | 0.15 | 0.06 | 0.019 → ≥68% |
| Monitored live correction (Hybrid live) | Live | 0.70 | 0.90 | 1.25 | 0.75 | 0.339 → ≥52% |
| Broadcast channel, AI-only | Live | 0.35 | 0.50 | 0.75 | 0.25 (24/7) | 0.089 → ≥64% |
| Broadcast channel, human-corrected | Live | 0.75 | 0.90 | 1.25 | 0.65 (24/7) | 0.339 → ≥48% |
| VOD Transcription | Recorded | 0.06 | 0.10 | 0.15 | 0.04 | 0.019 → ≥52% |
| VOD Subtitles | Recorded | 0.10 | 0.15 | 0.25 | 0.06 | 0.023 → ≥62% |
| AI subtitle translation, per target | Recorded | 0.06 | 0.10 | 0.15 | 0.04 | 0.020 → ≥50% |
| Human-reviewed captions | Recorded | 0.80 | 1.00 | 1.50 | 0.85 | 0.389 → ≥51% |
| Human translated subtitles, Tier A | Recorded | 2.00 | 2.50 | 3.50 | 2.10 | 0.670 → ≥67% |
| ASR API batch / streaming | Recorded / Live | 0.006 / 0.010 (own GPU only) | 0.010 / 0.015 | 0.015 / 0.020 | 0.008 / 0.012 (own GPU only) | Own GPU 0.003 / 0.006 → ≥40%; cloud traffic must not take volume rates |

**When to use each strategy.**

| Strategy | When to use it |
|---|---|
| **Aggressive** | Only for the first 20–30 named launch accounts. Each gets a published end date. |
| **Competitive** | The public price list. |
| **Premium** | Wherever the buyer asks for an SLA, a security pack, on-prem or named editors. |
| **Volume/annual** | Only against a signed minimum commitment. |

The ASR API is the one product where volume prices fall below the 50% floor on cloud fallback. Volume API traffic must stay on mSUBS's own GPUs, or be priced at the competitive rate.

### 14.5 Per-product unit economics at the recommended list price (estimates)

Costs are per unit as defined in section 14.1. "GM cloud at INR price" means the India list price with cloud-fallback costs converted at ₹93.35.

| Product | Unit | Ideal USD | Ideal INR (India list) | Est. cost own GPU USD | Est. cost cloud USD | GM own GPU at USD price | GM cloud at USD price | GM cloud at INR price |
|---|---|---|---|---|---|---|---|---|
| Live Text | per media min | 0.15 | 10 | 0.032 | 0.039 | 79% | 74% | 64% |
| Live Caption | per media min | 0.25 | 15 | 0.032 | 0.039 | 87% | 84% | 76% |
| Live Translate, 1st target add-on | per media min per target | 0.2 | 10 | 0.004 | 0.019 | 98% | 90% | 82% |
| Live Translate, targets 5-10 | per media min per target | 0.1 | 6 | 0.004 | 0.019 | 96% | 81% | 70% |
| Broadcast Live AI (via partner encoder) | per channel min | 0.5 | 30 | 0.082 | 0.089 | 84% | 82% | 72% |
| Live Hybrid (AI + live correction desk) | per media min | 0.9 | 65 | 0.332 | 0.339 | 63% | 62% | 51% |
| VOD Transcription | per media min | 0.1 | 6 | 0.017 | 0.019 | 83% | 81% | 70% |
| VOD Subtitles (source, QC rules, formats) | per media min | 0.15 | 8 | 0.021 | 0.023 | 86% | 85% | 73% |
| AI subtitle translation | per media min per target | 0.1 | 5 | 0.004 | 0.020 | 96% | 80% | 63% |
| Human-reviewed captions (Enterprise) | per media min | 1 | 80 | 0.387 | 0.389 | 61% | 61% | 55% |
| Human-reviewed translated subtitles, Tier A | per media min per target | 2.5 | 150 | 0.654 | 0.670 | 74% | 73% | 58% |
| ASR API batch | per audio min | 0.01 | 0.9 | 0.003 | 0.005 | 70% | 55% | 53% |
| ASR API streaming | per audio min | 0.015 | 1.4 | 0.006 | 0.006 | 60% | 57% | 57% |

**Reading the table.** Every AI module clears 50% gross margin on cloud fallback at both USD and INR list prices, and most clear 70%. The human-heavy lines are the margin-sensitive ones: monitored live correction at 51% and human-reviewed captions at 55% on INR pricing. Measuring review-minutes per media-minute by content type is therefore the most important cost task before quoting volume. The batch API is the thinnest AI line, at 53–55% on cloud.

### 14.6 Volume model A — LIVE: Live Translate (source captions + 1/2/5/10 target languages), own GPU vs cloud fallback

This model applies the list prices in section 14.2 and the AI volume discounts:

| Monthly media minutes | Discount |
|---|---|
| Under 5,000 | 0% |
| 5,000–9,999 | 10% |
| 10,000–49,999 | 20% |
| 50,000 and above | 30% |

How each column is built:
- **List $/min** is the price of the source captions plus the per-target add-ons, capped at $1.20.
- **AI compute** is own-GPU ASR plus MT.
- **Infrastructure** covers delivery, the platform/support allocation and the redundancy reserve.
- **Third-party API** holds cloud ASR and MT in the fallback case.
- **Human QC** is zero, because this is AI-only Live Translate. Human correction is sold as the Hybrid layer in market 3.
- **Revenue INR** converts USD revenue at ₹93.35. It does not apply the India list.

All figures are estimates.

| Case | Media min | Targets | List $/min | Vol. discount | Revenue USD | AI compute USD | Human QC USD | Infrastructure USD | Third-party API USD | Gross profit USD | Gross margin | Revenue INR | Gross profit INR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Own GPU (live) | 100 | 1 | 0.45 | 0% | 45.00 | 0.70 | 0 | 2.90 | 0 | 41.40 | 92% | 4,201 | 3,865 |
| Own GPU (live) | 100 | 2 | 0.60 | 0% | 60.00 | 1.00 | 0 | 3.00 | 0 | 56.00 | 93% | 5,601 | 5,228 |
| Own GPU (live) | 100 | 5 | 1.00 | 0% | 100 | 1.90 | 0 | 3.30 | 0 | 94.80 | 95% | 9,335 | 8,850 |
| Own GPU (live) | 100 | 10 | 1.20 | 0% | 120 | 3.40 | 0 | 3.80 | 0 | 113 | 94% | 11,202 | 10,530 |
| Own GPU (live) | 500 | 1 | 0.45 | 0% | 225 | 3.50 | 0 | 14.50 | 0 | 207 | 92% | 21,004 | 19,323 |
| Own GPU (live) | 500 | 2 | 0.60 | 0% | 300 | 5.00 | 0 | 15.00 | 0 | 280 | 93% | 28,005 | 26,138 |
| Own GPU (live) | 500 | 5 | 1.00 | 0% | 500 | 9.50 | 0 | 16.50 | 0 | 474 | 95% | 46,675 | 44,248 |
| Own GPU (live) | 500 | 10 | 1.20 | 0% | 600 | 17.00 | 0 | 19.00 | 0 | 564 | 94% | 56,010 | 52,649 |
| Own GPU (live) | 1,000 | 1 | 0.45 | 0% | 450 | 7.00 | 0 | 29.00 | 0 | 414 | 92% | 42,008 | 38,647 |
| Own GPU (live) | 1,000 | 2 | 0.60 | 0% | 600 | 10.00 | 0 | 30.00 | 0 | 560 | 93% | 56,010 | 52,276 |
| Own GPU (live) | 1,000 | 5 | 1.00 | 0% | 1,000 | 19.00 | 0 | 33.00 | 0 | 948 | 95% | 93,350 | 88,496 |
| Own GPU (live) | 1,000 | 10 | 1.20 | 0% | 1,200 | 34.00 | 0 | 38.00 | 0 | 1,128 | 94% | 112,020 | 105,299 |
| Own GPU (live) | 5,000 | 1 | 0.45 | 10% | 2,025 | 35.00 | 0 | 145 | 0 | 1,845 | 91% | 189,034 | 172,231 |
| Own GPU (live) | 5,000 | 2 | 0.60 | 10% | 2,700 | 50.00 | 0 | 150 | 0 | 2,500 | 93% | 252,045 | 233,375 |
| Own GPU (live) | 5,000 | 5 | 1.00 | 10% | 4,500 | 95.00 | 0 | 165 | 0 | 4,240 | 94% | 420,075 | 395,804 |
| Own GPU (live) | 5,000 | 10 | 1.20 | 10% | 5,400 | 170 | 0 | 190 | 0 | 5,040 | 93% | 504,090 | 470,484 |
| Own GPU (live) | 10,000 | 1 | 0.45 | 20% | 3,600 | 70.00 | 0 | 290 | 0 | 3,240 | 90% | 336,060 | 302,454 |
| Own GPU (live) | 10,000 | 2 | 0.60 | 20% | 4,800 | 100 | 0 | 300 | 0 | 4,400 | 92% | 448,080 | 410,740 |
| Own GPU (live) | 10,000 | 5 | 1.00 | 20% | 8,000 | 190 | 0 | 330 | 0 | 7,480 | 94% | 746,800 | 698,258 |
| Own GPU (live) | 10,000 | 10 | 1.20 | 20% | 9,600 | 340 | 0 | 380 | 0 | 8,880 | 92% | 896,160 | 828,948 |
| Own GPU (live) | 50,000 | 1 | 0.45 | 30% | 15,750 | 350 | 0 | 1,450 | 0 | 13,950 | 89% | 1,470,262 | 1,302,232 |
| Own GPU (live) | 50,000 | 2 | 0.60 | 30% | 21,000 | 500 | 0 | 1,500 | 0 | 19,000 | 90% | 1,960,350 | 1,773,650 |
| Own GPU (live) | 50,000 | 5 | 1.00 | 30% | 35,000 | 950 | 0 | 1,650 | 0 | 32,400 | 93% | 3,267,250 | 3,024,540 |
| Own GPU (live) | 50,000 | 10 | 1.20 | 30% | 42,000 | 1,700 | 0 | 1,900 | 0 | 38,400 | 91% | 3,920,700 | 3,584,640 |
| Own GPU (live) | 100,000 | 1 | 0.45 | 30% | 31,500 | 700 | 0 | 2,900 | 0 | 27,900 | 89% | 2,940,525 | 2,604,465 |
| Own GPU (live) | 100,000 | 2 | 0.60 | 30% | 42,000 | 1,000 | 0 | 3,000 | 0 | 38,000 | 90% | 3,920,700 | 3,547,300 |
| Own GPU (live) | 100,000 | 5 | 1.00 | 30% | 70,000 | 1,900 | 0 | 3,300 | 0 | 64,800 | 93% | 6,534,500 | 6,049,080 |
| Own GPU (live) | 100,000 | 10 | 1.20 | 30% | 84,000 | 3,400 | 0 | 3,800 | 0 | 76,800 | 91% | 7,841,400 | 7,169,280 |
| Cloud fallback (live) | 100 | 1 | 0.45 | 0% | 45.00 | 0 | 0 | 2.90 | 2.90 | 39.20 | 87% | 4,201 | 3,659 |
| Cloud fallback (live) | 100 | 2 | 0.60 | 0% | 60.00 | 0 | 0 | 3.00 | 4.70 | 52.30 | 87% | 5,601 | 4,882 |
| Cloud fallback (live) | 100 | 5 | 1.00 | 0% | 100 | 0 | 0 | 3.30 | 10.10 | 86.60 | 87% | 9,335 | 8,084 |
| Cloud fallback (live) | 100 | 10 | 1.20 | 0% | 120 | 0 | 0 | 3.80 | 19.10 | 97.10 | 81% | 11,202 | 9,064 |
| Cloud fallback (live) | 500 | 1 | 0.45 | 0% | 225 | 0 | 0 | 14.50 | 14.50 | 196 | 87% | 21,004 | 18,297 |
| Cloud fallback (live) | 500 | 2 | 0.60 | 0% | 300 | 0 | 0 | 15.00 | 23.50 | 262 | 87% | 28,005 | 24,411 |
| Cloud fallback (live) | 500 | 5 | 1.00 | 0% | 500 | 0 | 0 | 16.50 | 50.50 | 433 | 87% | 46,675 | 40,421 |
| Cloud fallback (live) | 500 | 10 | 1.20 | 0% | 600 | 0 | 0 | 19.00 | 95.50 | 486 | 81% | 56,010 | 45,321 |
| Cloud fallback (live) | 1,000 | 1 | 0.45 | 0% | 450 | 0 | 0 | 29.00 | 29.00 | 392 | 87% | 42,008 | 36,593 |
| Cloud fallback (live) | 1,000 | 2 | 0.60 | 0% | 600 | 0 | 0 | 30.00 | 47.00 | 523 | 87% | 56,010 | 48,822 |
| Cloud fallback (live) | 1,000 | 5 | 1.00 | 0% | 1,000 | 0 | 0 | 33.00 | 101 | 866 | 87% | 93,350 | 80,841 |
| Cloud fallback (live) | 1,000 | 10 | 1.20 | 0% | 1,200 | 0 | 0 | 38.00 | 191 | 971 | 81% | 112,020 | 90,643 |
| Cloud fallback (live) | 5,000 | 1 | 0.45 | 10% | 2,025 | 0 | 0 | 145 | 145 | 1,735 | 86% | 189,034 | 161,962 |
| Cloud fallback (live) | 5,000 | 2 | 0.60 | 10% | 2,700 | 0 | 0 | 150 | 235 | 2,315 | 86% | 252,045 | 216,105 |
| Cloud fallback (live) | 5,000 | 5 | 1.00 | 10% | 4,500 | 0 | 0 | 165 | 505 | 3,830 | 85% | 420,075 | 357,530 |
| Cloud fallback (live) | 5,000 | 10 | 1.20 | 10% | 5,400 | 0 | 0 | 190 | 955 | 4,255 | 79% | 504,090 | 397,204 |
| Cloud fallback (live) | 10,000 | 1 | 0.45 | 20% | 3,600 | 0 | 0 | 290 | 290 | 3,020 | 84% | 336,060 | 281,917 |
| Cloud fallback (live) | 10,000 | 2 | 0.60 | 20% | 4,800 | 0 | 0 | 300 | 470 | 4,030 | 84% | 448,080 | 376,200 |
| Cloud fallback (live) | 10,000 | 5 | 1.00 | 20% | 8,000 | 0 | 0 | 330 | 1,010 | 6,660 | 83% | 746,800 | 621,711 |
| Cloud fallback (live) | 10,000 | 10 | 1.20 | 20% | 9,600 | 0 | 0 | 380 | 1,910 | 7,310 | 76% | 896,160 | 682,388 |
| Cloud fallback (live) | 50,000 | 1 | 0.45 | 30% | 15,750 | 0 | 0 | 1,450 | 1,450 | 12,850 | 82% | 1,470,262 | 1,199,547 |
| Cloud fallback (live) | 50,000 | 2 | 0.60 | 30% | 21,000 | 0 | 0 | 1,500 | 2,350 | 17,150 | 82% | 1,960,350 | 1,600,952 |
| Cloud fallback (live) | 50,000 | 5 | 1.00 | 30% | 35,000 | 0 | 0 | 1,650 | 5,050 | 28,300 | 81% | 3,267,250 | 2,641,805 |
| Cloud fallback (live) | 50,000 | 10 | 1.20 | 30% | 42,000 | 0 | 0 | 1,900 | 9,550 | 30,550 | 73% | 3,920,700 | 2,851,842 |
| Cloud fallback (live) | 100,000 | 1 | 0.45 | 30% | 31,500 | 0 | 0 | 2,900 | 2,900 | 25,700 | 82% | 2,940,525 | 2,399,095 |
| Cloud fallback (live) | 100,000 | 2 | 0.60 | 30% | 42,000 | 0 | 0 | 3,000 | 4,700 | 34,300 | 82% | 3,920,700 | 3,201,905 |
| Cloud fallback (live) | 100,000 | 5 | 1.00 | 30% | 70,000 | 0 | 0 | 3,300 | 10,100 | 56,600 | 81% | 6,534,500 | 5,283,610 |
| Cloud fallback (live) | 100,000 | 10 | 1.20 | 30% | 84,000 | 0 | 0 | 3,800 | 19,100 | 61,100 | 73% | 7,841,400 | 5,703,685 |

**What model A shows.** Margins stay between about **73% and 94%** across every volume and language count, in both cost cases. The lowest margin is the cloud-fallback 10-language case at the 30% volume discount. That case leaves room for real support costs, which are not yet measured, and for bursty GPU utilisation. Note 05 warns that peak concurrency can cut average utilisation to 10–25%, which would multiply own-GPU cost per minute 2–5 times. Even at five times the own-GPU compute cost, no row falls below 70%. So the risk in live AI is not margin. It is **capacity and reliability at peak**, which is why Round 1 called for two-region cloud capacity.

### 14.7 Volume model B — RECORDED: Enterprise Hybrid (human-reviewed captions + 1/2/5/10 human-reviewed translated subtitle languages)

This model prices human-reviewed captions at $1.00/min plus Tier A reviewed subtitles at $2.50 per target-minute, with human volume discounts:

| Monthly media minutes | Discount |
|---|---|
| Under 5,000 | 0% |
| 5,000–9,999 | 5% |
| 10,000–49,999 | 10% |
| 50,000 and above | 15% |

Costs:
- Human QC at $0.35/min plus $0.65 per target-minute (baseline conservative figures).
- AI compute at $0.002 + $0.002 per target on own GPU; cloud batch ASR at $0.004 and MT at $0.018 per target.
- Infrastructure at $0.035/min + $0.002 per target, covering storage, editor, QC tooling and delivery packages.

All figures are estimates. **Tier B languages and studio-spec work must be quoted separately.**

| Case | Media min | Targets | List $/min | Vol. discount | Revenue USD | AI compute USD | Human QC USD | Infrastructure USD | Third-party API USD | Gross profit USD | Gross margin | Revenue INR | Gross profit INR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Own GPU (recorded) | 100 | 1 | 3.50 | 0% | 350 | 0.40 | 100 | 3.70 | 0 | 246 | 70% | 32,672 | 22,955 |
| Own GPU (recorded) | 100 | 2 | 6.00 | 0% | 600 | 0.60 | 165 | 3.90 | 0 | 430 | 72% | 56,010 | 40,187 |
| Own GPU (recorded) | 100 | 5 | 13.50 | 0% | 1,350 | 1.20 | 360 | 4.50 | 0 | 984 | 73% | 126,022 | 91,884 |
| Own GPU (recorded) | 100 | 10 | 26.00 | 0% | 2,600 | 2.20 | 685 | 5.50 | 0 | 1,907 | 73% | 242,710 | 178,046 |
| Own GPU (recorded) | 500 | 1 | 3.50 | 0% | 1,750 | 2.00 | 500 | 18.50 | 0 | 1,230 | 70% | 163,362 | 114,774 |
| Own GPU (recorded) | 500 | 2 | 6.00 | 0% | 3,000 | 3.00 | 825 | 19.50 | 0 | 2,152 | 72% | 280,050 | 200,936 |
| Own GPU (recorded) | 500 | 5 | 13.50 | 0% | 6,750 | 6.00 | 1,800 | 22.50 | 0 | 4,922 | 73% | 630,112 | 459,422 |
| Own GPU (recorded) | 500 | 10 | 26.00 | 0% | 13,000 | 11.00 | 3,425 | 27.50 | 0 | 9,536 | 73% | 1,213,550 | 890,232 |
| Own GPU (recorded) | 1,000 | 1 | 3.50 | 0% | 3,500 | 4.00 | 1,000 | 37.00 | 0 | 2,459 | 70% | 326,725 | 229,548 |
| Own GPU (recorded) | 1,000 | 2 | 6.00 | 0% | 6,000 | 6.00 | 1,650 | 39.00 | 0 | 4,305 | 72% | 560,100 | 401,872 |
| Own GPU (recorded) | 1,000 | 5 | 13.50 | 0% | 13,500 | 12.00 | 3,600 | 45.00 | 0 | 9,843 | 73% | 1,260,225 | 918,844 |
| Own GPU (recorded) | 1,000 | 10 | 26.00 | 0% | 26,000 | 22.00 | 6,850 | 55.00 | 0 | 19,073 | 73% | 2,427,100 | 1,780,465 |
| Own GPU (recorded) | 5,000 | 1 | 3.50 | 5% | 16,625 | 20.00 | 5,000 | 185 | 0 | 11,420 | 69% | 1,551,944 | 1,066,057 |
| Own GPU (recorded) | 5,000 | 2 | 6.00 | 5% | 28,500 | 30.00 | 8,250 | 195 | 0 | 20,025 | 70% | 2,660,475 | 1,869,334 |
| Own GPU (recorded) | 5,000 | 5 | 13.50 | 5% | 64,125 | 60.00 | 18,000 | 225 | 0 | 45,840 | 71% | 5,986,069 | 4,279,164 |
| Own GPU (recorded) | 5,000 | 10 | 26.00 | 5% | 123,500 | 110 | 34,250 | 275 | 0 | 88,865 | 72% | 11,528,725 | 8,295,548 |
| Own GPU (recorded) | 10,000 | 1 | 3.50 | 10% | 31,500 | 40.00 | 10,000 | 370 | 0 | 21,090 | 67% | 2,940,525 | 1,968,751 |
| Own GPU (recorded) | 10,000 | 2 | 6.00 | 10% | 54,000 | 60.00 | 16,500 | 390 | 0 | 37,050 | 69% | 5,040,900 | 3,458,618 |
| Own GPU (recorded) | 10,000 | 5 | 13.50 | 10% | 121,500 | 120 | 36,000 | 450 | 0 | 84,930 | 70% | 11,342,025 | 7,928,215 |
| Own GPU (recorded) | 10,000 | 10 | 26.00 | 10% | 234,000 | 220 | 68,500 | 550 | 0 | 164,730 | 70% | 21,843,900 | 15,377,545 |
| Own GPU (recorded) | 50,000 | 1 | 3.50 | 15% | 148,750 | 200 | 50,000 | 1,850 | 0 | 96,700 | 65% | 13,885,812 | 9,026,945 |
| Own GPU (recorded) | 50,000 | 2 | 6.00 | 15% | 255,000 | 300 | 82,500 | 1,950 | 0 | 170,250 | 67% | 23,804,250 | 15,892,837 |
| Own GPU (recorded) | 50,000 | 5 | 13.50 | 15% | 573,750 | 600 | 180,000 | 2,250 | 0 | 390,900 | 68% | 53,559,562 | 36,490,515 |
| Own GPU (recorded) | 50,000 | 10 | 26.00 | 15% | 1,105,000 | 1,100 | 342,500 | 2,750 | 0 | 758,650 | 69% | 103,151,750 | 70,819,978 |
| Own GPU (recorded) | 100,000 | 1 | 3.50 | 15% | 297,500 | 400 | 100,000 | 3,700 | 0 | 193,400 | 65% | 27,771,625 | 18,053,890 |
| Own GPU (recorded) | 100,000 | 2 | 6.00 | 15% | 510,000 | 600 | 165,000 | 3,900 | 0 | 340,500 | 67% | 47,608,500 | 31,785,675 |
| Own GPU (recorded) | 100,000 | 5 | 13.50 | 15% | 1,147,500 | 1,200 | 360,000 | 4,500 | 0 | 781,800 | 68% | 107,119,125 | 72,981,030 |
| Own GPU (recorded) | 100,000 | 10 | 26.00 | 15% | 2,210,000 | 2,200 | 685,000 | 5,500 | 0 | 1,517,300 | 69% | 206,303,500 | 141,639,955 |
| Cloud fallback (recorded) | 100 | 1 | 3.50 | 0% | 350 | 0 | 100 | 3.70 | 2.20 | 244 | 70% | 32,672 | 22,787 |
| Cloud fallback (recorded) | 100 | 2 | 6.00 | 0% | 600 | 0 | 165 | 3.90 | 4.00 | 427 | 71% | 56,010 | 39,870 |
| Cloud fallback (recorded) | 100 | 5 | 13.50 | 0% | 1,350 | 0 | 360 | 4.50 | 9.40 | 976 | 72% | 126,022 | 91,119 |
| Cloud fallback (recorded) | 100 | 10 | 26.00 | 0% | 2,600 | 0 | 685 | 5.50 | 18.40 | 1,891 | 73% | 242,710 | 176,534 |
| Cloud fallback (recorded) | 500 | 1 | 3.50 | 0% | 1,750 | 0 | 500 | 18.50 | 11.00 | 1,220 | 70% | 163,362 | 113,934 |
| Cloud fallback (recorded) | 500 | 2 | 6.00 | 0% | 3,000 | 0 | 825 | 19.50 | 20.00 | 2,136 | 71% | 280,050 | 199,349 |
| Cloud fallback (recorded) | 500 | 5 | 13.50 | 0% | 6,750 | 0 | 1,800 | 22.50 | 47.00 | 4,880 | 72% | 630,112 | 455,595 |
| Cloud fallback (recorded) | 500 | 10 | 26.00 | 0% | 13,000 | 0 | 3,425 | 27.50 | 92.00 | 9,456 | 73% | 1,213,550 | 882,671 |
| Cloud fallback (recorded) | 1,000 | 1 | 3.50 | 0% | 3,500 | 0 | 1,000 | 37.00 | 22.00 | 2,441 | 70% | 326,725 | 227,867 |
| Cloud fallback (recorded) | 1,000 | 2 | 6.00 | 0% | 6,000 | 0 | 1,650 | 39.00 | 40.00 | 4,271 | 71% | 560,100 | 398,698 |
| Cloud fallback (recorded) | 1,000 | 5 | 13.50 | 0% | 13,500 | 0 | 3,600 | 45.00 | 94.00 | 9,761 | 72% | 1,260,225 | 911,189 |
| Cloud fallback (recorded) | 1,000 | 10 | 26.00 | 0% | 26,000 | 0 | 6,850 | 55.00 | 184 | 18,911 | 73% | 2,427,100 | 1,765,342 |
| Cloud fallback (recorded) | 5,000 | 1 | 3.50 | 5% | 16,625 | 0 | 5,000 | 185 | 110 | 11,330 | 68% | 1,551,944 | 1,057,656 |
| Cloud fallback (recorded) | 5,000 | 2 | 6.00 | 5% | 28,500 | 0 | 8,250 | 195 | 200 | 19,855 | 70% | 2,660,475 | 1,853,464 |
| Cloud fallback (recorded) | 5,000 | 5 | 13.50 | 5% | 64,125 | 0 | 18,000 | 225 | 470 | 45,430 | 71% | 5,986,069 | 4,240,890 |
| Cloud fallback (recorded) | 5,000 | 10 | 26.00 | 5% | 123,500 | 0 | 34,250 | 275 | 920 | 88,055 | 71% | 11,528,725 | 8,219,934 |
| Cloud fallback (recorded) | 10,000 | 1 | 3.50 | 10% | 31,500 | 0 | 10,000 | 370 | 220 | 20,910 | 66% | 2,940,525 | 1,951,948 |
| Cloud fallback (recorded) | 10,000 | 2 | 6.00 | 10% | 54,000 | 0 | 16,500 | 390 | 400 | 36,710 | 68% | 5,040,900 | 3,426,878 |
| Cloud fallback (recorded) | 10,000 | 5 | 13.50 | 10% | 121,500 | 0 | 36,000 | 450 | 940 | 84,110 | 69% | 11,342,025 | 7,851,668 |
| Cloud fallback (recorded) | 10,000 | 10 | 26.00 | 10% | 234,000 | 0 | 68,500 | 550 | 1,840 | 163,110 | 70% | 21,843,900 | 15,226,318 |
| Cloud fallback (recorded) | 50,000 | 1 | 3.50 | 15% | 148,750 | 0 | 50,000 | 1,850 | 1,100 | 95,800 | 64% | 13,885,812 | 8,942,930 |
| Cloud fallback (recorded) | 50,000 | 2 | 6.00 | 15% | 255,000 | 0 | 82,500 | 1,950 | 2,000 | 168,550 | 66% | 23,804,250 | 15,734,142 |
| Cloud fallback (recorded) | 50,000 | 5 | 13.50 | 15% | 573,750 | 0 | 180,000 | 2,250 | 4,700 | 386,800 | 67% | 53,559,562 | 36,107,780 |
| Cloud fallback (recorded) | 50,000 | 10 | 26.00 | 15% | 1,105,000 | 0 | 342,500 | 2,750 | 9,200 | 750,550 | 68% | 103,151,750 | 70,063,842 |
| Cloud fallback (recorded) | 100,000 | 1 | 3.50 | 15% | 297,500 | 0 | 100,000 | 3,700 | 2,200 | 191,600 | 64% | 27,771,625 | 17,885,860 |
| Cloud fallback (recorded) | 100,000 | 2 | 6.00 | 15% | 510,000 | 0 | 165,000 | 3,900 | 4,000 | 337,100 | 66% | 47,608,500 | 31,468,285 |
| Cloud fallback (recorded) | 100,000 | 5 | 13.50 | 15% | 1,147,500 | 0 | 360,000 | 4,500 | 9,400 | 773,600 | 67% | 107,119,125 | 72,215,560 |
| Cloud fallback (recorded) | 100,000 | 10 | 26.00 | 15% | 2,210,000 | 0 | 685,000 | 5,500 | 18,400 | 1,501,100 | 68% | 206,303,500 | 140,127,685 |

**What model B shows.** Gross margin stays at **64–73%** at every volume. Human labour accounts for over 90% of cost, so the own-GPU versus cloud choice moves margin by only 1–2 points. Two things decide whether these prices are profitable:

- **Reviewer productivity.** The baseline $0.35/min implies about 8 review-minutes per media-minute at a ₹25k/month salary ([AmbitionBox](https://ambitionbox.com/profile/senior-subtitle-editor-salary), dated Mar-2023). At 4 review-minutes the cost halves.
- **The language mix.** Rare pairs cost far more.

**Volume capacity check.** At 100,000 media minutes a month, caption review alone at about 8 review-minutes per media-minute needs roughly 800,000 review-minutes. That is about 95 full-time reviewers at 8,400 productive minutes each, before any translated-language review. It is a staffing plan, not a pricing question. Confirm desk capacity before quoting that volume. This is Round 1's "unproven 24/7 human correction desk" gap.

---

## 15. Customer acquisition offers by segment: let the buyer test on their own audio

The pattern that works across this market is the same everywhere: free trial hours, then a transparent hour pack, then an annual commitment discount. Three examples:
- Ai-Media gives a 10-hour LEXI Translate trial.
- Boostlingo gives a free 1-hour tier.
- SyncWords cuts its rate from $30 to $22.50 per hour on annual volume.

([LEXI Translate](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf); [Boostlingo](https://boostlingo.com/solutions/multilingual-events/ai-captioning/); [SyncWords](https://www.syncwords.com/pricing/))

mSUBS should copy that pattern, with one change: make every trial run on the buyer's own audio in their own languages, because that is where mSUBS's advantage must show.

**How the costs below are estimated.** Compute costs come from section 14. Staff time is shown in hours, because Infoesearch's internal day rates are not known.

| Segment | Offer | Customer benefit | Estimated acquisition cost | Conversion objective | Risks / guardrails | Permanent or promotional |
|---|---|---|---|---|---|---|
| Broadcasters (India regional, news) | 2-hour parallel-feed test against the incumbent on a non-critical channel, AI-only plus 30 minutes human-corrected; signed acceptance checklist (latency, NER sample, reconnect) | Proof in their own chain without switching | Compute < $20; 3–5 engineering days; partner-encoder time | Paid technical POC (fee credited to year 1), then channel proposal (14.3) | Do not offer until the 608/708 partner path works; cap free engineering; no uptime promise before failover tests | Promotional, by invitation |
| OTT platforms (India back catalogue, MIB 36-month window) | "Compliance sprint": 60 free minutes of SDH/CC on a title of their choice, QC report with rule IDs, delivery package; then a fixed per-minute catalogue quote | See QC-grade captions and a defensible audit trail | Compute < $2; reviewer time ~2–6 h; account management | Catalogue contract at $0.85–1.00/min reviewed (volume) | NDA, content security (TPN not yet held: disclose); no free full catalogue | Permanent for qualified accounts |
| NPFP / PLV vendors (subcontract) | One episode set per language at the volume rate, with linguist sign-off logs | Indian-language capacity with QC evidence | Reviewer time; pilot discount | Master subcontract per language | Vendor may use the pilot as free production: bill the pilot | Permanent |
| Government / public meetings (India municipal; US councils) | One meeting up to 2 hours: Live Text on a QR page, transcript, draft minutes; optional 30-minute human-corrected segment | Shows names, local language, minutes saved | Compute < $10; 2–4 h of setup + language prep | Annual meeting-hour block (e.g. 250 h); no minimum booking | Some policies require human CART: offer through a partner; data-handling terms; validate the jurisdiction's rules before any compliance claim | Pilot is promotional; "no minimums" is permanent |
| Event organisers / AV companies | 60 free live minutes with 2 target languages and ≤100 viewers, self-serve; AV partners get a reseller demo account and co-branded QR page | Experience the attendee journey | ~$5 compute per trial; support for the first event | Event pack ($550 / 10 h) or partner reseller agreement | Support-heavy first events; cap trials per account | Free minutes permanent; partner demo permanent |
| Localization agencies | 3 assets or 60 media minutes with glossary setup, team workspace, API walkthrough, QC report | Compare correction effort and margin against current tools | Compute < $2; 4–8 h solutions time | Volume tier + Team plan; reseller margin after delivery is proven | Pilot used as free production; IP terms | One-time partner offer |
| Enterprises (town halls, training) | 60 free live minutes with branding + 1 target language; "bring your own meeting" (any platform's audio) | Indian-language captions that Teams/Zoom do not cover well | ~$5 compute; light support | Enterprise platform fee + usage | Must beat bundled Teams/Zoom/Meet on language and display, not on price | Permanent self-serve trial |
| Universities / education | Hybrid pilot: one lecture series with monitored live correction, no booking minimum; CART through a partner where an accommodation requires it | Accessibility without CART minimums | Desk hours at cost | Semester or annual contract; join multi-award contracts | Auto captions are not accepted as accommodation at some universities ([UMich](https://accessibility.umich.edu/training/videoconferencing)) | Pilot promotional |
| Developers / API | 500 free minutes, sandbox key, published benchmark on Indian audio | Test on their hardest audio | ≤$5 compute per account | Committed-use API plan | Abuse limits; price above Sarvam only where accuracy is proven | Permanent |
| Competitor switchers (all segments) | Balance-matching (up to 500 min of unused competitor allowance); 60-day overlap | Lower switching cost | Revenue forgone, capped | Annual plan | Ask for proof of the competitor balance; time-box it | Promotional (quarterly campaign) |

---

## 16. Homepage and product messaging: AI plus human quality, measured per language

### 16.1 Positioning statement (recommended)

> For OTT platforms, broadcasters, event producers and public bodies that need captions and subtitles people can rely on in Indian and global languages, including speakers who switch languages mid-sentence, mSUBS is the AI captioning and subtitling platform with a human review desk built in. Unlike global platforms that list Indian languages as items on a 100-language menu, mSUBS checks every file against QC rules, lets editors correct live lines before viewers see them, and publishes how it measures accuracy.

The last clause becomes true only when mSUBS publishes its NER/WER method and its results on a public test set. Until then, the line reads "…and shows you its accuracy on your own audio before you buy."

### 16.2 Claims rules

The following claims must not be made:
- No "99.8%", "99.9%" or any accuracy guarantee. The 99.8% figure is a company target, not a measured result.
- No "lowest price".
- No "Indian-language leader" until a comparable public benchmark exists. The Voice of India set ([arXiv 2604.19151](https://arxiv.org/pdf/2604.19151)) is the route to one.
- No "broadcast-ready", "FCC-compliant", "Ofcom-compliant" or "MIB-compliant" until 608/708 output is certified and each claim has had jurisdiction-specific legal review.
- No "native integration" with Zoom or Teams where only audio capture is used.

### 16.3 The twelve headlines

| # | Placement | Copy | Notes / proof required |
|---|---|---|---|
| 1 | Corporate positioning statement | mSUBS is the captioning and subtitling platform that pairs AI speed with a human review desk, so audiences can rely on what they read in Indian and global languages, live or recorded. | Short form of 16.1 |
| 2 | Main homepage headline | Captions and subtitles your audience can trust, in every language they speak | No accuracy number until the NER method is published |
| 3 | Homepage subheadline | Live and recorded. AI speed, editors on the lines that matter, and a QC check on every file. | Live review hold, QC rule IDs (company-supplied) |
| 4 | AI Edition headline | Live captions, translation and subtitles in minutes, priced by the minute | Published rates; 60 free minutes |
| 5 | Enterprise Edition headline | AI for volume. People for the lines that matter. With an SLA you can hold us to. | SLA terms only after Round 1 failover tests |
| 6 | Live Captioning headline | Live captions you can correct before your viewers see them | Review hold demo; latency measured |
| 7 | Live Translation headline | Add languages, not invoices | Per-language rates with a total cap; unlimited viewers |
| 8 | Broadcast solution headline | Captions that fit the chain you already run. Prove it on a parallel feed first. | Publish only after certified 608/708 output via a partner encoder |
| 9 | VOD localization headline | Subtitles and SDH that pass QC the first time, in Hindi, Telugu and beyond | QC report sample; TTML/IMSC output to verify |
| 10 | Speech-to-text headline | Every word spoken, on every screen, as it happens | QR Live Text; transcript and draft minutes |
| 11 | Enterprise hybrid quality headline | Choose AI-only or human-reviewed by file, channel or event, and see the QC log for each | Review-desk capacity confirmed |
| 12 | API developer headline | Speech-to-text tested on the audio others get wrong | Only once benchmark results on a public Indian-language set are published |

### 16.4 Five positioning approaches compared

| Approach | Lead message | Best for | Evidence for it | Risk for mSUBS now | Verdict |
|---|---|---|---|---|---|
| AI-first | Fast, cheap, automatic | Creators, developers | Self-serve vendors convert on "free, no card" ([Happy Scribe](https://www.happyscribe.com/subtitle-generator?locale=es)) | Commodity: Indian creator tools sell at ₹1–4/min; ASR is $0.002–0.008/min | Use only for the self-serve funnel |
| Enterprise-first | Security, SLA, scale | Large enterprises, governments | ENCO "Accurate. Secure. Proven" (baseline) | No TPN, no proven SLA, no redundancy yet | Not yet credible |
| Broadcast-first | Broadcast-grade captions in your chain | Broadcasters | AI-Media's encoder-led growth (8,000+ encoders) ([investorpa](https://investorpa.com/announcement/333519/)) | 608/708 insertion missing (Round 1 gap) | Becomes viable after Round 1 delivery |
| Cost-efficiency-first | Same result, less money | Universities, councils, agencies | Buyers state cost and minimums as pain ([LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf)) | Invites a price war; user rule: do not compete purely on price | Use as a proof point, not the headline |
| **AI + human quality-first** | AI speed with editors on the lines that matter, measured per language | OTT, events, public bodies, education, agencies | Hybrid demand: 55% of live-ASR users cite inaccuracy ([3Play SOC 2024](https://go.3playmedia.com/hubfs/WP%20PDFs/2024%20State%20of%20Captioning%20Report%20by%203Play%20Media_Remediated.pdf)); Netflix rejects machine-only assets; Indian courts and Lok Sabha run AI with human vetting ([ThePrint](https://theprint.in/judiciary/a-huge-resource-in-a-first-sc-uses-ai-for-live-transcription-of-its-hearings/1387496)) | Desk capacity unproven | **Recommended** |

**Recommendation.** Use the AI + human quality-first approach, with Indian and code-switched languages as the proof point and cost-efficiency as the supporting argument.

This is the only approach that rests on three things together:
- what mSUBS has already built (live review hold, QC rule IDs, review queues, Enterprise review);
- where buyers state their pain (inaccuracy, minimums, cost);
- the direction buyers are moving: studios and courts require human-in-the-loop.

Plan to move toward "broadcast-first" for the broadcaster segment once Round 1's insertion and redundancy work ships.

---

## 17. Industry landing-page strategy: 15 pages

Publish each page only after its proof points exist. "Testimonials needed" lists the reference customers each page must secure; none exist yet that this research could verify. Competitors are named for internal targeting only; on public comparison pages, use only verifiable, dated facts.

| # | URL | Audience | Headline | Supporting headline | Benefits | Features | Proof points required | Testimonials needed | Pricing presentation | CTA | FAQ | Competitors | SEO keywords |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | /live-captioning | Event, corporate, education | Live captions you can correct before viewers see them | Speaker labels, QR viewing, transcripts, SRT/VTT | Accuracy control; accessibility | Review hold; styling; OBS/YouTube; transcript | Latency p50/p95; sample NER per language | Event producer; university | $0.25/min published; 60 free min | Start free | Delay? Languages? Phones/screens? Transcript? | StreamText, 3Play, Verbit | live captioning, real-time captions |
| 2 | /live-translation | Conferences, associations, government events | Add languages, not invoices | Falling per-language rates with a total cap | Budget certainty | QR language picker; glossary; unlimited viewers | Language-pair matrix; latency | International conference | $0.25 + $0.20/$0.15/$0.10 per language; cap $1.20; event pack $550 | Test live translation | How many languages? Viewer limits? Glossary? | SyncWords, Wordly, KUDO, Interprefy | live translation captions, multilingual event captions |
| 3 | /live-speech-to-text | Town halls, meetings | Every word spoken, on every screen | Text record without full captioning | Simple, cheap | Rolling text; timestamps; export | Noisy-room demo | Municipal clerk | $0.15/min | Try Live Text free | Video needed? Speakers? Search? | Otter, Teams, StreamText | live speech to text, real-time transcription |
| 4 | /public-meeting-captioning | Municipal corporations, councils (India, US) | Every public meeting, captioned and minuted | Platform-independent live text + draft minutes | No minimums; minutes saved | QR display; archive; minutes draft; human-corrected option | Real meeting pilot; names/acronyms | Council or municipal corporation | Per-meeting and annual hour blocks | Book a meeting pilot | Multiple speakers? Minutes? Records retention? Compliance (jurisdiction-specific)? | Granicus, CivicPlus, BoxCast, eScribe | council meeting captions, public meeting transcription |
| 5 | /government-legislature | Assemblies, departments | Proceedings captioned in the languages members speak | AI with a human desk for the record | Multilingual access; record quality | Speaker ID; glossary; human correction; retention controls | Security pack; ISO 27001; language tests | State assembly / department | Proposal (market 3) | Request a briefing | Data location? On-prem? Human review? | Sansad Bhashini model, ENCO, AI-Media | legislative captioning, assembly transcription |
| 6 | /broadcast-captioning | TV engineering, news | Captions that fit the chain you already run | Prove it on a parallel feed | Low switching risk | Partner-encoder output (once certified); monitoring; redundancy; AI-only or human-corrected tiers | Certified 608/708 path; failover report | Regional broadcaster | Proposal by components (14.3) | Book a parallel-feed test | Standards? Latency? SLA? Encoders? | AI-Media, Planetcast/BroadStream, ENCO, Verbit | broadcast closed captioning, live TV captions India |
| 7 | /ott-captioning-sdh | OTT platforms (India) | Captions and SDH for your catalogue, QC-checked | Built for accessibility programmes with long deadlines | Audit trail; volume price | SDH/CC tracks; QC rule IDs; delivery packages; TTML (to verify) | QC report sample; style-guide conformance | OTT operations lead | Per-minute reviewed, volume tiers | Request a compliance sprint | Formats? Reading speed? Reviewer languages? MIB scope (validate)? | ZOO India, PFT, VerboLabs | OTT subtitling India, SDH captions Hindi |
| 8 | /localization-agencies | LSPs, NPFP/PLV vendors | Your linguists, twice the throughput | AI drafts and QC inside your workspace | Margin; capacity | Review queues; glossary; API; white-label (later) | Reviewer productivity data | Agency head | Volume rate + Team plan | Become a partner | Multi-client? API? White-label? | CaptionHub, Smartcat, Matesub | subtitle automation for agencies |
| 9 | /vod-subtitles | Producers, publishers | Subtitle files that pass QC the first time | More than an SRT | Less rework | Upload; edit; QC; SDH; formats; delivery packages | Sample file comparison | Post-production house | $0.15/min; Studio plans | Get 60 free minutes | Formats? Translation pricing? Batch? | Rev, Happy Scribe, Sonix, Maestra | automatic subtitles, SRT generator |
| 10 | /indian-language-subtitles (+ programmatic /create-telugu-subtitles-for-english-video etc.) | Creators, edtech, agencies | Hindi, Telugu and the way people actually mix them | Code-switched speech handled as spoken | Accuracy where others fail | Indian-language models; Hinglish; translation | Public benchmark results | Edtech producer | $0.15/min + $0.10/target | Try your hardest file | Which languages? Mixed speech? | Captiq, AutoCap, IndianSubtitles, Happy Scribe | Telugu subtitles, Hinglish captions |
| 11 | /events-av-partners | AV and event-production companies | Offer multilingual captions under your brand | Referral or resale, your choice | New revenue | Partner demo account; co-branded QR; partner pricing | Partner case | AV company | Referral fee / reseller discount (terms to set) | Apply as partner | Margins? Support? Branding? | Wordly (Encore, Freeman), KUDO | event captioning partner program |
| 12 | /education | Universities, colleges | Human-checked live captions without booking minimums | Hybrid for accommodations, AI for everything else | Cost; reliability | Monitored correction; LMS/Zoom capture; CART via partner | Pilot results; accessibility office sign-off | Disability services lead | Hybrid per minute; semester packs | Book a lecture pilot | Accepted as accommodation? CART option? | Verbit, 3Play, AI-Media | university live captioning |
| 13 | /enterprise-hybrid | OTT, enterprises | AI for volume. People for the lines that matter. | Choose the quality level by file, channel or event | Control cost and risk | Review queues; audit trail; SLA; SSO | QC methodology; NER method | Enterprise media team | Proposal; platform fee | Book a POC | Every line reviewed? Methodology? SLA? | Verbit, 3Play, AI-Media | human-reviewed captions, hybrid captioning |
| 14 | /speech-to-text-api | Developers | Speech-to-text tested on the audio others get wrong | Streaming + batch, Indian and code-switched | Accuracy; support in IST | REST/WebSocket; diarization; timestamps; webhooks | Public docs; benchmark; uptime | SaaS developer | $0.010 batch / $0.015 streaming; 500 free min | Get API key | SDKs? Limits? Billing? | Sarvam, Deepgram, AssemblyAI, Gnani | Hindi speech to text API, Telugu ASR API |
| 15 | /compare (e.g. /compare/syncwords, /compare/wordly) | Buyers evaluating | An honest comparison, dated | Prices and features as published, with sources | Fewer surprises | Comparison tables with dates | Every row sourced and dated | — | Side-by-side scenario costs | Run a side-by-side test | How was this checked? | Named competitor | [competitor] alternative, [competitor] pricing |

---

## 18. Customer acquisition and sales strategy: test on their feed, enter through partners, keep billing honest

### 18.1 Six acquisition motions in parallel, weighted by speed to revenue

**1. Product-led self-serve (markets 1–2).**
- Free live and recorded minutes, no card.
- Published per-minute rates.
- Programmatic SEO pages for Indian language pairs, copying Happy Scribe's `/create-[language]-subtitles-for-[language]-video` pattern ([Happy Scribe](https://www.happyscribe.com/create-romanian-subtitles-for-english-video)), which no competitor uses for Indian languages.
- This motion feeds the other five and costs little.

**2. Event and AV channel (market 2).**
- Copy Wordly's two-tier programme: a referral fee for partners who only introduce, and a reseller discount for partners who sell ([Wordly partner program](https://www.wordly.ai/partner-program)).
- Recruit Indian and Gulf AV and event-services firms, the regional equivalents of Encore and Freeman.

**3. OTT and studio subcontracting (market 3, recorded).**
- Sell Indian-language capacity with QC logs to NPFP and PLV vendors. ZOO India runs Chennai and Mumbai facilities, and Iyuno, PFT and VerboLabs are also candidates.
- Do this while pursuing TPN Blue Shield, then Gold Shield.
- In parallel, approach Indian OTT platforms directly with "compliance sprints" timed to the MIB 36-month window, which runs to about Feb 2029.

**4. Broadcast through encoder partners (market 3, live).**
- Become a certified cloud caption source for encoders that already accept third-party feeds:
  - ENCO's EN848/CloudCap accepts "human or AI-powered captioning services" ([TV Technology](https://www.tvtechnology.com/news/nab-show-enco-debuts-cloudcap-delivery-network-for-captioning-services));
  - Link Electronics (Aberdeen's route);
  - Harmonic XOS (NCI's route) ([SVG](https://www.sportsvideo.org/2025/03/28/nab-2025-nci-and-harmonic-join-forces-to-make-captioning-easier-than-ever/)).
- Treat Planetcast as both a rival and a possible partner. Its owned stack lacks a verified Indian-language engine.

**5. Public sector and education (market 3, plus market 1 Live Text).**
- **US:**
  - Join multi-award convenience contracts. Georgia Tech awarded 24 vendors.
  - Target re-procurements: the Iowa State and UConn contracts expired on 30-Jun-2026 ([ISU](https://www.procurement.iastate.edu/contract/verbit); [UConn](https://purchasing-procurement.media.uconn.edu/wp-content/uploads/sites/49/gravity_forms/9-29f2a33b0ee54b7f9e538e8d4dccd0a5/2023/04/Contract-Award-Karasch-Associates-Professional-Services-for-the-Deaf-and-HoH.pdf)).
  - Approach councils unhappy with their platforms (the Clarksville pattern).
  - Do this before the ADA Title II dates of 26-Apr-2027 and 26-Apr-2028.
- **India:**
  - Municipal corporations, state assemblies, universities and government events, pursued as a Bhashini-ecosystem partner or as a commercial alternative.
  - No Indian tender evidence was found, so this is an inference.
- **All jurisdictions:** validate every compliance argument with jurisdiction-specific legal review first.

**6. Proof marketing.**
- Publish an "Indian-language live captioning benchmark": mSUBS and named global APIs on the public Voice of India set plus a code-switched set, with the method published.
- This copies 3Play's State of ASR lead magnet ([3Play](https://www.3playmedia.com/resources/rs-2025-asr/)) in a space nobody holds.
- Exhibit inside partners' booths (the SyncWords model) at Broadcast India, CABSAT and IBC.

### 18.2 Systematic win-back playbook

| Source competitor | Trigger | How to detect it | Play | Offer |
|---|---|---|---|---|
| Granicus / CivicPlus | Reliability failure; captioning add-on fee; renewal | Council agendas and minutes (Citizen Portal-style monitoring) | Platform-independent captions + minutes | Per-meeting pilot; no minimums |
| CART providers | Rate rise; cancellation dispute | Public contract amendments (e.g. LA $87 → $102 → $120/hr) | Hybrid desk pilot | 15-minute increments; free cancellation up to 24 h |
| SyncWords / Wordly / KUDO | Multi-language event budgets; pack expiry | Event announcements listing languages | Scenario cost comparison | Event pack; balance-matching |
| AI-Media / Verbit (broadcast) | Contract renewal; human-service cuts | Renewal cycles; AI-Media legacy services −35% (company-reported) | Parallel-feed test | Paid POC credited to the contract |
| 3Play / Rev / Happy Scribe (recorded) | Volume growth makes list prices painful | Inbound "alternative" searches | Reviewed captions at $1.00 with QC report | 100-minute price-match test |
| University contracts | Expiry dates (30-Jun-2026 cohort) | Procurement portals | Join multi-award | Pilot + contract rate card |
| Indian OTT | MIB accessibility programme planning | Trade press (e.g. JioStar, Netflix coverage) | Compliance sprint | 60 free reviewed minutes |

### 18.3 Sales process for market 3

Enterprise and broadcast deals follow one gated sequence:

1. **Discovery.** Record languages, hours, chain, formats and policy constraints.
2. **Technical fit check.** Confirm format, transport and latency requirements against what has been certified.
3. **Test on the buyer's audio or parallel feed,** with a written acceptance checklist.
4. **Two-tier proposal** (AI-only and human-corrected), priced by components (14.3).
5. **Security and procurement pack:**
   - ISO 27001 (company-supplied);
   - TPN status, stated honestly;
   - DPA;
   - architecture.
6. **Pilot-to-contract conversion,** with a fee credit.

Never discount below the floor. Trade price for commitment: volume, term and prepayment.

---

## 19. 90-day execution roadmap

Every target below is a **planning assumption, not a forecast**. The weeks start from the date the plan is approved.

| Week | Activities | Targets (planning assumptions) | Pipeline target (cumulative, USD) | Revenue target (cumulative, USD) | KPIs |
|---|---|---|---|---|---|
| 1 | Product truth audit: feature inventory vs this report's matrix; language list; latency test plan; confirm QR/browser view, glossary and formats (TTML/SCC) | 1 signed inventory | 0 | 0 | 100% of features classed Have / Improve / Build |
| 2 | Internal COGS: measure GPU streams per card, review-minutes per media-minute (3 content types), support time per event; set floors | Floors approved | 0 | 0 | Cost per minute known for the top 5 languages |
| 3 | Benchmark: run mSUBS + 3 global APIs on Voice of India (where licensed) + an internal code-switched set; draft NER method | Method draft | 0 | 0 | WER/NER per language measured |
| 4 | Publish the price card (14.2); build 6 landing pages (Live Text, Live Caption, Live Translate, VOD Subtitles, Public meetings, OTT SDH); self-serve free minutes | 6 pages live | 10k | 0 | Sign-ups; trial activation |
| 5 | AV/event channel: recruit 10 AV/event firms (India, Gulf); partner demo accounts | 10 conversations, 3 partner LOIs | 30k | 1k | Partner-sourced events booked |
| 6 | Public-meeting pilots: 3 municipal/assembly/university pilots (India) + 2 US council outreach targets | 3 pilots run | 50k | 2k | Pilot-to-proposal rate |
| 7 | OTT compliance sprints: 8 Indian OTT platforms contacted; 3 sprints run | 3 sprints | 80k | 3k | QC report acceptance |
| 8 | NPFP/PLV subcontract pitches (ZOO India, Iyuno, PFT, others); start TPN Blue Shield self-assessment | 4 meetings, 1 paid pilot | 110k | 6k | Pilot margin vs floor |
| 9 | Publish the benchmark + NER method (if results support it); launch comparison pages | 1 report published | 130k | 8k | Report downloads; inbound demos |
| 10 | Broadcast: encoder-partner technical talks (ENCO, Link, Harmonic, Planetcast); 1 parallel-feed test scheduled once 608/708 works (Round 1) | 2 partner talks | 160k | 10k | Partner certification steps |
| 11 | Trial conversion reviews; annual-pack offers; balance-matching campaign | 10 reviews, 5 proposals | 180k | 14k | Trial → paid conversion |
| 12 | Enterprise procurement packs (security, SLA draft, architecture) for the top 3 opportunities | 2 late-stage deals | 200k | 18k | Stage-4 deals |
| 13 | Board review: margins vs floors, win/loss, language quality, desk capacity; reset prices | 5–8 paying accounts | 200k qualified | 15–25k booked | Gross margin ≥ target; CAC per segment |

---

## 20. Competitor-to-mSUBS feature gap matrix

Status is **company-supplied** and not independently verified.
- **Have**: built, per Infoesearch.
- **Improve**: exists partly, or is unproven.
- **Build**: missing.

Priority:
- **P0**: needed in the first 90 days or for first sales.
- **P1**: within 3–9 months.
- **P2**: on demand.

| Capability | Competitor benchmark | mSUBS status | Priority | Acceptance criteria |
|---|---|---|---|---|
| Live STT / live captions | StreamText, AI-Media, Verbit | Have | P0 | p50/p95 latency measured per language |
| Live editing with review hold | No comparable public claim found | Have | P0 | Demo-ready; latency impact measured |
| Indian-language / code-switched ASR (Telugu 7.1% CER internal) | Gnani 10 languages + Hinglish; Sarvam 22 | Have (internal) → **Improve** proof | P0 | Results on a public benchmark (Voice of India) |
| Published NER/WER method per language | AI-Media "LEXI Text Lab" (self-measured) | **Build** | P0 | Method document + per-language results |
| QR / browser audience page with language picker | Wordly, SyncWords, KUDO, ENCO | Verify (not in brief) → Build if absent | P0 | No app or account; unlimited viewers |
| Glossary / custom vocabulary | Wordly, ENCO, Maestra | Verify → Build | P0 | CSV upload; per-event glossary |
| Usage dashboard, transparent billing, rollover | Rev, Maestra (and complaints about them) | Verify → Build | P0 | Minutes by language; renewal reminders |
| QC rule IDs, SDH/CC, timing checks, review queues, delivery packages | Not advertised at self-serve price points | Have | P0 | Sample QC report published |
| SRT/VTT export | Universal | Have | P0 | — |
| TTML1 / IMSC1.1 / SCC / EBU-STL | Netflix spec; Sonix, AI-Media | Verify → Build | P0 (OTT) | Validated against the Netflix Timed Text spec |
| Human review desk (recorded) | Rev, 3Play, Happy Scribe | Have (Enterprise) → Improve capacity | P0 | Review-minutes per media-minute measured |
| Monitored live correction desk (24/7) | Verbit, Red Bee, AI-Media (shrinking) | **Improve** (desk unproven) | P0 | Staffed pilot; shift rota; capacity plan |
| Draft minutes from transcript | CivicPlus AI Minutes (Oct-2026) | Build | P1 | Agenda-aware draft |
| OBS / vMix overlay; Zoom / Teams capture guides | spf.io, Videolinq, Wordly apps | Build | P1 | Tested guides; no "native" claim |
| SRT / HLS / CMAF ingest and caption output; MediaLive | SyncWords; Round 1 gap | **Build** | P1 | Protocol table; latency; reconnect |
| CEA-608/708 via encoder partner | AI-Media, ENCO EN848, Link, Harmonic | **Build (partner)** | P1 | Certified output on one encoder |
| OP-47 / DVB Teletext / DVB-Sub | AI-Media Alta, VoiceInteraction | Build on demand | P2 | Only against a signed broadcaster spec |
| Redundant two-region capacity | All broadcast vendors | **Build** | P1 | Failover test report |
| TPN (Blue → Gold Shield) | ZOO, TransPerfect | **Build** | P1 | Blue Shield assessment filed |
| Automatic language detection mid-stream | ENCO (50 languages, IBC2026) | Improve (code-switching exists) | P1 | Switch detection measured |
| Speaker change markers; caption positioning around graphics | Verbit, AI-Media LEXI 3.0 | Improve | P1 | Broadcast caption style rules |
| Public API docs, sandbox, webhooks | Deepgram, AssemblyAI | Improve | P1 | Public docs + quickstart |
| SSO, roles, audit trail | Rev, CaptionHub | Improve | P1 | SSO for Enterprise |
| On-prem / appliance | ENCO Sierra, AppTek, AI-Media LEXI Local | Build on demand | P2 | Signed demand |
| AI voice translation / dubbing | AI-Media LEXI Voice, KUDO, ENCO enSpeak | Deferred (per brief) | P2 | — |
| Desktop app | Simon Says (on-prem VM) | Have | — | — |
| ISO 27001 | TransPerfect certifications page | Have (company-supplied) | — | Mapped to TPN controls |

---

## 21. Answers to the 25 strategic questions

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | What exactly are competitors selling? | Four distinct things, at four price levels: <br>• ASR APIs at $0.0017–0.0077/min. <br>• Self-serve recorded subtitles at $0.03–0.25/min. <br>• Live AI captions and translation at $0.27–2.50/min. <br>• Human and hybrid services: live $0.60–2.45/min; recorded $1.00–15.99/min. <br>Broadcast vendors also sell the plumbing (encoders, iCap, CloudCap). Localization giants sell studio-certified labour. | Sections 2, 8 |
| 2 | Which features are customers paying for? | Five things: <br>• Delivery into existing workflows (encoders, Zoom/Teams, YouTube, LMS). <br>• Human assurance (CART, human-verified captions, live correction). <br>• Multilingual reach for live audiences (QR, language picker). <br>• Compliance-ready formats and turnaround. <br>• Predictable billing. | [3Play](https://www.3playmedia.com/Pricing-List/); [Wordly](https://www.wordly.ai/pricing); [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx) |
| 3 | What are the strongest features in the global market? | <br>• Broadcast insertion (CEA-708, OP-47/Teletext over SDI/2110/SRT). <br>• Speaker ID and caption positioning. <br>• Automatic language detection across 50 languages (ENCO). <br>• QR audiences with no app. <br>• SRT/HLS ingest under 2 s (claimed). <br>• AI voice translation. <br>• Human-correction tiers. | [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta); [SVG](https://www.sportsvideo.org/2026/09/09/ibc-2026-enco-debuts-automatic-language-detection-and-voice-translation/); [SyncWords](https://www.syncwords.com/solutions/broadcast/) |
| 4 | Which competitors have the best product experience? | Not measured: no hands-on tests were run. On public evidence: <br>• **Strongest self-serve journeys:** Happy Scribe (G2 support 10.0, card-free trial) and Rev (fully published prices). <br>• **Lowest-friction live journeys:** Wordly and SyncWords. <br>• **Highest-friction:** KUDO and Interprefy (sales-led). | [G2](https://www.g2.com/compare/happyscribe-vs-verbit); [Maestra on KUDO](https://maestra.ai/blogs/kudo-alternatives) |
| 5 | Which competitors have the best live captioning? | No independent benchmark exists. <br>• **Broadcast:** AI-Media (8,000+ encoders; 68.5% of iCap minutes are LEXI, company-reported). <br>• **AI + human:** Verbit (Captivate + VITAC). <br>• **Regulated UK TV:** Red Bee. <br>Every accuracy figure is self-measured. | [investorpa](https://investorpa.com/announcement/333519/); [SVG](https://www.sportsvideo.org/2025/06/13/verbit-launches-industry-first-speaker-identification-for-live-asr-broadcast-captions/) |
| 6 | Which have the best multilingual live subtitling? | <br>• **SyncWords:** broadcast outputs, per-output pricing, human add-on. <br>• **Wordly:** all-language pricing; Zoom, Teams and Cvent integrations. <br>• **KUDO and Interprefy:** AI voice plus human interpreters. <br>• **AI-Media Alta:** for broadcast, up to 6 languages per channel. | [SyncWords](https://www.syncwords.com/pricing/); [Wordly](https://www.wordly.ai/translation-software); [Alta](https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta) |
| 7 | Which have the best speech-to-text capabilities? | <br>• **At the API layer:** Speechmatics (powers Red Bee and NCI), Deepgram, AssemblyAI and Soniox are cheapest. <br>• **For Indian languages:** Sarvam (22 languages) and Gnani (10 + Hinglish) claim coverage. <br>• **Independent tests:** global APIs fail on Tamil and struggle on Telugu, Malayalam and Kannada. Hindi is near-solved. <br>• **mSUBS:** 7.1% CER on Telugu is an internal result, not yet comparable. | [arXiv 2604.19151](https://arxiv.org/pdf/2604.19151); [Sarvam](https://www.sarvam.ai/speech-to-text) |
| 8 | Which have the strongest broadcast integrations? | <br>• AI-Media (own SDI/IP encoders + iCap). <br>• ENCO (EN848 SDI encoder + on-prem AI). <br>• Planetcast/BroadStream (playout + Polistream encoder + VoCaption). <br>• Link Electronics + Aberdeen. <br>• Harmonic XOS + NCI. | [ENCO datasheet](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf); [Advanced Television](https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/) |
| 9 | Which offer the best AI + Human combination? | <br>• **US broadcast and education:** Verbit (VITAC/U.S. Captioning human + Captivate ASR; hybrid at $88.20/hr on a state contract). <br>• **Recorded and live correction:** 3Play ($0.60/min live correction). <br>• **UK TV:** Red Bee. <br>AI-Media's human services are shrinking (−35%, company-reported). | [SBCTC](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx); [NCSU](https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/) |
| 10 | What are their strongest USPs? | <br>• "Fits your existing stack" (SyncWords "One feed in, every audience out"). <br>• All languages for one price (Wordly, KUDO). <br>• Quantified accuracy (AI-Media 98.9%, Rev 95%+). <br>• AI + human trust (Verbit). <br>• Owned encoder base (AI-Media). | Section 7 |
| 11 | Which website messaging is most persuasive? | Outcome first ("every language"), then one proof of fit ("one feed in"), then a hybrid safety net. SyncWords' current hero is the clearest example. For compliance buyers, accuracy plus legal standard works best (3Play, Verbit). Conversion data is not public, so this is analysis, not measurement. | [SyncWords](https://syncwords.com); [Verbit Title II](https://verbit.ai/title-ii-webinar-series/) |
| 12 | What pricing attracts the most customers? | <br>• Free minutes with no card. <br>• Published per-minute or per-hour rates (Rev, SyncWords, StreamText, Verbit "from $0.15"). <br>• Prepaid packs with long validity (Wordly 12 months). <br>• Annual discounts (SyncWords $30 → $22.50/hr). <br>Customers punish auto-renewal, expiring credits and seat billing. | [SyncWords](https://www.syncwords.com/pricing/); [Trustpilot Otter](https://www.trustpilot.com/review/otter.ai) |
| 13 | Which competitors are expensive and vulnerable to a lower-cost alternative? | <br>• 3Play recorded list $2.50/min and live human $2.50/min. <br>• Rev Global Subtitles $6.49–15.99/min. <br>• Wordly $2.50/min when a buyer needs only text. <br>• SyncWords on events with many languages. <br>• Human CART at $93–147/hr with minimums. <br>• Granicus AI at ≈$1.00/min. <br>Win on proven quality, not on price alone. | Sections 8, 12 |
| 14 | What is the correct per-minute price for mSUBS live captioning? | **$0.25/min (₹15) self-serve** Live Caption; Live Text $0.15/min (₹10). Monitored live correction (human-corrected) is **$0.90/min (₹65)**. Broadcast channels are priced by proposal, from $0.50/min AI-only and $0.90/min human-corrected plus components. | Sections 14.2–14.3 |
| 15 | What is the correct per-minute price for mSUBS live subtitling? | Source captions at $0.25/min, plus **$0.20** for the 1st target language, **$0.15** for targets 2–4 and **$0.10** for targets 5–10, **capped at $1.20/min** in total. Example: 1 target = $0.45/min; 5 targets = $1.00/min. | Section 14.2; SyncWords/Wordly scenarios |
| 16 | Should we charge separately for each target language? | Yes, with falling rates and a total cap. Per-language metering alone (SyncWords) gets expensive beyond about 4–5 languages. All-language pricing alone (Wordly) overcharges single-language buyers. The cap combines both. | Note 02 scenario C; [Wordly](https://www.wordly.ai/pricing) |
| 17 | How should we price simple speech-to-text for public meetings? | Live Text at **$0.15/min (₹10)**. Sell it as per-meeting bundles and annual hour blocks with **no minimum booking** and free cancellation up to 24 h, plus transcript → draft minutes. Offer an optional human-corrected segment at $0.90/min. This sits below Granicus AI (≈$1.00/min) and well below human CART ($102–130/hr). | [Elko](https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility); [LA CAO](https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf) |
| 18 | Which services should be free, subscription-based or usage-based? | <br>• **Free:** trial minutes; viewers (unlimited); transcripts of paid sessions; QC report on samples. <br>• **Subscription:** Studio workspace plans; Enterprise platform fee (SSO, admin, support). <br>• **Usage-based:** all live minutes, translation languages, recorded processing, human review and API. <br>• **Proposal:** broadcast. | Section 14 |
| 19 | What should our free trial include? | <br>• 60 live minutes (one session, up to 2 target languages, ≤100 viewers, QR page, transcript). <br>• 60 recorded minutes, including 1 translation. <br>• 500 API minutes. <br>• A 10-minute human-reviewed sample with QC report for enterprise prospects. <br>No card required. Run every trial on the buyer's own audio. | Section 15; [Sonix](https://sonix.ai/features/automated-subtitles) |
| 20 | What features are missing from mSUBS compared with market leaders? | <br>• 608/708 broadcast insertion. <br>• OTT/packager delivery (SRT/HLS/CMAF, MediaLive). <br>• A published NER/WER method. <br>• TPN. <br>• Redundant two-region capacity. <br>• A confirmed 24/7 human desk. <br>• Speaker-change and positioning rules. <br>• OBS/vMix and Zoom/Teams guides. <br>• Draft minutes. <br>To verify: QR audience page, glossary, TTML/IMSC, usage dashboard. | Section 20 |
| 21 | What features should we develop immediately? | <br>• A published NER/WER method plus results on a public Indian-language benchmark. <br>• QR audience page with language picker and glossary (if absent). <br>• Usage dashboard with honest billing. <br>• TTML1/IMSC output. <br>• Staffed live-desk pilot. <br>Then the Round 1 broadcast items: an encoder partner for 608/708, SRT/HLS delivery, redundancy. | Section 20 |
| 22 | What should we avoid building? | <br>• Own encoder hardware (partner instead). <br>• AI dubbing and voice translation (deferred). <br>• On-prem appliances without signed demand. <br>• A creator-priced tool to fight ₹1–4/min apps. <br>• Native Zoom/Teams apps before capture guides prove demand. <br>• A human CART workforce (resell partners). | [ENCO EN848](https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf); [Captiq](https://www.captiq.io/) |
| 23 | Which competitor customers should we target first? | <br>• Multi-language event buyers on SyncWords or Wordly. <br>• Councils frustrated with Granicus or CivicPlus add-on fees and reliability. <br>• Universities re-procuring after the June 2026 contract expiries. <br>• Indian OTT catalogue owners served by agencies. <br>• NPFP vendors short of Indian-language capacity. <br>• Rev and Otter users angry about billing. | Sections 12, 18.2 |
| 24 | What offer would make customers switch to mSUBS? | <br>• A free side-by-side test on their own audio or feed. <br>• Balance-matching (up to 500 minutes of unused competitor allowance). <br>• A 60-day overlap. <br>• Paid POCs credited to the contract. <br>• Permanent terms: no minimums, no charge for failed jobs, rollover minutes, unlimited viewers, published rates. | Section 15 |
| 25 | What would make mSUBS the preferred global platform? | <br>• Publicly measured accuracy in Indian and code-switched speech, then in other underserved languages. <br>• A reliable human-correction desk at India cost. <br>• Delivery into every major chain (encoders, packagers, meeting platforms) through partners. <br>• Studio credentials (TPN, NPFP/PLV). <br>• Transparent pricing. <br>The regions not yet researched (Korea, China, Africa and others) must be assessed before claiming "global". | Conclusion; section 22.2 |

---

## 22. Source register and discovery log

### 22.1 Discovery log

| Workstream | Coverage | Status | Limitation |
|---|---|---|---|
| Phase 1 baseline (00) | 46 brands, pricing, rate card, plans | Used as baseline; 25 corrections | Not verified research |
| Broadcast & enterprise (01) | AI-Media, Verbit, ENCO, Red Bee, Telestream, Digital Nirvana, BroadStream/Planetcast, VoiceInteraction, AppTek, NCI, 3Play, Aberdeen, Link, Comprompter | Done | Vendor sites blocked; search extracts only |
| Live events & translation (02) | SyncWords, Wordly, StreamText, Videolinq, KUDO, Interprefy, Clevercast, spf.io, Boostlingo, platform bundles, CART | Done | Same |
| VOD self-serve (03) | Rev, Happy Scribe, Amberscript, Sonix, Rask, Checksub, Maestra, Simon Says, Trint, Descript, Kapwing, VEED, Amara, CaptionHub, Smartcat, Matesub, Subly, Indian tools | Done | VEED/Subly/Matesub prices unreliable |
| Localization & India (04) | Netflix/Prime programmes, ZOO, Iyuno, TransPerfect, Deluxe, Indian vendors, MIB rules, courts and Parliament | Done | MIB PDF and NPFP page not opened |
| Cost basis (05) | ASR, MT, GPU, infrastructure, human costs | Done | Several conflicts (AWS, Deepgram, ElevenLabs); no measured GPU throughput |
| Reviews (06) | Rev, Otter, Descript, Happy Scribe, 3Play, Verbit, Wordly, others | Partial | Review sites blocked; small samples |
| Marketing (07) | 3Play, Verbit, AI-Media, SyncWords, Wordly, Rev, Happy Scribe, Amberscript | Partial | Ad libraries unreachable; search budget exhausted |
| Public sector & CART (08) | US, UK and AU contracts; Indian courts and legislatures | Partial | Procurement portals blocked |
| Hands-on testing | None | Not done | No accounts, uploads or trials |

### 22.2 Research gaps and blocked sources

**Blocked sources.** Direct fetches failed for vendor sites (ai-media.tv, verbit.ai, 3playmedia.com, syncwords.com, wordly.ai, rev.com, happyscribe.com, amberscript.com, rask.ai, checksub.com, maestra.ai, deepgram.com, speechmatics.com, assemblyai.com, soniox.com, aws.amazon.com and enco.com), review sites (trustpilot.com, capterra.com), arxiv.org, web.archive.org, government portals (mib.gov.in, cityclerk.lacity.org, maine.gov, mass.gov), announcements.asx.com.au, investegate.co.uk and backlothelp.netflix.com. Every figure came from search extracts. **Spot-check each figure on the live page before external use.**

**Not found or unresolved:**
- **Broadcast and live prices:** AI-Media LEXI Text, Verbit Captivate, ENCO, VoCaption and Red Bee broadcast pricing; Wordly tiers above 10 h; KUDO, Interprefy and Boostlingo prices.
- **Studio and OTT rates:** Netflix NPFP rates for Tamil, Telugu, Malayalam, Kannada, Bengali and Marathi; SDH-specific rates; Amazon PLV rates.
- **ASR and cloud costs:** the AWS Transcribe rate conflict and Mumbai region rates; official Azure rates; MediaLive caption fees.
- **Labour costs:** measured GPU streams per L4; 2026 India reviewer salaries; UK respeaker pay.
- **Indian procurement:** GeM/CPPP award rates; Prasar Bharati rate-card figures; Sansad TV captioning status; the Supreme Court transcription vendor; Indian broadcaster caption format requirements (608/708 vs DVB/Teletext).
- **Competitor finances:** the AI-Media FY26 annual report (revenue per hour); the ZOO FY26 annual report.
- **Marketing data:** ad-library copy; follower counts beyond the baseline; message-conversion data.

**Data quality caveats:**
- **AI-Media financials** are company-reported; the currency is probably AUD.
- **Verbit enterprise pricing and plan figures** come from third parties (Vendr data reported by Sonix, a competitor) and are not verified.
- **mSUBS figures** (Telugu 7.1% CER on an internal test set, 99.8% target, ISO 27001) are company-supplied.

**Regulatory claims need jurisdiction-specific legal validation** before any compliance claim. This covers FCC (US broadcast captioning, 1-Aug-2026 display-settings rule), Ofcom (UK live subtitling quality), ADA Title II and HHS Section 504 (US), the European Accessibility Act (EU, from 28-Jun-2025), UK PSBAR (possible live-media exemption), and India's MIB OTT guidelines and TV accessibility standards, plus the RPwD Act.

**Regions not investigated:**
- South Korea, Japan, China (including domestic ASR and caption vendors), Southeast Asia, the Middle East and Gulf (including CABSAT-market vendors), Africa, Latin America, continental Europe beyond the named vendors, and Canada (CanadaBuys and parliamentary captioning).
- Competitor lists and prices for these regions are therefore incomplete.

### 22.3 Source register (principal sources; verified as search extracts on 29-Nov-2026 unless noted)

| # | Organisation | Page | URL | What it supports | Type |
|---|---|---|---|---|---|
| 1 | 3Play Media | Pricing list | https://www.3playmedia.com/Pricing-List/ | Live auto $0.60, live human $2.50, recorded $2.50/min | Vendor |
| 2 | Minnesota | 3Play cost data | https://mn.gov/admin/assets/Cost%20Data%203Play%20Media_tcm36-569448.pdf | Live human $2.30/min | Contract |
| 3 | StreamText | ASR pricing | https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing | $0.27/min live AI | Vendor |
| 4 | Aberdeen | AberCap ASR | https://aberdeen.io/abercap-asr/ | $20–40/hr live AI | Vendor |
| 5 | SyncWords | Pricing | https://www.syncwords.com/pricing/ | $30/hr per output; annual tiers | Vendor |
| 6 | Wordly | Pricing | https://www.wordly.ai/pricing | $1,500/10 h | Vendor |
| 7 | AI-Media | Alta; LEXI Voice; LEXI Recorded | https://ai-media.tv/our-products/caption-delivery/ip-caption-encoders/alta | Broadcast standards; prices | Vendor |
| 8 | LetsDataScience / investorpa | AI-Media FY26 | https://letsdatascience.com/news/ai-media-reports-50-arr-growth-in-fy26-623c8e61 | Company-reported financials (probably AUD) | Secondary |
| 9 | ENCO | EN848 datasheet | https://files.enco.com/ENCO_EN848_Platform_Datasheet.pdf | 608/708; third-party caption sources | Vendor |
| 10 | Advanced Television | Planetcast acquires BroadStream | https://www.advanced-television.com/2026/09/11/planetcast-acquires-broadstream/ | Ownership | Press |
| 11 | Business Wire | 3Play acquires Captionmax | https://businesswire.com/news/home/20220215005456/en/3Play-Media-Acquires-Captionmax | Ownership | Press |
| 12 | PR Newswire | Iyuno completes SDI | https://www.prnewswire.com/in/news-releases/iyuno-completes-acquisition-of-sdi-media-and-announces-new-company-as-iyuno-sdi-group-806636559.html | Ownership | Press |
| 13 | Slator | Dotsub closure | https://tech.slator.com/?p=90082 | Defunct | Press |
| 14 | Rev | Pricing calculator; services | https://www.rev.com/apps-and-tools/pricing-calculator | Recorded prices | Vendor |
| 15 | Sonix | Competitor pricing pages | https://sonix.ai/resources/verbit-pricing/ | Third-party competitor-reported figures | Competitor |
| 16 | Netflix | NPFP program conditions | https://npfp.netflixstudios.com/program-conditions | $7–10/min origination; EN→Hindi $9 | Buyer |
| 17 | lafibre.info | Netflix NPV 2016 card | https://lafibre.info/images/tv/201612_netflix_remuneration_traduction.pdf | Machine-only rejected; $4.50 conformance | Leaked buyer document |
| 18 | Prime Video | PLV; responsible AI | https://videocentral.amazon.com/support/delivery-specifications/localization-quality-and-responsible-use-of-ai | Vendor programme; AI guidance | Buyer |
| 19 | TPN | FAQs | https://trustedpartnernetwork.org/faqs/#for-software-providers | Blue/Gold Shield | Standards body |
| 20 | MIB | Final OTT guidelines | https://mib.gov.in/sites/default/files/2026-02/finalized-accessibility-guidelines-for-ott-platforms_0.pdf | 36 months; live exempt (via secondary) | Government (not opened) |
| 21 | DOJ | ADA Title II IFR | https://www.ada.gov/assets/pdfs/2026-ifr.pdf | 2027/2028 dates | Government |
| 22 | Sarvam | API pricing | https://docs.sarvam.ai/api/pricing | ₹30/hr | Supplier |
| 23 | AssemblyAI / Deepgram / Speechmatics / Soniox / Google | Pricing | https://www.assemblyai.com/pricing.md | ASR cost basis | Supplier |
| 24 | E2E Networks; AWS trackers | GPU prices | https://www.e2enetworks.com/gpu-cloud | GPU cost basis | Supplier / third-party |
| 25 | AmbitionBox | Subtitle editor salary | https://ambitionbox.com/profile/senior-subtitle-editor-salary | ₹25k/month (Mar-2023) | Third-party |
| 26 | arXiv | Voice of India 2604.19151 | https://arxiv.org/pdf/2604.19151 | Indic ASR benchmark | Academic |
| 27 | Trustpilot / G2 / Capterra | Review pages | https://www.trustpilot.com/review/www.rev.com | Complaints (snippets) | Reviews |
| 28 | 3Play | State of Captioning 2024 | https://go.3playmedia.com/hubfs/WP%20PDFs/2024%20State%20of%20Captioning%20Report%20by%203Play%20Media_Remediated.pdf | 55% cite inaccuracy | Vendor research |
| 29 | Verbit | NAB 2026; Title II; self-service | https://verbit.ai/self-service | Campaigns; $0.15/min | Vendor |
| 30 | Wordly | Partner programme | https://www.wordly.ai/partner-program | Referral/reseller model | Vendor |
| 31 | Citizen Portal | Elko, Clarksville, Lakeville | https://citizenportal.ai/articles/9039088/nevada/elko-county/elko-county-approves-ai-captioning-contract-to-improve-meeting-accessibility | Public-meeting prices and pains | Secondary (council records) |
| 32 | LA CAO | Captioning contract | https://cityclerk.lacity.org/onlinedocs/2025/25-0765_rpt_cao_07-07-25.pdf | $120/hr | Contract |
| 33 | NCSU; SBCTC; VHEAP; ISU; UConn | Education contracts | https://accessibility.ncsu.edu/digital-accessibility/captioning-convenience-contract/ | Hybrid and CART rates | Contract |
| 34 | Mass / Maine | CART contracts | https://www.mass.gov/doc/mcd08-cart-captioning-rates/download | $108–147/hr | Contract |
| 35 | Bar & Bench; ThePrint | Indian courts AI | https://www.barandbench.com/news/kerala-high-court-mandates-all-courts-in-state-to-adopt-ai-tool-to-record-witness-depositions | Adalat.AI; TERES | Press |
| 36 | MSEI | RBI reference rate | https://www.msei.in/markets/currency/historical-data/rbireferenceratearchives | ₹93.35 / USD | FX |

Sections 1–21 carry the remaining inline citations. The full URL list for each figure sits in the research notes 01–08.

---

## Conclusion

The research changes the question mSUBS should be asking. The question is no longer "how cheap can we be?". It is "what can we prove that nobody else has?" On cost, mSUBS's AI layer has room to spare: live AI margins stay above 70% even on cloud fallback, at prices set just under the market. Its human layer is structurally cheaper than US-staffed competitors, which lets it sell reviewed output at about half of US list prices while keeping 55–70% margin. Neither advantage converts into revenue without evidence. That means an Indian-language benchmark on a public test set, a published NER method, a staffed desk that runs at capacity, and, for broadcast, certified insertion through a partner encoder.

The two workstreams therefore depend on each other. Round 2's self-serve and live multilingual markets can start selling now and fund Round 1's broadcast engineering. Round 1's delivery is what opens the highest-value market, broadcast and enterprise proposals. The next 90 days should produce four things in that order: measured costs, a published benchmark, paying event, OTT and public-sector pilots, and one certified encoder path.
