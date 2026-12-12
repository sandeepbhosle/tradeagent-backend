# Live event, meeting and live-translation captioning competitors of mSUBS (verification and extension of Phase 1 baseline)

Check date for all items: 29 Nov 2026. Method note (read first):
- Direct page fetches to vendor sites (wordly.ai, syncwords.com, streamtext.net, videolinq.com) were blocked by this session's network policy (DNS "ENOTFOUND"), so every finding below comes from search-engine extracts of the cited URLs, not from a full page read. Short quotes are as returned in those extracts; spot-check them on the live page before any public use. To fetch the pages directly, those hosts must be allowed in the session's network settings.
- No accounts were created and no trials were started. Conversion journeys describe public flows only.
- Evidence labels used: **Verified (docs)** = vendor help centre, docs, official pricing page or official marketplace listing; **Advertised** = vendor marketing / press release only; **Third-party** = review, directory or competitor blog (weak); **Not publicly verified** = not found in this pass (not proof of absence).
- Conversions: per minute = per hour / 60. No FX conversion applied except where noted (baseline planning FX: $1 = ₹92.51; €1 = ₹101.50).

## 1. Corrections to the Phase 1 baseline workbook

### Takeaway
The biggest correction: SyncWords now publishes pricing ($30/hour pay-as-you-go, billed per language per output). The baseline marks it "Not publicly disclosed", which is wrong. Wordly and StreamText baseline prices hold. Videolinq's $0.25/min is less clear-cut than the baseline says. Several AI-interpretation vendors are missing from the baseline (KUDO, Interprefy, Clevercast, spf.io, Boostlingo), and so are the platform-bundled options (Teams, Zoom, Meet, Otter).

