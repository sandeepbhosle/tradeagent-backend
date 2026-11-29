# ASR / MT / GPU / Human Cost Basis for mSUBS (competitor view + COGS inputs)

Check date for every line below: **29-Nov-2026** (research date). FX used: **USD 1 = INR 93.35**, the FBIL/RBI reference rate of 93.3461 on **19-Nov-2026** ([MSEI RBI reference-rate archive](https://www.msei.in/markets/currency/historical-data/rbireferenceratearchives)). The baseline workbook uses 92.51. Swap in the billing-date rate when you quote.

**Method and verification level (read first).** The session's network policy blocked direct fetches of vendor pricing pages (deepgram.com, speechmatics.com, assemblyai.com, aws.amazon.com and soniox.com all failed DNS). Every figure below therefore comes from search-engine result extracts of the cited URLs, not from a full read of the page. Each line is tagged:
- **[V-official]**: the figure appeared in an extract from the vendor's own page or docs.
- **[V-3p]**: the figure appeared only on a third-party tracker or blog.
- **[CONFLICT]**: sources disagree.
- **[EST]**: my own estimate or calculation, with the reasoning stated.

Before these numbers go into a customer-facing tariff, re-check each one on the vendor page, or allow those domains in the session and re-run. The web-search budget also ran out before I could verify: Azure Translator, Azure speech translation, AWS egress for Mumbai, MediaLive caption fees, UK respeaker pay and India QC salaries. These are listed under Gaps.

Per-minute conversions: per hour ÷ 60; INR = USD × 93.35.

---

## Q1. Streaming and batch ASR list prices, add-ons and language coverage (incl. Indian vendors)

### Takeaway
At list price, raw ASR from pure API suppliers now costs **$0.0017–$0.0077/min streaming** and **$0.0017–$0.0043/min batch** (Soniox, AssemblyAI, Speechmatics, Deepgram, ElevenLabs, Rev.ai). The hyperscalers cost more for real time: Google about $0.016/min, Azure about $0.0167/min, and AWS is disputed. Sarvam, the Indian-language specialist, publishes **₹30/hr (₹0.50/min, about $0.0054)**. Several baseline workbook figures are out of date. Most notably, AssemblyAI streaming is now $0.15/hr, not $0.30/hr, and the Deepgram $0.0048 streaming rate looks promotional.

### Cited Findings

**Cost table: ASR (USD/min and INR/min at 93.35)**

| Vendor / model | Mode | List price (source currency) | USD/min | INR/min | Status | Source |
|---|---|---|---|---|---|---|
| Deepgram Nova-3 monolingual | Streaming | $0.0077/min regular; $0.0048/min shown as current price (described as promotional, no end date) | 0.0077 / 0.0048 | 0.719 / 0.448 | [CONFLICT] | [activepieces](https://www.activepieces.com/blog/deepgram-pricing-2026-per-minute-rates-and-add-ons.md); [smallest.ai](https://smallest.ai/blog/deepgram-pricing-plans-cost-what-you-get-in-2026); [deepgram.com/pricing](https://deepgram.com/pricing) |
| Deepgram Nova-3 monolingual | Batch | $0.0043/min PAYG; $0.0036/min Growth plan | 0.0043 / 0.0036 | 0.401 / 0.336 | [V-official] for Growth, [V-3p] for PAYG | [deepgram.com/pricing](https://deepgram.com/pricing); [developersdigest](https://www.developersdigest.tech/models/speech/deepgram) |
| Deepgram Nova-3 multilingual | Streaming | $0.0092/min regular; $0.0058/min current | 0.0092 / 0.0058 | 0.859 / 0.541 | [CONFLICT] | as above |
| Deepgram Nova-3 multilingual | Batch | $0.0052/min PAYG | 0.0052 | 0.485 | [V-3p] | [activepieces](https://www.activepieces.com/blog/deepgram-pricing-2026-per-minute-rates-and-add-ons.md) |
| Deepgram add-ons | Either | Diarization $0.0020/min; keyterm $0.0013/min; redaction $0.0020/min | +0.0020 (diarization) | +0.187 | [V-3p] | [gladia.io/blog/deepgram-pricing](https://gladia.io/blog/deepgram-pricing); [cekura](https://www.cekura.ai/blogs/deepgram-pricing) |
| Speechmatics Melia 1 | Realtime | $0.20/hr (Melia 1 real-time launch, Oct 2026) | 0.0033 | 0.311 | [V-3p] | [usagepricing Oct-2026](https://www.usagepricing.com/blueprint/activity/speechmatics-2026-10-04-model-based-rate-card) |
| Speechmatics Melia 1 multilingual | Batch | $0.129/hr (Jul-2026 snapshot); vendor page says "from $0.12 per hour" | 0.00215 / 0.0020 | 0.201 / 0.187 | [CONFLICT] (minor) | [activepieces](https://www.activepieces.com/blog/speechmatics-pricing-2026-plans-rates-and-limits.md); [speechmatics.com/speech-to-text](https://speechmatics.com/speech-to-text) |
| Speechmatics Standard | Batch / RT | $0.24/hr | 0.0040 | 0.373 | [V-3p] | [activepieces](https://www.activepieces.com/blog/speechmatics-pricing-2026-plans-rates-and-limits.md) |
| Speechmatics Enhanced | Batch | $0.40/hr | 0.0067 | 0.622 | [V-3p] | same |
| Speechmatics Enhanced | Realtime | $0.43/hr (the baseline workbook has $0.40) | 0.0072 | 0.669 | [V-3p] | same |
| Speechmatics volume | — | Automatic discount on usage above 500 hr/month, per product type; new accounts now get a one-time $100 credit instead of the recurring free tier | — | — | [V-official] (docs) | [docs.speechmatics.com/administration/plans](https://docs.speechmatics.com/administration/plans) |
| AssemblyAI Universal-Streaming (EN and multilingual) | Streaming | $0.15/hr (the baseline workbook has $0.30) | 0.0025 | 0.233 | [V-official] per search extract | [assemblyai.com/pricing.md](https://www.assemblyai.com/pricing.md); [dupple](https://dupple.com/learn/assemblyai-pricing) |
| AssemblyAI streaming diarization | Add-on | +$0.12/hr, so $0.27/hr all-in | 0.0045 all-in | 0.420 | [V-3p] | [activepieces](https://www.activepieces.com/blog/assemblyai-pricing-2026-rates-and-add-on-costs.md) |
| AssemblyAI Universal-3.6 Pro Realtime | Streaming | $0.45/hr (keyterms included) | 0.0075 | 0.700 | [V-official] per extract | [assemblyai.com/pricing.md](https://www.assemblyai.com/pricing.md) |
| AssemblyAI Universal-3.5 Pro | Pre-recorded | $0.21/hr; diarization +$0.02/hr | 0.0035 | 0.327 | [V-official] per extract | same |
| Google Cloud STT V2 Standard (incl. Chirp) | Real-time / batch | $0.016/min at the first tier, stepping down to the lowest rate at 2M+ min/month | 0.016 | 1.494 | [V-official] (tier detail unclear) | [cloud.google.com/speech-to-text/pricing](https://cloud.google.com/speech-to-text/pricing/) |
| Google STT V2 Dynamic Batch | Batch, up to 24 h delay | $0.003 / $0.0027 / $0.0024 per min by tier | 0.003–0.0024 | 0.280–0.224 | [V-official] | same |
| Amazon Transcribe (US East) | Batch / streaming | Extract of the official page: $0.006/min batch, $0.01/min streaming. A Nov-2026 blog instead cites tiers of $0.024, $0.015 and $0.0102/min (the long-standing T1–T3 structure) | 0.006 / 0.010 vs 0.024 | 0.560 / 0.934 vs 2.240 | **[CONFLICT], unresolved** | [aws.amazon.com/transcribe/pricing](https://aws.amazon.com/transcribe/pricing/); [activepieces AWS](https://www.activepieces.com/blog/aws-transcribe-pricing-batch-streaming-rates-2026.md) |
| Azure AI Speech standard | Real-time | $1.00/hr | 0.0167 | 1.556 | [V-3p] (official page shows placeholders) | [developersdigest Azure](https://www.developersdigest.tech/models/speech/azure); [toolradar](https://toolradar.com/guides/speech-to-text-api-pricing-compared) |
| Azure AI Speech standard | Batch (REST v3.2+) | $0.18/hr, diarization included | 0.0030 | 0.280 | [V-3p] | same; [transcribebee](https://transcribebee.com/blog/azure-speech-to-text-pricing) |
| Azure custom model | RT / batch | $1.20/hr / $0.225/hr, plus endpoint hosting | 0.020 / 0.00375 | 1.867 / 0.350 | [V-3p] | [developersdigest Azure](https://www.developersdigest.tech/models/speech/azure) |
| Azure real-time feature add-ons | Add-on | +$0.30/hr per feature | +0.005 | +0.467 | [V-3p] | same |
| Azure free tier | — | 5 audio hr/month each for real-time STT and speech translation; billed per second | — | — | [V-official] | [azure.microsoft.com/en-in/pricing/details/speech](https://azure.microsoft.com/en-in/pricing/details/speech) |
| ElevenLabs Scribe v2 Realtime | Streaming | $0.22/hr on the official API pricing page; aggregators list $0.39/hr; the FAQ says "from $0.40/hr" | 0.0037 vs 0.0065 | 0.342 vs 0.607 | [CONFLICT] | [elevenlabs.io/pricing/api](https://elevenlabs.io/pricing/api); [Vercel AI Gateway](https://vercel.com/ai-gateway/models/scribe-v2-realtime); [stork.ai](https://www.stork.ai/blog/elevenlabs-speech-to-text-scribe-2026) |
| ElevenLabs realtime add-ons | Add-on | Keyterm +$0.08/hr; transcript editing +$0.12/hr | +0.0013 / +0.002 | +0.124 / +0.187 | [V-official] per extract | [elevenlabs.io/pricing/api](https://elevenlabs.io/pricing/api) |
| OpenAI gpt-4o-transcribe | Batch | About $0.006/min ($2.50/M audio-input tokens by another reading); model family shutdown listed for 26-Feb-2027 | 0.006 | 0.560 | [V-3p] / [CONFLICT] on token rate | [developersdigest OpenAI](https://www.developersdigest.tech/models/speech/openai); [OpenAI model doc](https://developers.openai.com/api/docs/models/gpt-4o-transcribe) |
| OpenAI gpt-4o-mini-transcribe | Batch | About $0.003/min | 0.003 | 0.280 | [V-3p] | same |
| OpenAI gpt-transcribe | Batch | $0.0045/min | 0.0045 | 0.420 | [V-official] per extract | [OpenAI gpt-transcribe](https://developers.openai.com/api/docs/models/gpt-transcribe) |
| OpenAI gpt-realtime-whisper / gpt-live-transcribe | Realtime | $0.017 (read as per minute; unit not confirmed) | 0.017 | 1.587 | [V-official] figure, unit [EST] | [gpt-realtime-whisper](https://developers.openai.com/api/docs/models/gpt-realtime-whisper); [gpt-live-transcribe](https://developers.openai.com/api/docs/models/gpt-live-transcribe) |
| Rev.ai Reverb Turbo | Batch | $0.10/hr (verified Jun-2026 by a tracker); an older guide gives $0.003/min | 0.0017 / 0.003 | 0.156 / 0.280 | [CONFLICT] | [usagepricing rev-ai](https://usagepricing.com/blueprint/rev-ai); [brasstranscripts](https://brasstranscripts.com/blog/rev-ai-pricing-per-minute-2025-better-alternative) |
| Rev.ai other | — | Forced alignment $0.003/min; language translation $0.002/min; 5 free hr of Reverb. No streaming rate found | — | — | [V-official] per extract | [rev.ai/pricing](https://www.rev.ai/pricing) |
| Gladia Solaria-3 | Async / RT | €0.13/hr async; €0.68/hr real-time "at volume" (page dated 3-Nov-2026). Starter (USD): async $0.61/hr, RT $0.75/hr. Growth: as low as $0.20/hr async, $0.25/hr RT | Starter 0.0102 / 0.0125; Growth 0.0033 / 0.0042 | 0.949 / 1.167; 0.311 / 0.389 | [CONFLICT] (EUR vs USD tables) | [gladia.io/pricing.md](https://www.gladia.io/pricing.md); [activepieces Gladia](https://www.activepieces.com/blog/gladia-pricing-2026-plans-per-hour-rates-add-ons.md) |
| Soniox | Async / RT | $0.10/hr async; $0.12/hr real-time; real-time translation in the same call at "no extra cost" (comparison page: about $0.18/hr for RT STT plus translation); 60+ languages | 0.0017 / 0.0020 / 0.0030 | 0.156 / 0.187 / 0.280 | [V-official] (vendor's own pages) | [soniox.com/pricing](https://soniox.com/pricing); [soniox compare translate](https://soniox.com/compare/translate/pricing) |
| **Sarvam AI** STT | Batch / streaming | **₹30/hr** (per-second billing); with diarization ₹45/hr; translate-while-transcribing has no surcharge; ₹1,000 free credit. Secondary sources give ₹0.49/min, and Sarvam's STT landing page says "Rs 1.5/min" | 0.0054 (₹30/hr) | 0.50 | [V-official] for ₹30/hr; [CONFLICT] with the ₹1.5/min page | [docs.sarvam.ai/api/pricing](https://docs.sarvam.ai/api/pricing); [sarvam.ai/speech-to-text](https://www.sarvam.ai/speech-to-text); [smallest.ai](https://smallest.ai/blog/sarvam-ai-speech-to-text-pricing) |
| Reverie | STT | ₹19.9/hr with a 500-hr minimum commitment ("festive offer", undated); 5 free hr each of streaming and file | 0.0036 | 0.332 | [V-official] but promotional and undated | [reverieinc.com festive offer](https://reverieinc.com/speech-to-text-api-festive-offer/); [docs.reverieinc.com](https://docs.reverieinc.com/analytics) |
| Bhashini (Govt of India) | ASR / MT | **No public price.** APIs are described as proof-of-concept only; production or commercial users must contact Bhashini for a paid version. bhashini.ai and bhashiniservices.com are a separate private vendor | — | — | [V-3p] | [echai.ventures](https://echai.ventures/how-founders-use-ai/indian-languages/i-want-to-build-an-app-for-indian-language-users-what-do-speech-and-language-apis-cost); [CDO Magazine](https://www.cdomagazine.tech/aiml/indian-govt-ai-translation-platform-bhashini-gears-up-for-monetization) |
| Gnani (Prisma v2.5 / v3, Vachana) | STT | **No public price.** About 10 Indian languages plus Hinglish code-switching; access via sales | — | — | [V-3p] | [huggingface gnani](https://huggingface.co/gnani-ai/gnani); [callmissed](https://www.callmissed.com/models/gnani-prisma-v2-5) |
| Krutrim Bhashik (reference point) | Speech-to-text translation | ₹24 per hour of input audio | 0.0043 | 0.40 | [V-3p] | [echai.ventures](https://echai.ventures/how-founders-use-ai/indian-languages/i-want-to-build-an-app-for-indian-language-users-what-do-speech-and-language-apis-cost) |

**Language coverage found:**
- Sarvam: 22 Indian languages ([sarvam.ai/speech-to-text](https://www.sarvam.ai/speech-to-text)).
- Soniox: 60+ languages with in-call translation ([soniox](https://soniox.com/compare/translate/pricing)).
- Gnani: about 10 Indian languages ([huggingface](https://huggingface.co/gnani-ai/vachana)).
- AssemblyAI: has a "99 languages" page ([assemblyai blog](https://www.assemblyai.com/blog/99-languages)).
- I could not retrieve current language counts for the other vendors.

### Inferences
- **[EST] Cloud-fallback ceiling for live ASR:** the most expensive mainstream real-time option is about $0.0167/min (Azure, Google). Cheap suppliers sit around $0.002–$0.0077/min. The baseline COGS of "Live Caption ASR + display delivery $0.018/min" therefore covers even a worst-case hyperscaler fallback, but is about 3–9× a Deepgram, AssemblyAI or Soniox fallback.
- **[EST] Baseline ASR API pricing:** the baseline API price of **$0.025/min** (floor $0.018) is **3–15× the list price of pure API suppliers**: AssemblyAI $0.0035 batch, Deepgram $0.0043, Soniox $0.0017, Sarvam about $0.0054. It is defensible only on measurable Indian-language accuracy, support, data residency or SLA. Otherwise developers will buy direct.
- **[EST] Indian-language cloud fallback:** Sarvam at ₹0.50/min is the natural fallback. Diarization costs ₹0.75/min. Translation-while-transcribing has no surcharge, which also undercuts the baseline's $0.012/target live-translation cost assumption for English→Indic or Indic→English pairs.
- **Baseline corrections:**
  - AssemblyAI Realtime: $0.30/hr → $0.15/hr base, or $0.27/hr with diarization.
  - AssemblyAI prerecorded: "Universal-2 $0.15/hr" → Universal-3.5 Pro $0.21/hr.
  - Speechmatics Realtime Enhanced: $0.40/hr → $0.43/hr.
  - Deepgram: $0.0048 should be labelled a promotional streaming rate; the regular rate is $0.0077 and batch is $0.0043.
  - Google: the baseline figures still match.

### Gaps
- **AWS Transcribe:** the per-minute rate is unresolved ($0.006/$0.010 vs $0.024 T1). The Mumbai (ap-south-1) rate was not found.
- **Azure official rates:** no official figures could be read (the pages render placeholders); the Azure speech-translation per-hour rate was not found at all.
- **ElevenLabs Scribe batch:** the rate was not isolated.
- **OpenAI Realtime units:** the per-minute unit for the realtime models was not confirmed.
- **Bhashini and Gnani:** both quote-only.
- **Reverie:** standard non-promotional pricing not found.
- **Volume tiers and limits:** volume-tier breakpoints for Google and Deepgram Enterprise, and concurrency limits, were not captured.

---

## Q2. Machine translation pricing per million characters, converted to per minute of speech

### Takeaway
At list prices, classic MT APIs cost **about $0.009–$0.0225 per minute per target language**. LLM translation with a "Flash-Lite / mini" class model costs **about $0.0003–$0.0012 per minute per target** before live re-translation overhead. The baseline's $0.012/target live and $0.015/target VOD assumptions sit **below Google NMT list ($0.018)** but well **above LLM or self-hosted MT**, so the choice of engine decides the margin.

### Cited Findings

**Conversion assumptions [EST]:**
- 150 spoken words per minute, a common planning figure for presentations and lectures. I could not source it this session because the search budget ran out; replace it with mSUBS's measured transcripts.
- 6 characters per English word including the space.
- Together that gives **900 source characters per minute**.
- Billing is on source characters for Google NMT, DeepL and AWS (AWS counts whitespace, [AWS Translate](https://aws.amazon.com/translate/pricing)).
- Indic-script source text has different characters-per-word ratios, so re-measure for Hindi or Tamil sources.

**Cost table: MT (per minute per target language at 900 chars/min)**

| Engine | List price | USD/min/target | INR/min/target | Status | Source |
|---|---|---|---|---|---|
| Google Cloud Translation NMT | $20/M chars (first 500k chars/month free); volume tiers $20 / $18 / $16 | 0.0180 (0.0144 at $16) | 1.680 (1.344) | [V-official] | [cloud.google.com/translate/pricing](https://cloud.google.com/translate/pricing?authuser=0) |
| Google Translation LLM model | $10/M input chars + $10/M output chars | 0.0180 (assuming output chars ≈ input) | 1.680 | [V-official] | same |
| Google Adaptive translation | $25/M input + $25/M output | 0.0450 | 4.20 | [V-official] | same |
| DeepL API Pro | $5.49/month + $25/M chars. A newer "Growth" package has been reported at $26/mo for about 1M chars + $27.50/M overage | 0.0225 | 2.10 | [V-3p] | [G2](https://www.g2.com/products/deepl-api/pricing); [usagepricing DeepL](https://usagepricing.com/blueprint/deepl) |
| Amazon Translate standard | $15/M chars; 2M chars/month free for 12 months; volume discount above 1B chars/month | 0.0135 | 1.26 | [V-official] | [aws.amazon.com/translate/pricing](https://aws.amazon.com/translate/pricing) |
| Amazon Translate Active Custom | $60/M chars | 0.0540 | 5.04 | [V-official] (FR page) | [aws FR](https://aws.amazon.com/fr/translate/pricing/) |
| Azure Translator text | Commonly cited $10/M; **not verified** (page placeholders; the only $10 confirmed is custom-training data) | 0.0090 ([EST]) | 0.84 | Unverified | [azure translator pricing](https://azure.microsoft.com/en-us/pricing/details/translator/) |
| Sarvam translate | ₹2 per 1,000 chars | 0.0193 | 1.80 | [V-3p] | [echai.ventures](https://echai.ventures/how-founders-use-ai/indian-languages/i-want-to-build-an-app-for-indian-language-users-what-do-speech-and-language-apis-cost) |
| Rev.ai language translation | $0.002/min | 0.0020 | 0.187 | [V-official] per extract | [rev.ai/pricing](https://www.rev.ai/pricing) |
| Soniox in-call translation | No extra charge over $0.12/hr RT (about $0.18/hr total on its comparison page) | about 0.001 incremental | about 0.09 | [V-official] (vendor claim) | [soniox](https://soniox.com/compare/translate/pricing) |
| LLM: Gemini 2.5 Flash-Lite | $0.10/M input tokens, $0.40/M output tokens | about 0.0003 | about 0.03 | Price [V-3p], per-minute [EST] | [aicostcheck](https://aicostcheck.com/compare/gemini-2-5-flash-lite-vs-gpt-4-1-mini); [simonwillison](https://simonwillison.net/2025/Jul/22/gemini-25-flash-lite) |
| LLM: GPT-4.1 mini | $0.40/M input, $1.60/M output | about 0.0012 | about 0.11 | Price [V-3p], per-minute [EST] | [anotherwrapper](https://anotherwrapper.com/tools/llm-pricing/gemini-2.5-flash-lite/gpt-41-mini) |

**[EST] LLM token assumptions:**
- 150 words ≈ 200 English tokens, plus about 300 tokens of prompt/glossary overhead, gives about 500 input tokens per minute.
- Output is assumed at about 600 tokens per minute, because Indic scripts tokenise at roughly 3× English. This is not measured.
- Gemini Flash-Lite: 500 × $0.10/M + 600 × $0.40/M ≈ $0.0003/min.
- GPT-4.1 mini: 500 × $0.40/M + 600 × $1.60/M ≈ $0.0012/min.
- Live captions that re-translate partial or unstable segments could multiply this 3–5× (an estimate), giving about $0.001–$0.006/min.

### Inferences
- **[EST] Live translation COGS:** the baseline "Live translation incremental $0.012/target/min" is **too low if mSUBS falls back to Google NMT ($0.018) or DeepL ($0.0225)**. At $0.06/target the price still leaves 63–70% margin, but at the 5–10 language tier ($0.04) margin falls to about 44–55% on those engines. With LLM translation (about $0.001–$0.006) or a self-hosted MT model on the existing GPU, $0.012 is generous.
- **[EST] VOD translation COGS:** the baseline $0.015/target sits between AWS ($0.0135) and Google ($0.018). Recommendation: model VOD MT at **$0.018/target as the conservative cloud case** and about **$0.002 as the LLM/self-hosted case**.
- **Vendor bundling:** Soniox and Sarvam bundle translation into the ASR price. This sets a price expectation that "translation is nearly free" at the API layer.

### Gaps
- Azure Translator S1 price not verified.
- DeepL current package (Pro vs Growth) disputed.
- WPM and characters-per-word assumptions not sourced this session (search budget exhausted).
- No measured Indic tokenisation ratio.
- Gemini/OpenAI prices come from aggregators, not the official pricing pages.

---

## Q3. Self-hosted GPU economics: cost per GPU-hour and per audio minute

### Takeaway
A single L4 costs **about $0.80/hr on AWS (us-east-1)** and roughly **₹50–70/hr at Indian providers** (third-party estimates). With 8–20 concurrent Whisper-class streams at 50% utilisation, that gives **about $0.0013–$0.0034 per live audio minute**: cheaper than every cloud API except Soniox and Rev.ai. Utilisation, not the GPU price, is the dominant variable. No solid public benchmark of concurrent Whisper large-v3 streams per L4 was found, so mSUBS must load-test.

### Cited Findings

**Cost table: GPU-hours**

| GPU / instance | Price | USD/GPU-hr | INR/GPU-hr | Status | Source |
|---|---|---|---|---|---|
| AWS g6.xlarge (1× L4), us-east-1 on-demand | $0.8048/hr ($1.046 ap-southeast-2) | 0.805 | 75.1 | [V-3p] (price trackers) | [doit.com](https://www.doit.com/compute/spot/us-east-1/g6.xlarge); [vantage](https://instances.vantage.sh/aws/ec2/g6.xlarge?region=us-east-1); [devzero](https://www.devzero.io/instances/aws/g6.xlarge) |
| AWS g5.xlarge (1× A10G), us-east-1 | $1.006/hr | 1.006 | 93.9 | [V-3p] | [holori](https://calculator.holori.com/aws/ec2/g5.xlarge); [cloudchipr](https://instances.cloudchipr.com/aws/ec2/g5.xlarge) |
| E2E Networks H100 on-demand | ₹362/hr ($3.77) excl. 18% GST | 3.88 at 93.35 | 362 | [V-official] | [e2enetworks H100](https://www.e2enetworks.com/gpus/nvidia-h100.md) |
| E2E T4 | From ₹30/hr | 0.32 | 30 | [V-official] | [e2enetworks gpu-cloud](https://www.e2enetworks.com/gpu-cloud) |
| E2E L4 | $0.57/GPU-hr on the US pricing page (tier unclear); third-party estimate ₹50–70/hr | 0.57 / 0.54–0.75 | 53 / 50–70 | [CONFLICT]/[V-3p] | [e2enetworks.com/us/pricing](https://www.e2enetworks.com/us/pricing); [e2e gpu-rental-india](https://e2enetworks.com/cloud-terms/gpu/gpu-rental-india) |
| E2E L40S | ₹80–150/hr (third-party) | 0.86–1.61 | 80–150 | [V-3p] | [dev.to India GPU pricing](https://dev.to/mr_manushukla/gpu-cloud-pricing-in-india-2026-h100-h200-and-b200-rates-compared-bo7) |
| E2E A100 80GB | ₹180–250/hr (third-party); a Jan-2025 government document lists ₹151 / ₹226 | 1.93–2.68 | 151–250 | [V-3p] | [PIB doc](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/jan/doc2025130492001.pdf); [dev.to](https://dev.to/mr_manushukla/gpu-cloud-pricing-in-india-2026-h100-h200-and-b200-rates-compared-bo7) |

**Throughput evidence (all weak or vendor-sourced):**
- One practitioner test of faster-whisper on an L4 (24 GB) ran out of GPU memory at 32 simultaneous users and reported tail-latency growth well before that, with data at 8 users ([dyl5051 substack](https://dyl5051.substack.com/p/choosing-a-whisper-serving-framework)).
- GigaGPU's real-time test (RTF ≤ 1.0) found only 5 large-v3 streams on an RTX 3090, with RTF rising from 0.19 at 1 stream to 0.93 at 5 ([gigagpu](https://gigagpu.com/whisper-concurrent-streams-by-gpu/)).
- A Spheron guide claims an L40S handles 100+ concurrent large-v3 INT8 streams and an H100 250+. The method is unclear, so treat these as unverified ([spheron](https://www.spheron.network/blog/whisper-v4-asr-gpu-cloud-production-guide/)).
- Runpod measured large-v3 fp16 VRAM at 3.3–4.4 GB peak, against the common "10 GB+" guidance ([runpod](https://www.runpod.io/articles/guides/best-gpu-for-whisper)).
- E2E's Mar-2026 L4 benchmark (Whisper-large-v3-turbo, Parakeet-tdt-0.6b-v3, Nemotron streaming; 58 configurations) found that Whisper batch size saturates at 4 and that switching to `sdpa` attention is the first fix. The full stream-count tables were not retrieved ([e2enetworks blog](https://e2enetworks.com/blog/benchmarking-asr-models-nvidia-l4-parakeet-whisper-nemotron)).
- For a non-Whisper streaming model, NVIDIA Riva on an L4 runs 64 streams at 63 RTFX and 256 streams at 244 RTFX (Conformer) ([NVIDIA Riva perf](https://docs.nvidia.com/deeplearning/riva/user-guide/docs/asr/asr-performance.html)).
- Turbo has 4 decoder layers vs large-v3's 32, which roughly halves per-chunk inference time ([spheron faster-whisper](https://www.spheron.network/blog/faster-whisper-gpu-cloud-production-deployment-guide/)).

**[EST] Per-audio-minute formula:** cost/min = (GPU $/hr ÷ 60) ÷ (concurrent streams × average utilisation).

| Scenario [EST] | GPU $/hr | Streams | Utilisation | USD/audio-min | INR/audio-min |
|---|---|---|---|---|---|
| AWS L4, large-v3, conservative | 0.805 | 8 | 50% | 0.0034 | 0.313 |
| AWS L4, turbo, tuned | 0.805 | 20 | 50% | 0.0013 | 0.125 |
| AWS L4, 8 streams, fully loaded | 0.805 | 8 | 100% | 0.0017 | 0.157 |
| India L4 at ₹60/hr (mid of 50–70) excl. GST, large-v3 | 0.643 | 8 | 50% | 0.0027 | 0.250 |
| AWS A10G, large-v3 | 1.006 | 8 | 50% | 0.0042 | 0.391 |
| E2E H100, if the 100-stream claim holds | 3.88 | 100 | 50% | 0.0013 | 0.121 |
| L4 running a Riva/Parakeet-class streaming model (Riva L4 figure) | 0.805 | 64 | 50% | 0.0004 | 0.039 |

GST: E2E prices exclude 18% GST. A GST-registered Indian company can normally claim input credit; this is a tax-treatment point to confirm with Infoesearch's accountant, not a sourced fact.

### Inferences
- **[EST] Live ASR on own GPU:** at realistic utilisation, ASR on mSUBS's own GPU costs about $0.001–$0.004/min. The baseline's $0.012 (Live Text) and $0.018 (Live Caption) COGS lines therefore leave **3–10× headroom** for platform, monitoring, storage and fallback. They are conservative, not aggressive.
- **[EST] Utilisation risk:** live events are bursty. Peak concurrency (many events at 10:00 IST) sets GPU count, and average utilisation may fall to 10–25%, which multiplies per-minute cost 2–5×. Cloud fallback should be priced as the overflow cost for peak minutes only.
- **[EST] Owned hardware:** for an owned GPU, replace the hourly rate with (capex ÷ 36-month life + power + colocation) ÷ hours. Infoesearch's own hardware cost is not public.

### Gaps
- No measured streams-per-L4 figure for Whisper large-v3 or turbo at a defined latency.
- E2E's official L4, L40S and A100 rate rows were not readable.
- AWS Mumbai (ap-south-1) GPU prices were not retrieved.
- Batch RTFx for VOD on an L4 was not obtained.
- mSUBS's own GPU model and capex are unknown.

---

## Q4. Streaming infrastructure costs for live captions

### Takeaway
For caption text delivery, infrastructure is a rounding error compared with ASR or human cost. Broadcast-grade video paths (MediaLive) are where cost sits, and no MediaLive caption-specific fee could be confirmed. Model infrastructure as a small per-minute overhead, using the estimate below until mSUBS meters its own traffic.

### Cited Findings
- MediaLive is priced per channel-hour by resolution and codec. Its pricing page says there are "no additional charges" for add-on features such as advanced audio, audio normalisation and motion graphics. Captions and burn-in were not named in the extract, so they remain unconfirmed ([aws.amazon.com/medialive/pricing](https://aws.amazon.com/medialive/pricing)).
- An AWS live-streaming solution guide used **$0.085/GB** for data transfer out in its cost example. The region is not stated and the guide is older, so it is not a Mumbai rate ([AWS live-streaming cost](https://docs.aws.amazon.com/solutions/latest/live-streaming-on-aws/cost.html)).

**[EST] Caption-delivery bandwidth:**
- At 900 chars/min plus JSON or WebSocket framing, with about 5× partial-result updates, assume about 10 KB per viewer per language-minute.
- 1,000 viewers × 60 min ≈ 0.6 GB/hr, about $0.05/hr at $0.085/GB. That is about $0.0008 per event-minute for a 1,000-viewer event.
- Audio ingest: 16 kHz 16-bit PCM ≈ 1.9 MB/min, while Opus at 32 kbps ≈ 0.24 MB/min.

**[EST] WebSocket hosting:** a few small VMs or managed WebSocket units in the tens of USD per month per region would carry thousands of concurrent caption viewers. No sourced price was gathered this session.

### Inferences
- **[EST]** A planning line of **$0.001–$0.003 per media-minute** for delivery, egress and WebSocket hosting is reasonable for browser/QR caption delivery. Add MediaLive channel-hours only for products that insert 608/708 or burn-in captions into a broadcast video stream, and quote those per event.

### Gaps
- MediaLive per-hour channel rates and any caption-insertion fee.
- AWS ap-south-1 egress tiers.
- Cloudflare or other CDN pricing.
- Managed WebSocket pricing (e.g. API Gateway WebSocket per-million-messages).

None of these were retrieved: the search budget was exhausted and direct fetches were blocked.

---

## Q5. Human costs for AI + human review (VOD QC and live desk)

### Takeaway
India in-house reviewer labour is cheap: about **₹25k/month** for a senior subtitle editor (old data). At 1.5–4 review minutes per media minute, that gives an **estimated ₹6–16 ($0.06–$0.17) per media minute**. The baseline's **$0.35/min caption QA cost** is therefore conservative and leaves room for supervision and rework. Freelance Indian subtitle creation or translation runs **₹110–180/min ($1.2–1.9)**. US CART billing runs **$80–95/hr (about $1.3–1.6/min)**, which is consistent with the baseline's $2.00/min CART list price.

### Cited Findings
- **India salary data:**
  - AmbitionBox, Senior Subtitle Editor: starting salary about ₹3.0 lakh/yr (about ₹25k/month), 5+ years' experience, 7 salaries, last updated Mar-2023, so dated ([AmbitionBox](https://ambitionbox.com/profile/senior-subtitle-editor-salary)).
  - Glassdoor "Subtitling" India is internally inconsistent (₹29–31k/month headline vs ₹29,924/yr body) and rests on one salary, so it is unreliable ([Glassdoor](https://www.glassdoor.co.in/Salaries/subtitling-salary-SRCH_KO0,10.htm)).
- **Freelance per-minute rates (individual bids, not surveys):**
  - Tamil subtitle creation with timestamps: ₹110/min ([freelancer.com](https://www.freelancer.com/projects/video-post-editing/tamil-subtitle-editing-for-youtube)).
  - Hindi→Tamil subtitle translation: ₹180/min (about $2) ([freelancer.com](https://www.freelancer.com/projects/tamil-translator/hindi-tamil-movie-dialogue-translation)).
  - Hindi subtitler on ProZ: $3.00/min ([proz](https://bul.proz.com/pools/subtitlers/profile/46622541)).
- **Platform and agency benchmarks:**
  - Happy Scribe Hindi subtitling from $2.25/min; it says traditional agencies charge $10–25/min ([happyscribe](https://www.happyscribe.com/professional-subtitling/hindi)).
  - GoTranscript Indian-language subtitles from $12.80/min ([gotranscript](https://gotranscript.com/indian-subtitling-services)).
- **Productivity (weak evidence):**
  - A freelance-pricing write-up suggests budgeting 1.0–2.0 QC minutes per video minute until measured, with a worked example at 4.0 ([sagnikbhattacharya](https://sagnikbhattacharya.com/blog/translators-subtitling-rates-per-minute-ai-draft)).
  - Sonix says manual transcription takes 4–6× media length (vendor marketing) ([sonix](https://sonix.ai/resources/add-subtitles-to-tv-shows/)).
- **US CART pay:**
  - ZipRecruiter "CART captioning" average $16.53/hr (Jun-2026; a generic job-listing average) ([ziprecruiter](https://www.ziprecruiter.com/Jobs/Cart-Captioning/2)).
  - Salary.com Realtime Captioner $55,707/yr ≈ $27/hr (Apr-2026) ([salary.com](https://www.salary.com/research/salary/hiring/realtime-captioner-salary)).
  - A Nevada listing shows CART at $80–95/hr, likely an agency or billing rate ([ziprecruiter caption typing](https://www.ziprecruiter.com/Jobs/Caption-Typing)).

**Cost table: human (per media minute)**

| Line | Basis | USD/min | INR/min | Status |
|---|---|---|---|---|
| India in-house caption QC, 1.5 review-min per media-min | ₹25k/mo × 1.3 loaded = ₹32.5k ÷ 8,400 productive min/mo (140 h) × 1.5 | 0.062 | 5.8 | [EST] (salary [V-3p], loading and productivity assumed) |
| India in-house caption QC, 4 review-min per media-min | same × 4 | 0.166 | 15.5 | [EST] |
| Baseline caption QA cost | $0.35 | 0.35 | 32.7 | Baseline; implies about 8 review-min per media-min at this salary, i.e. room for supervisor and second pass |
| India freelance subtitle creation (Tamil) | ₹110/min | 1.18 | 110 | [V-3p] (single bid) |
| India freelance subtitle translation (Hindi→Tamil) | ₹180/min | 1.93 | 180 | [V-3p] (single bid) |
| Baseline translated-subtitle QA cost | $0.65/target | 0.65 | 60.7 | Baseline; about 35–60% of freelance full-translation rates, plausible for review of AI output |
| India live-desk reviewer, 2-person rotation, full utilisation | 2 × ₹32.5k ÷ 8,400 min | 0.083 | 7.7 | [EST] |
| India live-desk reviewer, 50% utilisation | ×2 | 0.166 | 15.5 | [EST] |
| US CART captioner wage | $16.53–27/hr | 0.28–0.45 | 26–42 | [V-3p] (wage, not billing) |
| US CART billing | $80–95/hr | 1.33–1.58 | 124–148 | [V-3p] (single listing) |

### Inferences
- **[EST] Caption QA margin:** the baseline Human-reviewed Caption QA (price $0.90, cost $0.35, 61% margin) is safe if reviewers are India-based staff. The real risk is review-time variance on hard audio (accents, code-mixing, music), not the wage level. Measure review-minutes per media-minute by content type before fixing price.
- **[EST] Translated-subtitle QA:** bilingual native reviewers for 10 targets need 10 separate linguists. Rare pairs such as Japanese or Korean will cost far more than India Hindi/Tamil rates; Rev charges up to $15.99/min for those (per the baseline). Price translated QA by language tier, not one flat $1.50.
- **[EST] CART list price:** the baseline's $2.00/min (floor $1.50) is consistent with US CART billing of $1.33–1.58/min. An India-staffed live correction desk at about $0.08–$0.17/min is a structural cost advantage for the Enterprise edition, provided quality is proven.

### Gaps
- UK live subtitler/respeaker pay was not retrieved (search budget exhausted).
- No current (2026) India salary data for transcriptionists, QC reviewers or bilingual linguists, by language.
- No measured post-editing ratio for ASR drafts in Indian languages.
- The CART figures mix wages and billing rates.

---

## Competitor vs supplier classification of ASR vendors

### Takeaway
Most ASR API vendors are **pure suppliers** that mSUBS can use as fallback without channel conflict. **Rev** and **ElevenLabs** sell end-user products that overlap mSUBS directly. The hyperscalers and Sarvam are **suppliers that also compete indirectly** through bundled platform features or Indian-language positioning.

### Cited Findings
- **Rev:** sells end-user AI captions ($0.25/min), human captions ($1.99/min) and global subtitles, as well as the rev.ai API. It is a **direct competitor and a supplier** ([rev.com pricing guide](https://rev.com/resources/rev-com-pricing-guide); [rev.ai/pricing](https://www.rev.ai/pricing); [sonix on Rev](https://sonix.ai/resources/rev-pricing/)).
- **ElevenLabs:** besides the Scribe API, it markets realtime speech-to-text as a product page ([elevenlabs realtime STT](https://elevenlabs.io/realtime-speech-to-text)). Its broader dubbing and creator products were not researched this session, so classify it as **partial competitor and supplier**.
- **Soniox:** promotes real-time transcription and translation in one call ([soniox](https://soniox.com/compare/translate/pricing)). Whether it sells an end-user app was not verified, so treat it as a **supplier**.
- **Supplier / API-only, based on what the pricing sources describe:** Speechmatics, Deepgram, AssemblyAI, Gladia, OpenAI transcription models, Google Cloud STT, Amazon Transcribe, Azure AI Speech (sources above).
- **Indian-language suppliers:**
  - Sarvam publishes a developer API with credits ([docs.sarvam.ai](https://docs.sarvam.ai/api/pricing)).
  - Reverie offers a developer STT API ([docs.reverieinc.com](https://docs.reverieinc.com/analytics)).
  - Gnani is access-on-request STT/TTS ([huggingface](https://huggingface.co/gnani-ai/gnani)).
  - Bhashini is a government platform, currently PoC-only for commercial use ([echai.ventures](https://echai.ventures/how-founders-use-ai/indian-languages/i-want-to-build-an-app-for-indian-language-users-what-do-speech-and-language-apis-cost)).

### Inferences
| Vendor | Classification [EST, except where cited above] |
|---|---|
| Rev | Direct competitor (VOD captions, human, translation) and supplier |
| ElevenLabs | Partial competitor (creator/dubbing tools) and supplier |
| Microsoft (Azure / Teams), Google (Meet / YouTube) | Indirect competitors: platform-native live captions and translation reduce demand for third-party captions inside those platforms. Suppliers via their APIs |
| Sarvam | Supplier, and a likely Indian-language competitor for the API product (the published ₹30/hr anchors Indian developers' price expectations). Its end-user subtitle products were not verified |
| Reverie | Supplier. Indian localisation vendor that may compete for enterprise/government localisation deals (not verified) |
| Speechmatics, Deepgram, AssemblyAI, Gladia, Soniox, OpenAI, AWS, Gnani, Bhashini | Pure suppliers for mSUBS purposes |

### Gaps
- Whether Sarvam, Reverie, Soniox or Speechmatics now sell end-user captioning or subtitle products was not verified this session.

---

## Summary of recommended COGS replacements for the Rate Card (all [EST], derived from the tables above)

| Baseline COGS line | Baseline USD/min | Suggested own-GPU case | Suggested cloud-fallback case | Comment |
|---|---|---|---|---|
| Live Text ASR + platform | 0.012 | 0.004–0.006 (GPU 0.001–0.004 + delivery 0.001–0.003) | 0.006–0.020 (Deepgram/AssemblyAI streaming through Google/Azure, + delivery) | Baseline sits mid-range; keep it as a blended figure |
| Live Caption ASR + delivery | 0.018 | 0.005–0.008 | 0.008–0.022 | Conservative; fine |
| Live translation per target | 0.012 | 0.001–0.006 (LLM / self-hosted MT) | 0.0135–0.0225 (AWS / Google / DeepL) | **Under-costed for cloud MT fallback.** Use 0.02 when the cloud MT path is active |
| VOD transcription | 0.006 | 0.0005–0.002 | 0.0017–0.0043 (Soniox / AssemblyAI / Deepgram batch) | Generous |
| VOD translation per target | 0.015 | about 0.002 | 0.0135–0.018 | OK for AWS; slightly low for Google NMT list |
| ASR API service | 0.008 | 0.002–0.004 | 0.002–0.006 | Fine. The issue is the $0.025 **price**, which is 3–15× supplier list prices |
| Human caption QA | 0.35 | 0.06–0.17 labour, India in-house | n/a | Conservative; keep until review time is measured |
| Human subtitle QA per target | 0.65 | Varies by language | n/a | Tier by language |