### Cited Findings
- SyncWords: official pricing page lists "pay as you go at $30/hour, or pre-pay an annual subscription to scale your rate down". Example tiers: 60 hours/year at $27/hour (Standard tier, $1,620 total) and 500 hours/year at $22.50/hour — [SyncWords Pricing](https://www.syncwords.com/pricing/). Baseline row (Pricing sheet line "SyncWords | Events / Broadcast / Live API … Not publicly disclosed") should be replaced.
- SyncWords bills each subtitle track or dub as its own hour. The page's example, a one-hour session with Spanish and French subtitles plus a Spanish dub, counts as three hours — [SyncWords Pricing](https://www.syncwords.com/pricing/). The same page also shows "one hour of AI captions for a live event, pay as you go: $108", which the extract does not explain — [SyncWords Pricing](https://www.syncwords.com/pricing/).
- SyncWords events page still says per-event pricing is available, depending on hours, languages and outputs, with no annual commitment — [SyncWords Events](https://www.syncwords.com/products/events/).
- Wordly: baseline "$1,500 / 10 hours" confirmed. The package "can be used for 1 event, or multiple meetings, for up to 12 months after purchasing" — [Wordly Pricing](https://www.wordly.ai/pricing). Prices for higher tiers (Pro 25h, Pro+ 50h, Corporate 100h, Corporate+ 250h, Enterprise 500+h) are not published — [Lingou review](https://lingou.de/en/blog/wordly-review); [Wordly Pricing](https://www.wordly.ai/pricing).
- StreamText: baseline $0.27/min confirmed. The support page breaks it into a $0.25/min ASR writer fee plus a $0.02/min audio connection fee, effective 05/01/2025 — [StreamText ASR pricing (support)](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing). The price was cut 30% from $0.36/min — [StreamText blog](https://streamtext.net/we-lowered-the-price-of-ai-captioning-asr/).
- Videolinq: the baseline's "$0.25/min captions" needs a caveat. Videolinq's own Capterra landing page says the $0.25/min ($15/hour) flat rate is to "use EDIT" — [Videolinq landing](https://www.videolinq.com/marketing-capterra-closed-captioning?utm_videolinq=capterra). Its competitor comparison pages say both "$0.25/minute" and that there is no charge for automated captions, which contradicts itself — [Videolinq vs SyncWords](https://www.videolinq.com/videolinq-to-syncwords); [Videolinq vs AI Media](https://www.videolinq.com/videolinq-vs-aimedia).
- MyClearText: the baseline says "Custom quote", but the homepage publishes GBP starting rates. Human captioning starts at £175/hour and AI captioning at £40/hour; hybrid is priced on request. The page may be old (search metadata ~1,486 days) — [MyClearText](https://www.mycleartext.com/).
- GRT Captioning: the baseline URL is globalrealtimecaptioning.com. The only site found was an archived grtcaptioning.com snapshot from 2019, which says "international live captioning specialists" and names the Council of Europe as a client. No current site was found, so treat GRT as possibly inactive — [Wayback 2019](https://webcf.waybackmachine.org/web/20190925184211/http://www.grtcaptioning.com).
- Aptent and Caption Tek: targeted searches returned nothing about either company. They remain "Not publicly verified" — no source.
- "Lingotion": a search returned no company by that name. It may be a misspelling. The closest live-event vendor found was **Streamlingo** (unconfirmed match) — [Streamlingo pricing](https://streamlingo.net/pricing).

### Inferences
- SyncWords' "$108 for one hour" example equals 4 × $27 (Standard tier) or 3.6 × $30. The most likely reading is one source caption track plus three translated tracks billed at $27/hour. This is an inference and must be confirmed on the page.
- Because SyncWords meters every language and output, cost rises with each language. Wordly's model is the opposite: one price covers every language. mSUBS has to choose between these two models for Live Translate.

### Gaps
- The full SyncWords pricing table was not read directly (fetch blocked). Things to confirm: what the $108 example contains, minimum billing increments, and whether captions in the source language count as an output.
- Whether Wordly's unused hours roll over, and a free 2 h/month plan reported by one third-party review. Neither could be confirmed on Wordly's site — [Wordly overview (third-party)](https://lingou.de/en/blog/wordly-review).

## 2. Product and features per company (Verified / Advertised / Not publicly verified)

### Takeaway
Most event-AI vendors now offer the same core audience experience: a QR code or link opens a browser page where each attendee picks a language, with no app or account. They differ on four things: how many languages run at once, how they bill (per language or all languages), which broadcast outputs they support (SRT/RTMP/CEA-608), and whether a human captioner can be added. KUDO and Interprefy also add AI voice (speech) translation, which goes beyond captions.

### Cited Findings
**Wordly** (independent, US; Cvent Premier Alliance Partner)
- QR code / link browser viewer, no Wordly account needed — Advertised — [Wordly blog](https://www.wordly.ai/blog/translation-services-for-conferences); [Wordly platform](https://www.wordly.ai/wordly-platform).
- 60+ languages. Some pages say "dozens"; a third-party review counts 61 — Advertised; conflicting counts — [Wordly translation software](https://www.wordly.ai/translation-software); [Lingou review](https://lingou.de/en/blog/wordly-review).
- Custom glossary — Advertised — [Wordly blog](https://www.wordly.ai/blog/translation-services-for-conferences).
- Zoom app on the Zoom Marketplace, "Wordly Translation and Captions" — Verified (marketplace + help). Installing it needs a Zoom Pro/Business/Enterprise account, Zoom's Live Streaming feature enabled, and a linked Wordly account with available minutes — [Zoom Marketplace](https://marketplace.zoom.us/apps/wqXHyNXhRQy0V5CeVTGScw); [Wordly help](https://help.wordly.ai/zoom/getting-started/installation).
- Teams listing on Microsoft Marketplace (60+ languages, captions alongside the Teams video) — Verified (marketplace) — [Microsoft Marketplace](https://marketplace.microsoft.com/en-us/product/saas/wordlyinc.wordly-for-teams). Also Google Meet and Webex — Advertised — [Wordly AI Translation Agent](https://www.wordly.ai/ai-translation-agent).
- Transcripts and summaries after the event — Advertised — [Wordly AI Translation Agent](https://www.wordly.ai/ai-translation-agent).
- SOC 2 Type II, ISO 27001 and SSO — Third-party — [Lingou review](https://lingou.de/en/blog/wordly-review).
- OBS/vMix overlay, SRT, speaker ID, latency figure — Not publicly verified.

**SyncWords** (Events, Live API; independent, US)
- Attendees scan a QR code and read captions on a web page on their own device, or tap a CC button inside the event app — Advertised — [SyncWords Live Events](https://www.syncwords.com/solutions/live-events/); [QR launch blog](https://www.syncwords.com/blog/translations-qr-in-person-event).
- Language counts differ by page: "over 60" for live captions, "100+" foreign subtitles, and 163 translation languages from EN/ES/PT/FR/DE source audio — Advertised; conflicting — [Automated captions](https://www.syncwords.com/products/automated-captions); [CMAF page](https://www.syncwords.com/products/live-ai-captions-cmaf-ingest); [Events](https://www.syncwords.com/products/events/).
- Ingests SRT, HLS and RTMP(S) without transcoding; supports HD/4K — Advertised — [Broadcast](https://www.syncwords.com/solutions/broadcast/).
- Latency: caption delay under 2 s on SRT workflows (plus 0.5 s on the video path); about 5 s on HLS — Advertised — [Broadcast](https://www.syncwords.com/solutions/broadcast/).
- Human CART add-on — Advertised — [Live Human Captioning](https://www.syncwords.com/products/live-human-captioning).
- Zoom, Teams, Panopto and LMS workflows for education — Advertised — [Education](https://www.syncwords.com/solutions/live-captions-translations-for-education).
- AWS Marketplace listing exists — [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-s7tm7p4h4vrri).
- OBS/vMix overlay — Not publicly verified in this pass.

**StreamText** (US; CART text-delivery platform)
- "Realtime Translation into 130+ Languages" (an older features page says 100+). Direct integrations with Zoom, MS Teams, Adobe Connect and YouTube — Advertised — [StreamText ASR](https://streamtext.net/automatic-captions/); [Features](https://streamtext.net/features/).
- Browser text viewer for human CART and AI captions — Advertised — [Human captions](https://streamtext.net/human-captions/).
- Cloud encoding service (caption insertion) — Advertised — [Cloud Encoding](https://streamtext.net/cloud-encoding-service/).
- QR code, glossary, speaker ID — Not publicly verified.

**Videolinq** (US)
- QR code for viewing translations on attendees' phones; 40+ languages — Third-party press — [IBC](https://www.ibc.org/production/news/live-captions-get-a-genai-makeover-with-videolinq/22058).
- 60+ languages for VOD. Live workflows take 30+ source languages, and one workflow allows up to 20 output languages. Only one captioning workflow per live channel — Verified (help centre) — [Videolinq help](https://intercom.help/videolinq/en/articles/4717628-do-you-provide-closed-captioning-service).
- Zoom → Videolinq over RTMP — Verified (help) — [Videolinq help: Zoom](https://intercom.help/videolinq/en/articles/4507410-how-to-connect-zoom-to-videolinq). Reviewers mention OBS and Ecamm. vMix not confirmed — [Capterra](https://www.capterra.com/p/191072/Videolinq/).
- Human captioning not offered as a service. Customers who use their own captioning operators pass captions over SDI — Verified (help) — [Videolinq help](https://intercom.help/videolinq/en/articles/4717628-do-you-provide-closed-captioning-service).

**KUDO** (US; AI Speech Translator plus human interpreter marketplace)
- "Unlimited languages per hour"; "Captions and/or audio in 70+ languages"; custom glossary upload; custom voices by gender; automatic language detection — Advertised (official site) — [KUDO via search](https://translate.google.com/translate?u=https%3A%2F%2Fkudo.ai%2F&hl=vi&sl=en&tl=vi&client=srp).
- Works without an app or account, including on 4G or shared Wi-Fi — Advertised — [KUDO live events](https://kudo.ai/solutions/live-events-speech-translation/).
- Native Teams, Zoom and Webex integration — Third-party only — [Interpretwise](https://www.interpretwise.com/en/blog/best-ai-interpretation-platforms-2026).
- Ownership: no 2026 acquisition found. Recent press is event sponsorships (ISE 2026, LocWorld 2026/27) — [KUDO ISE 2026](https://kudo.ai/newsroom/press-release/kudo-technology-partner-ise-2026/).

**Interprefy** (Switzerland; human remote simultaneous interpretation (RSI) plus "Interprefy AI")
- AI speech translation and captions, 80+ AI languages, 80+ meeting and event platforms. Attendees join by QR code or by a link in the meeting chat, with no download — Third-party summary of vendor claims — [Maestra KUDO alternatives](https://maestra.ai/blogs/kudo-alternatives); [Interprefy captions](https://www.interprefy.com/solutions/multilingual-live-captions-and-subtitles).
- Accuracy claim: "over 90% … Word Error Rate (WER) under optimal audio conditions" — Advertised (vendor-stated, as relayed) — [Maestra](https://maestra.ai/blogs/kudo-alternatives).
- Funding: total reported as $8.21M (PitchBook), $7.7M (Owler) or $5.28M (Tracxn). No acquisitions; latest round 2019/2020 — [PitchBook](https://pitchbook.com/profiles/company/296339-23); [Tracxn](https://tracxn.com/d/companies/interprefy/__XZpHhNwZZoppmtYwU1r7oDpilGQMl2XUUEnRbdWzRFw).

**Clevercast** (Belgium; streaming platform with AI layer)
- AI speech translation plus AI captions. AI hours are consumed per set of 8 AI languages: floor audio + 7 AI speech translations + 8 AI caption languages. "AI captions come free with AI speech translation" — Verified (official pricing FAQ; page ~700 days old) — [Clevercast Live AI Speech Translations](https://www.clevercast.com/live-ai-speech-translations/).
- On-site AI plan: real-time transcripts and speech translation shown on large screens — Verified (pricing page) — [Clevercast On-site plan](https://www.clevercast.com/pricing-plan-on-site/).

**spf.io** (US)
- Live AI translation, captions and audio in 100+ languages. Integrates with Zoom, YouTube and OBS. Projector view shows up to four languages at once — Advertised — [spf.io conferences](https://www.spf.io/solutions/conferences/); [spf.io church](https://www.spf.io/solutions/religious/).

**Boostlingo** (US; interpreting company, "AI Pro" product)
- Boostlingo AI Pro is on the Zoom Marketplace and Microsoft Marketplace/AppSource — Verified (marketplace) — [Zoom Marketplace](https://marketplace.zoom.us/apps/Z5pGh_2lQlKyFEbJKoXIIA); [Microsoft Marketplace](https://marketplace.microsoft.com/en-hk/product/wa200006923).
- Human RSI network of 17,000+ linguists in 300+ languages alongside AI captions/translation — Advertised (as relayed) — [Boostlingo AI captioning](https://boostlingo.com/solutions/multilingual-events/ai-captioning/).

**Ai-Media / Ai-Live / LEXI** (Australia, ASX-listed; Ai-Live is Ai-Media's platform that sends human captioner text to a client by URL)
- Ai-Live: online platform delivering real-time captioner text to clients — Third-party description — [GRT search result citing Ai-Live](https://www.ai-media.tv/solutions/events/).
- LEXI Text: subscription packages through the Ai-Media Cloud Services portal. LEXI Translate works with the Falcon streaming service — Verified (product one-pagers) — [LEXI Text one-pager](https://www.ai-media.tv/wp-content/uploads/LEXI_Text_OnePager-4.pdf); [LEXI Translate one-pager](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf).

**Microsoft Teams Premium** — live translated captions from 40 spoken languages. Only the organizer needs the licence — Verified (Microsoft blog) — [Microsoft 365 blog](https://www.microsoft.com/en-us/microsoft-365/blog/?p=269059); [Teams Premium](https://www.microsoft.com/en-ww/microsoft-teams/premium).
**Zoom translated captions** — included in Business Plus/Enterprise, or a paid add-on on other paid plans. 39 languages per one source — Third-party — [Inclutra](https://www.inclutra.com/knowledge/zoom-translated-captions/); [Newey](https://newey.ai/blog/zoom-translated-captions).
**Google Meet translated captions** — Business Standard/Plus, Enterprise Standard/Plus, AI Pro for Education; not on free accounts; ~69 languages. Sources conflict on whether a Gemini add-on is needed — Third-party — [Newey](https://newey.ai/blog/google-meet-translated-captions); [MirrorCaption](https://www.mirrorcaption.com/en/blog/google-meet-translated-captions-not-available).
**Otter.ai** — live meeting transcription with per-conversation caps (30/90 min/4 h by tier) — Third-party — [Castmagic](https://www.castmagic.io/blog/otter-ai-pricing).

**Human CART/STTR providers (121 Captions, MyClearText, GRT)**
- 121 Captions: "captioning word for word with only a 1 second time lag"; up to 360 wpm (an older page says 300); remote minimum booking of one hour — Advertised — [121 Captions education](https://www.121captions.com/captioning-services-what-we-do/captions-for-education/); [121 Captions guide](https://www.121captions.com/selecting-your-ideal-live-video-captioning-service/live-captioning-services/).
- MyClearText: human, AI and hybrid live captioning for "conferences and webinars to live performances and broadcasts" — Advertised — [MyClearText](https://www.mycleartext.com/).

**Speechmatics Flow / real-time**: no evidence found in this pass that it is packaged for event buyers (no QR/viewer product). It stays in the ASR-infrastructure layer as in the baseline — no new source.

### Inferences
- The QR + browser + language-picker experience is now standard; it no longer sets a vendor apart. mSUBS Live Translate needs this as a basic requirement (P0, matching the baseline).
- Real differences now: Indian-language quality (no competitor shows Indian-language depth in these sources), AI voice output (KUDO, Interprefy, Clevercast, SyncWords dubs), broadcast outputs (SyncWords), and hybrid human add-on (SyncWords, MyClearText, Ai-Media).

### Gaps
- Exact Indian-language lists per vendor were not extracted (pages not fetchable).
- OBS/vMix overlay support: confirmed only for spf.io (OBS, advertised) and Videolinq (OBS, reviewers). Not confirmed for Wordly, KUDO or Interprefy.
- Ownership/acquisition history for Boostlingo, Wordly and spf.io was not checked.

## 3. Published prices and effective rates

### Takeaway
AI-event list prices cluster into three bands. Self-serve meeting add-ons are near zero per minute: Teams $10/user/mo, Zoom ~$5/user/mo, Otter from $8.33/user/mo. Per-language metered event AI runs $0.27–$0.50/min per output (StreamText, SyncWords). All-languages event AI runs $1.00–$2.50/min (Clevercast €60–€120/h, Wordly $150/h). Human CART costs about $79–$290/h.

### Cited Findings
| Vendor / plan | Published price | Per minute | Source |
|---|---|---|---|
| SyncWords PAYG | $30/hour per language per output | $0.50/min per output | [SyncWords Pricing](https://www.syncwords.com/pricing/) |
| SyncWords Standard annual | 60 h/yr at $27/h = $1,620 | $0.45/min | same |
| SyncWords 500 h/yr | $22.50/h | $0.375/min | same |
| Wordly Starter | ~$1,500 / 10 h, all languages, 12-month validity | $2.50/min (all languages) | [Wordly Pricing](https://www.wordly.ai/pricing) |
| Wordly NGO/edu | extra 10% off Pro (25 h) and above | n/a (tier prices not published) | [Wordly Pricing](https://www.wordly.ai/pricing) (via search) |
| StreamText AI captions | $0.27/min ($0.25 ASR + $0.02 audio) | $0.27 ($16.20/h) | [StreamText support](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing) |
| StreamText human CART platform fee | $0.09/min (≤9,999 min/mo) to $0.06/min (50,000+) | $0.09–0.06 (excludes captioner labour) | [StreamText Features & Pricing](https://streamtext.net/features-and-pricing/) |
| Clevercast AI hours (general FAQ) | €120/h per set of 8 AI languages | €2.00/min | [Clevercast](https://www.clevercast.com/live-ai-speech-translations/) |
| Clevercast On-site AI | from €490 / 30 days incl. 5 AI h; extra €100/h | €1.63/min if 5 h used; €1.67 extra | [Clevercast On-site](https://www.clevercast.com/pricing-plan-on-site/) |
| Clevercast single-language enterprise | from €190 / 30 days; AI overuse €90/h | €1.50/min overuse | [Clevercast SL enterprise](https://www.clevercast.com/pricing-sl-enterprise/) |
| Clevercast single-language webinar | extra AI €60/h, min 2 h per order | €1.00/min | [Clevercast SL webinar](https://www.clevercast.com/pricing-sl-webinar/) |
| spf.io conferences | plans start at $199/month | n/a | [spf.io conferences](https://www.spf.io/solutions/conferences/) |
| spf.io denominational | from $1,200/yr (annual conferences); from $1,800/yr (presbyteries) | n/a | [spf.io Methodists](https://www.spf.io/solutions/religious/methodists/); [spf.io PCUSA](https://www.spf.io/solutions/religious/pcusa/) |
| Videolinq EDIT | $0.25/min ($15/h); volume on request | $0.25 | [Videolinq landing](https://www.videolinq.com/marketing-capterra-closed-captioning?utm_videolinq=capterra) |
| Ai-Media LEXI Voice | $30/h per language with an active LEXI subscription | $0.50/min per language | [LEXI Voice](https://www.ai-media.tv/our-products/lexi-ai-powered-captioning-tool-kit/lexi-voice/) |
| Ai-Media LEXI Translate | "affordable per-hour rates", no monthly minimum, free 10-hour trial | not disclosed | [LEXI Translate one-pager](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf) |
| Ai-Media (WA State contract, Feb 2026) | LEXI remote transcription $93.14 first hour | $1.55/min | [WA DES contract](https://apps.des.wa.gov/contracting/15422p2.26_AIMedia.pdf) |
| Ai-Live (third-party schedule, undated) | $89/h, 1-h minimum, 30-min increments; +$25/h per extra translation language | $1.48/min | [vheap.org](https://vheap.org/ai-media/) (Third-party) |
| KUDO AI | PAYG, monthly hour-based AI plans, annual from 50 h/yr; prices not published | Not publicly disclosed | [KUDO pricing](https://kudoway.com/pricing) |
| Interprefy | custom; hourly, daily and 12-month plans; unused hours do not roll over (third-party) | Not publicly disclosed | [Interprefy FAQ](https://www.interprefy.com/faq); [Siteefy](https://siteefy.com/tools/interprefy) |
| Boostlingo AI Pro | "Basic" 1 hour free; monthly/yearly billing ("save up to 51%" yearly); paid tier prices not extracted | Not publicly disclosed | [Boostlingo AI captioning](https://boostlingo.com/solutions/multilingual-events/ai-captioning/) |
| Microsoft Teams Premium | $10.00/user/month, paid yearly (the $7 offer ended 30 Jun 2024) | ~$0 marginal | [Teams Premium](https://www.microsoft.com/en-ww/microsoft-teams/premium); [MS blog](https://www.microsoft.com/en-us/microsoft-365/blog/?p=269059) |
| Zoom Translated Captions | $5/user/month add-on; included in Business Plus/Enterprise (third-party, quoting Zoom launch wording) | ~$0 marginal | [Inclutra](https://www.inclutra.com/knowledge/zoom-translated-captions/); [Newey](https://newey.ai/blog/zoom-translated-captions-cost) |
| Google Meet | included in eligible Workspace editions | ~$0 marginal | [Newey](https://newey.ai/blog/google-meet-translated-captions) |
| Otter.ai | Basic free (300 min/mo, 30 min/conversation); Pro $16.99/mo or $8.33/mo annual (1,200 min); Business $30 or $19.99/mo annual | Pro annual ≈ $0.007/min at full use | [Castmagic](https://www.castmagic.io/blog/otter-ai-pricing) (Third-party) |
| Streamlingo | €22 per AI-translated hour PAYG; €330 / 15 h; 50 listeners free per AI language | €0.37/min | [Streamlingo pricing](https://streamlingo.net/pricing) |
| Live Caption AI (app) | Professional $19.99/mo or $199.99/yr incl. 8 h/mo live translation | ~$0.04/min at full use | [Live Caption AI pricing](https://next.livecaptionai.com/pricing) |
| MyClearText | AI from £40/h; human from £175/h (page possibly ~4 years old) | £0.67 / £2.92 per min | [MyClearText](https://www.mycleartext.com/) |

Realistic-usage effective rates (my calculations from the published prices above):
- **Scenario A, 2-hour conference session, English source + 4 translated caption languages, in-room QR viewers.**
  - SyncWords PAYG: 5 outputs × 2 h × $30 = $300 ($2.50 per event-minute).
  - SyncWords 500-h tier: 5 × 2 × $22.50 = $225.
  - Wordly: 2 h from a 10-h pack = $300 (any number of languages).
  - Clevercast: 2 AI hours × €120 = €240 (up to 8 languages).
  - StreamText: English AI captions alone = $32.40; translation pricing not found.
- **Scenario B, 1-hour public meeting, English-only "live text on screen".**
  - StreamText AI: $16.20.
  - MyClearText AI: from £40.
  - Clevercast single-language webinar extra: €60/h but a 2-hour order minimum (€120).
  - Teams/Zoom/Meet: free on top of the licence if the meeting runs on that platform.
  - Human CART: $79–$290 (see section 7).
- **Scenario C, 10-language event of 8 hours.**
  - SyncWords PAYG: 11 outputs × 8 × $30 = $2,640.
  - Wordly: ~$1,200 of a pack (8 of 10 h).
  - Clevercast: 2 sets of 8 languages × 8 h × €120 = €1,920.
  - Conclusion: per-language metering loses to all-languages pricing once an event runs more than about 4 to 5 languages.

### Inferences
- An mSUBS Live Caption list price near or below StreamText's $0.27/min sits at the US "AI captions" market reference. Live Translate priced per output-language-hour would be compared against SyncWords' $30/h. An "all languages" bundle would be compared against Wordly's $150/h.
- The real ceiling on meeting translation is Teams, Zoom and Meet bundling. mSUBS meeting products need a reason beyond "translated captions in a meeting" (Indian languages, in-room public display, QR audience, human review).

### Gaps
- StreamText translation price per language: not found.
- Wordly tier prices above 10 h; KUDO, Interprefy and Boostlingo paid prices; Videolinq subscription prices (third-party listings conflict: Basic $49/mo and Premium $149/mo vs "from $99/mo") — [SaaSworthy](https://www.saasworthy.com/product/videolinq); [GetApp](https://www.getapp.com/marketing-software/a/videolinq/).
- Google Workspace edition prices were not collected.

## 4. Verbatim headlines and claims (under 25 words; quotes come from search extracts and need spot-checking)

### Takeaway
Messaging falls into three themes: no app or account friction (Wordly, Interprefy, KUDO), unlimited or all languages for one price (Wordly, KUDO), and transparent per-hour pricing (SyncWords).

### Cited Findings
- Wordly: "Attendees join a live session in seconds by scanning a QR code or opening a link, with no Wordly account needed." — [Wordly blog](https://www.wordly.ai/blog/translation-services-for-conferences)
- Wordly: "over 60 languages and 4 products for one fixed price" — [Wordly translation software](https://www.wordly.ai/translation-software)
- SyncWords: "pay as you go at $30/hour, or pre-pay an annual subscription to scale your rate down" — [SyncWords Pricing](https://www.syncwords.com/pricing/)
- SyncWords: "Automatic Live Captions in 60+ languages" — [SyncWords automated captions](https://syncwords.com/products/automated-captions)
- KUDO: "Unlimited languages per hour" / "Captions and/or audio in 70+ languages" — [KUDO](https://translate.google.com/translate?u=https%3A%2F%2Fkudo.ai%2F&hl=vi&sl=en&tl=vi&client=srp)
- StreamText: "Realtime Translation into 130+ Languages" — [StreamText ASR](https://streamtext.net/automatic-captions/)
- Clevercast: "AI captions come free with AI speech translation" — [Clevercast](https://www.clevercast.com/live-ai-speech-translations/)
- 121 Captions: "captioning word for word with only a 1 second time lag" — [121 Captions](https://www.121captions.com/captioning-services-what-we-do/captions-for-education/)
- MyClearText: "Tailored pricing available for any budget" (hybrid tier) — [MyClearText](https://www.mycleartext.com/)
- Microsoft: "AI-powered translation from 40 spoken languages" — [Microsoft 365 blog](https://www.microsoft.com/en-us/microsoft-365/blog/?p=269059)

### Inferences
- None of these vendors leads with Indian languages or with public meetings / local government in India. That messaging space is open.

### Gaps
- Interprefy, Boostlingo and spf.io headline wording was not extracted verbatim.

## 5. Conversion journeys (public flows only; no signups performed)

### Takeaway
Only SyncWords (PAYG rate), Clevercast (plans by 30-day period), StreamText (per-minute), the platform add-ons and the low-end apps let a buyer see the cost and buy without talking to sales. Wordly shows only the entry pack price. KUDO, Interprefy, Boostlingo and Ai-Media's live services are sales-led. That is the main friction point, and it is an opening for a transparent mSUBS entry offer.

### Cited Findings
- Wordly: pricing page shows the 10-hour entry package; larger tiers are on request. Zoom app install requires a linked Wordly account "with available minutes", so buyers must buy before using it in Zoom — [Wordly Pricing](https://www.wordly.ai/pricing); [Wordly Zoom help](https://help.wordly.ai/zoom/getting-started/_print).
- SyncWords: published PAYG and annual rates; events offer "per-event pricing" without annual commitment (quote) — [SyncWords Pricing](https://www.syncwords.com/pricing/); [Events](https://www.syncwords.com/products/events/).
- KUDO: PAYG and annual plans go through sales. Human interpreters can be booked online via the Marketplace. Third-party view: "a team cannot buy and start the same day without a sales conversation" — [KUDO pricing](https://kudoway.com/pricing); [Maestra](https://maestra.ai/blogs/kudo-alternatives).
- Interprefy: price depends on languages, duration and interpreter needs; quote request — [Interprefy FAQ](https://www.interprefy.com/faq).
- Boostlingo: free "Basic" 1 hour, then quote forms for events/RSI — [Boostlingo](https://boostlingo.com/solutions/multilingual-events/ai-captioning/); [Interpretwise](https://www.interpretwise.com/en/blog/best-ai-interpretation-platforms-2026).
- spf.io: published "starts at" figures, then a needs assessment — [spf.io conferences](https://www.spf.io/solutions/conferences/).
- Ai-Media: "Start LEXI Text subscription" goes to the Cloud Services portal (self-serve); LEXI Translate has a free 10-hour trial — [LEXI Text](https://www.ai-media.tv/wp-content/uploads/LEXI_Text_OnePager-4.pdf); [LEXI Translate](https://ai-media.tv/wp-content/uploads/LEXI-Translate-One-Pager-V2.pdf).
- Teams Premium: one-month free trial reported — [Livelingo](https://www.livelingo.io/guides/teams-meeting-translation) (Third-party).
- Zoom: support pages now direct buyers to Sales for the add-on (third-party observation) — [Newey](https://newey.ai/blog/zoom-translated-captions-cost).
- Otter: free Basic plan → Pro/Business self-serve — [Castmagic](https://www.castmagic.io/blog/otter-ai-pricing).
- Live Caption AI: free App Store download with in-app purchase for Professional — [App Store](https://apps.apple.com/us/app/live-caption-ai/id6476466216).

### Inferences
- Funnel model to copy: free trial hours (Ai-Media 10 h, Boostlingo 1 h) → transparent per-hour pack → annual commitment discount (SyncWords $30→$22.50).

### Gaps
- Signup form fields, card-required status and trial limits could not be observed without creating accounts (out of scope).

## 6. Target segments, named customers, ROI messaging

### Takeaway
Segments are conferences and associations, corporate meetings, education, churches/faith, government, and broadcast/sports. Named customers come mostly from event-sponsorship press releases. ROI messaging compares AI cost per hour with human interpreter or CART cost.

### Cited Findings
- Wordly: claims 4,000+ customers in 120 countries (self-reported). Case: a 2023 joint congress in Berlin with 25 languages and a nephrology glossary. Cvent Premier Alliance Partner — [Wordly blog](https://www.wordly.ai/blog/translation-services-for-conferences); [Wordly](https://www.wordly.ai/).
- KUDO named event partnerships: ISE 2026 (Official Language Accessibility Partner), Digital Enterprise Show 2026, Sports World Congress 2026, CNET Paris 2026, LocWorld 2026/27 — [KUDO ISE](https://kudo.ai/newsroom/press-release/kudo-technology-partner-ise-2026/); [KUDO DES](https://kudo.ai/newsroom/press-release/kudo-live-translation-partner-digital-enterprise-show-2026/); [KUDO SWC](https://kudo.ai/newsroom/press-release/kudo-ai-speech-translation-world-congress-2026/).
- spf.io segments: churches, presbyteries, Methodist annual conferences, conferences — [spf.io religious](https://www.spf.io/solutions/religious/).
- SyncWords segments: events, education, church, live news, live sports, broadcast — [SyncWords church](https://www.syncwords.com/solutions/live-captions-translations-for-church); [Live sports](https://www.syncwords.com/solutions/live-sports/).
- GRT (2019): Council of Europe — [Wayback](https://webcf.waybackmachine.org/web/20190925184211/http://www.grtcaptioning.com).
- ROI framing: Live Caption AI compares itself with "CART stenographer: $150–$400/hr" — [Live Caption AI blog](https://livecaptionai.com/blog/translation-captioning-cost). Snapsight puts event translation costs between $95 per session with AI and $2,500 per interpreter per day — [Snapsight](https://www.snapsight.com/en/resources/blog/how-much-does-event-translation-cost/).

### Inferences
- Faith and public-meeting segments are price-sensitive and served by low-cost apps (spf.io, Streamlingo, Live Caption AI). This fits an mSUBS "Live Text" entry product.

### Gaps
- Named customers for SyncWords, Interprefy, Boostlingo and Clevercast were not extracted.

## 7. Simple "live speech-to-text on a screen" products and cost

### Takeaway
Several vendors sell plain live text with no subtitle file. Prices run from free (meeting-platform captions), through about $0.04/min (apps), $0.27/min (StreamText AI) and £40/h (MyClearText AI), to €60–€100/h (Clevercast on-site large-screen).

### Cited Findings
- StreamText AI captions to a browser viewer: $0.27/min — [StreamText support](https://support.streamtext.net/hc/en-us/articles/360059838012-StreamText-ASR-pricing).
- Clevercast On-site plan, for real-time transcripts on large screens: from €490/30 days with 5 AI h; extra €100/h — [Clevercast On-site](https://www.clevercast.com/pricing-plan-on-site/).
- MyClearText AI captioning from £40/h — [MyClearText](https://www.mycleartext.com/).
- Live Caption AI: presenter's captions broadcast to phones via QR, no viewer app or account; Professional $19.99/mo — [Live Caption AI](https://livecaptionai.com/); [Pricing](https://next.livecaptionai.com/pricing).
- Scaption charges per day of captions, not per attendee or language (euro day rates; figures not extracted) — via search on [Product Hunt](https://www.producthunt.com/posts/scaption).
- AccessLOOP live captions listed "from £25/hr" (UK) — [AccessLOOP LinkedIn](https://uk.linkedin.com/company/accessloop) (Third-party, weak).
- Otter.ai free Basic (300 min/mo) for live meeting transcripts — [Castmagic](https://www.castmagic.io/blog/otter-ai-pricing).
- Teams, Zoom and Meet native same-language captions are included in their plans (translation is the paid tier) — [Newey Teams](https://newey.ai/blog/teams-live-translated-captions); [Tengos](https://tengos.ai/en/blog/live-meeting-translation).

### Inferences
- An mSUBS "Live Text" product for public meetings competes on display (large screen + QR), Indian languages and an hourly price. A reasonable reference range is $15–$40/h ($0.25–$0.67/min). Above that, Clevercast and MyClearText-style pricing applies, which can only be justified with human review.

### Gaps
- Livecaption.co is reported at "$0.35 per hour" pay-as-you-go — [LiveCaption](https://livecaption.co/). This is implausibly low (it may mean per minute or a promotion) and is unverified.

## 8. Human CART (real-time human captioning) cost per hour

### Takeaway
Published or contract human CART rates run about $79–$150/h remote and $142–$290/h onsite in the US, and from £130–£175/h in the UK, usually with a 1-hour minimum. Rush and travel cost extra. Per minute that is about $1.30–$4.80. None of the named event-AI vendors publishes its own human CART hourly rate except MyClearText (GBP) and the third-party Ai-Live schedule.

### Cited Findings
- MyClearText human captioning from £175/h (£2.92/min) — [MyClearText](https://www.mycleartext.com/).
- 121 Captions guide: human CART providers "can charge anywhere from USD $180/GBP £130 per hour upwards"; its own remote minimum is one hour; own rate not published — [121 Captions guide](https://www.121captions.com/selecting-your-ideal-live-video-captioning-service/live-captioning-services/); [121 Captions education](https://www.121captions.com/captioning-services-what-we-do/captions-for-education/).
- Ai-Live (third-party schedule): $89/h remote, 1-h minimum, 30-min increments — [vheap.org](https://vheap.org/ai-media/).
- Washington SBCTC contracts: Remote CART $79/h and onsite $150/h (vendor A); remote $99/h and onsite $149/h (vendor B) — [SBCTC vendors](https://www.sbctc.edu/about/accessibility/communication-access-services-vendors.aspx).
- Maine state price list: CART for live events $142.00 (1-h minimum) — [Maine price list](https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/inline-files/Price%20List%20A%20and%20B.pdf).
- Karasch: onsite CART $160–$290/h; remote broadcast CART $175–$230/h — [Karasch](https://www.karasch.com/blog/general/cart-captioning-pricing-and-packages/).
- CaptioningStar live captions from $120/h — [CaptioningStar](https://www.captioningstar.com/captioning-service-pricing/).
- Rush (<1 week notice) +25–50%; travel $500–$1,500/day — [Snapsight CART glossary](https://www.snapsight.com/en/resources/glossary/cart-services/) (Third-party).
- StreamText's $0.06–$0.09/min is the delivery-platform fee on top of the captioner — [StreamText Features & Pricing](https://streamtext.net/features-and-pricing/).

### Inferences
- An mSUBS Enterprise hybrid (AI + live human corrector) priced at $40–$70/h would sit well below human CART ($79+/h) while above pure AI. This is the gap the hybrid tier can fill.

### Gaps
- SyncWords human CART, Aberdeen, 121 Captions, GRT, Aptent and Caption Tek hourly rates: not published or not found.
- India-specific human CART rates: not researched in this pass.
