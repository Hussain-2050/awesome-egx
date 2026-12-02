<div dir="rtl">

# Awesome EGX 📈

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![فحص الروابط](https://github.com/Hussain-2050/awesome-egx/actions/workflows/link-check.yml/badge.svg)](https://github.com/Hussain-2050/awesome-egx/actions/workflows/link-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**قائمة مرجعية لمصادر البورصة المصرية — 55 مصدرًا متحققًا منها — مع سكربت بايثون لأسعار السوق.**

كل مصدر في هذه القائمة فُحص رابطه ووصفه فعليًا قبل إضافته. آخر فحص شامل للروابط: **2 ديسمبر 2026**.

> **طريقة التحقق:** كل رابط فُحص بأداة `curl` مع تسجيل كود HTTP والرابط النهائي بعد التحويلات. الروابط التي حجبها الفحص الآلي (حماية بوتات أو حدّ طلبات أو مشكلة DNS في بيئة الفحص) فُحصت بقراءة فعلية لمحتوى الصفحة. روابط فيسبوك في قسم المجتمعات استثناء: فيسبوك يحجب أي فحص دون تسجيل دخول، فوجودها مؤكد من مصادر ثانوية موثوقة (وصف فيديوهات القنوات نفسها، وسجلات الناشر) وليس من تحميل مباشر — وهي مستثناة من الفحص الآلي الأسبوعي. الروابط تُفحص آليًا كل أسبوع عبر GitHub Action.

> ⚠️ **تنبيه:** هذه القائمة تعليمية فقط وليست توصية استثمارية. البورصة المصرية سوق متقلب، وأي قرار استثماري مسؤوليتك وحدك.

## المحتويات

- [مصادر رسمية](#مصادر-رسمية)
- [تعليم](#تعليم)
- [شركات وساطة](#شركات-وساطة)
- [أدوات وبيانات](#أدوات-وبيانات)
- [قنوات يوتيوب ومحللون](#قنوات-يوتيوب-ومحللون)
- [مجتمعات](#مجتمعات)
- [سكربت أسعار EGX](#سكربت-أسعار-egx)
- [المساهمة](#المساهمة)

## مصادر رسمية

| المصدر | الوصف |
|---|---|
| [البورصة المصرية (EGX)](https://www.egx.com.eg) | الموقع الرسمي للبورصة المصرية: أسعار ومؤشرات وإفصاحات الشركات المقيدة |
| [البورصة المصرية — الموقع التجريبي الجديد](https://beta.egx.com.eg) | النسخة التجريبية الجديدة من موقع البورصة ببيانات لحظية ومؤشرات تفاعلية وملخص جلسة |
| [الهيئة العامة للرقابة المالية (FRA)](https://www.fra.gov.eg) | الموقع الرسمي للهيئة: التراخيص والقرارات وحماية المستثمر |
| [مصر للمقاصة والإيداع والقيد المركزي (MCDR)](https://www.mcsd.com.eg) | شركة مصر للمقاصة: التسوية والحفظ المركزي وقيد الأوراق المالية بنظام القيد الإلكتروني |
| [مصر لنشر المعلومات (EGID)](https://www.egidegypt.com) | الشركة التابعة للبورصة والموزّع المعتمد لبيانات السوق والإفصاحات وأنظمة التداول |
| [صندوق حماية المستثمر](https://ipf.eg) | صندوق حماية المستثمر: يعوّض المستثمرين عن مخاطر إعسار شركات السمسرة |
| [البنك المركزي المصري](https://www.cbe.org.eg) | الموقع الرسمي للبنك المركزي: أسعار الفائدة وسعر الصرف وأخبار السياسة النقدية |
| [تطبيق البورصة المصرية الرسمي (Google Play)](https://play.google.com/store/apps/details?id=com.egx.egxgate) | التطبيق الرسمي للبورصة على أندرويد لمتابعة أسعار السوق والمؤشرات |

## تعليم

| المصدر | الوصف |
|---|---|
| [مستثمري البورصة — مكتبة فيديوهات التحليل والتعليم](https://www.investorarabia.com/2026/01/egyptian-stock-analysis-video-library.html) | مكتبة منظمة (312 فيديو) لتحليل أسهم البورصة والقيمة العادلة وتعليم المبتدئين |
| [مستثمري البورصة — الموقع](https://www.investorarabia.com) | موقع قناة مستثمري البورصة: تحليلات أسهم وقوائم مالية وتعليم استثماري |
| [CFA Society Egypt](https://www.cfasociety.org/egypt) | جمعية المحللين الماليين المعتمدين في مصر: فعاليات وتعليم مهني في الاستثمار |
| [ويكيبيديا — البورصة المصرية](https://en.wikipedia.org/wiki/Egyptian_Exchange) | مقال موسوعي عن البورصة المصرية: تاريخها ومؤشراتها وهيكلها وعدد الشركات المقيدة |
| [ثاندر — مقال Thndr Trader](https://thndr.app/blogpost/introducing-thndr-trader-built-for-those-who-see-investing-as-a-craft-not-a-game/) | مقال ثاندر عن باقة Thndr Trader ومنصة ThndrX للمتداول النشط في السوق المصري |
| [دليل اختيار وسيط مرخّص في مصر (Tadawul Capital)](https://tadawulcapital.net/brokers/best/regulated-egypt/) | دليل عربي لاختيار وسيط مرخّص في مصر مبني على سجلات الهيئة العامة للرقابة المالية والبورصة |
| [دليل شركات الوساطة في مصر (Mansa Markets)](https://www.mansamarkets.com/brokers/egypt) | دليل شركات الوساطة المرخّصة من الهيئة في مصر مع وصف كل شركة |
| [مركز دعم ثاندر](https://support.thndr.app) | مركز مساعدة ثاندر: شروحات فتح الحساب والتداول والرسوم والاشتراكات |

## شركات وساطة

| المصدر | الوصف |
|---|---|
| [EFG Hermes](https://www.efg-hermes.com) | أكبر بنك استثمار في المنطقة: وساطة وأبحاث وإدارة أصول عبر تطبيق EFG Hermes One |
| [ثاندر Thndr](https://thndr.app) | تطبيق الاستثمار الأول في مصر: أسهم البورصة وصناديق استثمار وذهب بترخيص من الهيئة |
| [بلتون Beltone](https://www.beltoneholding.com) | بنك استثمار مصري: وساطة وإدارة أصول وتمويل غير مصرفي |
| [سي آي كابيتال CI Capital](https://www.cicapital.com) | بنك استثمار: وساطة وأبحاث وإدارة أصول وتأجير تمويلي وتمويل عقاري |
| [مباشر MubasherTrade](https://www.mubashertrade.com) | شركة وساطة إقليمية: تداول أسهم البورصة المصرية وأسواق عربية وعالمية |
| [نعيم القابضة Naeem Holding](https://www.naeemholding.com) | الشركة القابضة المالكة لشركة نعيم للوساطة في الأوراق المالية |
| [فاروس Pharos](https://www.pharosholding.com) | فاروس القابضة: بنك استثمار مصري بخدمات وساطة وأبحاث |
| [إتش سي HC Securities](https://www.hc-si.com) | إتش سي للأوراق المالية والاستثمار: وساطة للمؤسسات والأفراد وأبحاث |
| [عربية أون لاين Arabeya Online](https://www.arabeyaonline.com) | شركة عربية أون لاين للوساطة: تداول إلكتروني وملخص جلسة وأسعار لحظية لمؤشرات EGX30 وEGX70 وEGX100 |
| [بايونيرز القابضة Pioneers](https://www.pioneersholding.com) | الشركة القابضة المالكة لشركة بايونيرز لتداول الأوراق المالية |
| [تيلدا Telda](https://www.telda.app) | تطبيق تيلدا: تداول أسهم البورصة وصناديق استثمار عبر شركة سمسرة مرخّصة |
| [ثاندر إكس ThndrX](https://x.thndr.app) | منصة التداول المتقدمة من ثاندر: بيانات لحظية وعمق سوق وتنبيهات أسعار |
| [سيجما كابيتال Sigma Capital](https://www.sigmacapital.com.eg) | سيجما كابيتال للأوراق المالية: شركة وساطة مصرية |

## أدوات وبيانات

| المصدر | الوصف |
|---|---|
| [TradingView — مؤشر EGX30](https://www.tradingview.com/symbols/EGX-EGX30/) | رسم بياني تفاعلي لمؤشر EGX30 مع بيانات تاريخية وأدوات تحليل فني |
| [مباشر — سوق مصر](https://www.mubasher.info/markets/EGX) | صفحة سوق مصر على مباشر: أسعار الأسهم والمؤشرات والأخبار |
| [عرب فاينانس Arab Finance](https://www.arabfinance.com) | موقع أخبار مالية: تغطية يومية لجلسات البورصة وأخبار الشركات المقيدة |
| [أموال الغد Amwal Al Ghad](https://amwalalghad.com) | موقع أموال الغد: أخبار البورصة والاقتصاد المصري لحظة بلحظة |
| [Mansa Markets — البورصة المصرية](https://www.mansamarkets.com/egypt) | صفحة بيانات حية للبورصة: المؤشرات وأكبر الأسهم والرابحين والخاسرين |
| [EGXBot — أسعار لحظية ومكونات المؤشرات](https://egxbot.com/en/index/egx30) | أسعار لحظية مجانية ومكونات مؤشر EGX30 مع تغير كل سهم |
| [FoudaLens — تقرير الجلسة اليومي](https://foudalens.com) | تقرير يومي للجلسة مع تقييم كمّي لكل سهم وأعلى الرابحين والخاسرين وأسعار الدولار |
| [جريدة المال Al Mal News](https://almalnews.com) | جريدة المال: صحيفة اقتصادية مصرية بتغطية واسعة للبورصة والشركات |
| [جريدة البورصة Al Borsa News](https://alborsanews.com) | جريدة البورصة: صحيفة متخصصة في سوق المال والشركات المصرية |
| [إنتربرايز Enterprise](https://enterprise.news) | نشرة إنتربرايز: أخبار الأعمال والاقتصاد المصري بالإنجليزية مع تغطية للبورصة |
| [ديلي نيوز إيجيبت Daily News Egypt](https://www.dailynewsegypt.com) | صحيفة ديلي نيوز إيجيبت الإنجليزية: أخبار البورصة والاقتصاد |
| [إيجيبت توداي Egypt Today](https://www.egypttoday.com) | موقع إيجيبت توداي الإنجليزي: أخبار البورصة ضمن قسم الأعمال |
| [زاوية Zawya](https://www.zawya.com) | زاوية: منصة أخبار أعمال الشرق الأوسط وشمال أفريقيا مع تغطية للسوق المصري |
| [هابي جورنال Hapi Journal](https://www.hapijournal.com) | جريدة حابي الاقتصادية: أخبار البورصة وصالون حابي عن اتجاهات السوق والمستثمرين الأفراد |
| [iFynx — ملخصات شهرية للبورصة](https://ifynx.com/blog/egx-november-2026-close-egypt-stock-market/) | ملخص شهري لأداء البورصة: إغلاق المؤشرات والقيمة السوقية وتدفقات المستثمرين |

## قنوات يوتيوب ومحللون

| المصدر | الوصف |
|---|---|
| [مستثمري البورصة Stock Investors](https://www.youtube.com/@StockInvestors) | قناة مستثمري البورصة: تحليل أساسي وقيمة عادلة لأسهم البورصة وتعليم للمبتدئين |
| [قلب البورصة](https://www.youtube.com/@MenQalbElBorsa) | قناة قلب البورصة: تحليل فني لأسهم البورصة ودعوم ومقاومات وفرص أسبوعية |
| [يلا نكسب من البورصة المصرية](https://www.youtube.com/@yalaanaksb) | قناة يلا نكسب: فرص يومية وتحليل أسهم البورصة المصرية |
| [رادار الاقتصاد (رادار الميكر)](https://www.youtube.com/@EconomicRadarEG) | قناة رادار الاقتصاد: تحليل جلسات البورصة وأخبار السوق |
| [السهم مع علاء الرفاعي](https://www.youtube.com/@al-sahm1) | قناة السهم مع علاء الرفاعي: تحليل فني ومالي للسوق والأسهم |

## مجتمعات

| المصدر | الوصف |
|---|---|
| [جروب البورصة المصرية (فيسبوك)](https://www.facebook.com/groups/4021602644518797/) | أكبر جروب فيسبوك للبورصة المصرية (222 ألف عضو) |
| [جروب يلا نكسب من البورصة المصرية (فيسبوك)](https://www.facebook.com/groups/1494663974078146/) | جروب فيسبوك الخاص بقناة يلا نكسب لمناقشة فرص البورصة |
| [جروب رادار الميكر (فيسبوك)](https://www.facebook.com/groups/1952333012829080) | جروب فيسبوك الخاص بقناة رادار الاقتصاد لمتابعة السوق |
| [قناة رادار الميكر (تيليجرام)](https://t.me/economyradar) | قناة تيليجرام لقناة رادار الاقتصاد لمتابعة السوق |
| [صفحة السهم مع الرفاعي (فيسبوك)](https://www.facebook.com/alsahm4) | صفحة فيسبوك لقناة السهم مع علاء الرفاعي |
| [صفحة يلا نكسب (فيسبوك)](https://www.facebook.com/yalaanksab) | صفحة فيسبوك لقناة يلا نكسب من البورصة المصرية |

## سكربت أسعار EGX

ملف `egx_prices.py` يجلب أسعار إغلاق البورصة المصرية من واجهة Yahoo Finance العامة للرسوم البيانية (v8) — بدون مفتاح API وبدون حساب. يعتمد على `requests` فقط (لا `yfinance`).

```bash
pip install -r requirements.txt
python egx_prices.py                  # المؤشر + قائمة المتابعة الافتراضية
python egx_prices.py --index          # مؤشر EGX 30 فقط
python egx_prices.py --symbols COMI.CA TMGH.CA
python egx_prices.py --json           # إخراج JSON
python egx_prices.py --from-csv my_prices.csv   # وضع دون اتصال (ملف CSV بأعمدة symbol,close,date[,volume])
```

مثال على الإخراج (تجربة تشغيل فعلية بتاريخ 2 ديسمبر 2026):

```
الرمز       السهم / المؤشر                 آخر إغلاق      بتاريخ  التغير %    حجم التداول
^CASE30    مؤشر EGX 30                    51,508.20  2026-12-02         —     82,904,600
COMI.CA    البنك التجاري الدولي (CIB)        125.90  2026-12-01    +1.53%      3,211,528
TMGH.CA    طلعت مصطفى القابضة                 87.00  2026-12-01    +1.16%      6,735,166
```

**حدود السكربت — اقرأها قبل الاعتماد على أرقامه:**

- **بيانات نهاية يوم فقط.** الأسعار هي آخر إغلاق يومي متاح، وليست أسعارًا لحظية (البورصة تعمل الأحد–الخميس).
- **المصدر واجهة غير رسمية من Yahoo** — مجانية وبدون مفتاح، لكن بدون أي ضمان: قد تُقيَّد أو تتغير أو يتوقف تغطيتها دون إشعار. السكربت يفشل برسالة واضحة ولا يعرض سعرًا قديمًا على أنه سعر اليوم (انظر عمود التاريخ دائمًا).
- **المؤشر متاح كـ `^CASE30` فقط** (EGX 30)؛ وEGX 70 وEGX 100 غير موجودين على Yahoo أصلًا. وياهو لا يحتفظ بتاريخ للمؤشر — يعيد شريطًا واحدًا فقط (أثناء الجلسة يعكس قيمته اللحظية، لذلك لا تظهر نسبة تغير لصف المؤشر).
- **لا يستخدم السكربت حقل `regularMarketPrice` من Yahoo إطلاقًا** لأنه متجمد منذ يوليو 2024 — بل يقرأ آخر إغلاق يومي غير فارغ من الأشرطة.
- **لو تعذّر الوصول إلى Yahoo** استخدم وضع `--from-csv` بملف أسعار من عندك.
- رمز الخروج `0` يعني وصول بيانات طازجة لرمز واحد على الأقل، و`2` يعني عدم وصول أي بيانات طازجة.

**مصادر بديلة بمفتاح (لم تُختبر مباشرة لأنها تحتاج حسابًا):** [marketstack](https://marketstack.com/) (مجاني: 100 طلب/شهر، بيانات نهاية يوم) و[Alpha Vantage](https://www.alphavantage.co/) (مجاني: 25 طلب/يوم).

## المساهمة

القائمة تكبر بمساهماتكم. اقترح مصدرًا جديدًا من المتصفح في دقيقتين — لا تحتاج أي خبرة في GitHub. اقرأ [دليل المساهمة (CONTRIBUTING.md)](CONTRIBUTING.md).

## الرخصة

[MIT](LICENSE) — المحتوى متاح للجميع.

</div>

---

# Awesome EGX 📈

**A curated list of Egyptian Exchange resources — 55 verified sources — plus a Python script for market prices.**

Every source in this list was link-checked and description-verified before inclusion. Last full link check: **December 2, 2026**.

> **Verification method:** every link was checked with `curl`, recording the final HTTP status after redirects. Links that block automated checks (bot protection, rate limits, or DNS issues in the check environment) were verified by actually reading the page. Facebook links in the Communities section are an exception: Facebook blocks any check without login, so their existence is confirmed from trusted secondary evidence (the channels' own video descriptions and the publisher's records), not from direct loading — and they are excluded from the weekly automated check. Links are checked automatically every week via a GitHub Action.

> ⚠️ **Disclaimer:** this list is educational only and not investment advice. The Egyptian Exchange is a volatile market; any investment decision is yours alone.

## Contents

- [Official Sources](#official-sources)
- [Education](#education)
- [Brokerages](#brokerages)
- [Tools & Data](#tools--data)
- [YouTube Channels & Analysts](#youtube-channels--analysts)
- [Communities](#communities)
- [EGX Prices Script](#egx-prices-script)
- [Contributing](#contributing)

## Official Sources

| Resource | Description |
|---|---|
| [The Egyptian Exchange (EGX)](https://www.egx.com.eg) | EGX official site: prices, indices and disclosures of listed companies |
| [EGX — New Beta Website](https://beta.egx.com.eg) | The new beta version of the EGX site with live data, interactive indices and session summaries |
| [Financial Regulatory Authority (FRA)](https://www.fra.gov.eg) | FRA official site: licensing, decisions and investor protection |
| [Misr for Central Clearing, Depository and Registry (MCDR)](https://www.mcsd.com.eg) | Misr for Clearing: settlement, central custody and book-entry registration of securities |
| [Egypt for Information Dissemination (EGID)](https://www.egidegypt.com) | EGX subsidiary and authorized distributor of market data, disclosures and trading systems |
| [Investor Protection Fund](https://ipf.eg) | Investor Protection Fund: compensates investors for brokerage insolvency risks |
| [Central Bank of Egypt](https://www.cbe.org.eg) | Central Bank official site: interest rates, exchange rates and monetary policy news |
| [EGX Official App (Google Play)](https://play.google.com/store/apps/details?id=com.egx.egxgate) | The official EGX Android app for tracking market prices and indices |

## Education

| Resource | Description |
|---|---|
| [Stock Investors — Analysis & Education Video Library](https://www.investorarabia.com/2026/01/egyptian-stock-analysis-video-library.html) | Organized library (312 videos) of EGX stock analysis, fair value and beginner education |
| [Stock Investors — Website](https://www.investorarabia.com) | Stock Investors channel site: stock analysis, financial statements and investment education |
| [CFA Society Egypt](https://www.cfasociety.org/egypt) | CFA Society Egypt: events and professional investment education |
| [Wikipedia — Egyptian Exchange](https://en.wikipedia.org/wiki/Egyptian_Exchange) | Encyclopedia article on the Egyptian Exchange: history, indices, structure and number of listed companies |
| [Thndr — Thndr Trader Article](https://thndr.app/blogpost/introducing-thndr-trader-built-for-those-who-see-investing-as-a-craft-not-a-game/) | Thndr's article on the Thndr Trader bundle and the ThndrX platform for active traders in the Egyptian market |
| [Licensed Broker Selection Guide for Egypt (Tadawul Capital)](https://tadawulcapital.net/brokers/best/regulated-egypt/) | Arabic guide to choosing a licensed broker in Egypt based on FRA and EGX records |
| [Brokerage Companies in Egypt Guide (Mansa Markets)](https://www.mansamarkets.com/brokers/egypt) | Guide to FRA-licensed brokerage companies in Egypt with a description of each |
| [Thndr Support Center](https://support.thndr.app) | Thndr help center: account opening, trading, fees and subscriptions explained |

## Brokerages

| Resource | Description |
|---|---|
| [EFG Hermes](https://www.efg-hermes.com) | The region's largest investment bank: brokerage, research and asset management via the EFG Hermes One app |
| [Thndr](https://thndr.app) | Egypt's leading investing app: EGX stocks, mutual funds and gold, licensed by the FRA |
| [Beltone](https://www.beltoneholding.com) | Egyptian investment bank: brokerage, asset management and non-bank finance |
| [CI Capital](https://www.cicapital.com) | Investment bank: brokerage, research, asset management, leasing and mortgage finance |
| [MubasherTrade](https://www.mubashertrade.com) | Regional brokerage: trading Egyptian Exchange stocks and Arab and global markets |
| [Naeem Holding](https://www.naeemholding.com) | Holding company owning Naeem Brokerage for securities |
| [Pharos](https://www.pharosholding.com) | Pharos Holding: Egyptian investment bank with brokerage and research services |
| [HC Securities](https://www.hc-si.com) | HC Securities & Investment: brokerage for institutions and individuals, plus research |
| [Arabeya Online](https://www.arabeyaonline.com) | Arabeya Online brokerage: online trading, session summaries and live EGX30/EGX70/EGX100 prices |
| [Pioneers Holding](https://www.pioneersholding.com) | Holding company owning Pioneers Securities |
| [Telda](https://www.telda.app) | Telda app: trading EGX stocks and mutual funds via a licensed brokerage |
| [ThndrX](https://x.thndr.app) | Thndr's advanced trading platform: live data, market depth and price alerts |
| [Sigma Capital](https://www.sigmacapital.com.eg) | Sigma Capital Securities: Egyptian brokerage company |

## Tools & Data

| Resource | Description |
|---|---|
| [TradingView — EGX30 Index](https://www.tradingview.com/symbols/EGX-EGX30/) | Interactive EGX30 chart with historical data and technical analysis tools |
| [Mubasher — Egypt Market](https://www.mubasher.info/markets/EGX) | Mubasher's Egypt market page: stock prices, indices and news |
| [Arab Finance](https://www.arabfinance.com) | Financial news site: daily coverage of EGX sessions and listed-company news |
| [Amwal Al Ghad](https://amwalalghad.com) | Amwal Al Ghad: Egyptian stock market and economy news as it happens |
| [Mansa Markets — Egyptian Exchange](https://www.mansamarkets.com/egypt) | Live EGX data page: indices, top stocks, gainers and losers |
| [EGXBot — Live Prices & Index Constituents](https://egxbot.com/en/index/egx30) | Free live prices and EGX30 constituents with each stock's change |
| [FoudaLens — Daily Session Report](https://foudalens.com) | Daily session report with a quantitative rating per stock, top gainers/losers and dollar rates |
| [Al Mal News](https://almalnews.com) | Al Mal newspaper: Egyptian economic paper with wide EGX and corporate coverage |
| [Al Borsa News](https://alborsanews.com) | Al Borsa newspaper: specialized in the capital market and Egyptian companies |
| [Enterprise](https://enterprise.news) | Enterprise newsletter: Egyptian business and economy news in English with EGX coverage |
| [Daily News Egypt](https://www.dailynewsegypt.com) | English-language Daily News Egypt: stock market and economy news |
| [Egypt Today](https://www.egypttoday.com) | Egypt Today English site: stock market news in its business section |
| [Zawya](https://www.zawya.com) | Zawya: Middle East and North Africa business news platform with Egyptian market coverage |
| [Hapi Journal](https://www.hapijournal.com) | Hapi economic newspaper: EGX news and the Hapi salon on market trends and retail investors |
| [iFynx — Monthly EGX Summaries](https://ifynx.com/blog/egx-november-2026-close-egypt-stock-market/) | Monthly EGX performance summary: index closes, market cap and investor flows |

## YouTube Channels & Analysts

| Resource | Description |
|---|---|
| [Stock Investors](https://www.youtube.com/@StockInvestors) | Stock Investors channel: fundamental analysis, fair value of EGX stocks and beginner education |
| [Men Qalb El Borsa](https://www.youtube.com/@MenQalbElBorsa) | Men Qalb El Borsa channel: technical analysis of EGX stocks, supports/resistances and weekly opportunities |
| [Yala Naksab](https://www.youtube.com/@yalaanaksb) | Yala Naksab channel: daily opportunities and Egyptian Exchange stock analysis |
| [Economic Radar](https://www.youtube.com/@EconomicRadarEG) | Economic Radar channel: EGX session analysis and market news |
| [Al Sahm with Alaa El Refaei](https://www.youtube.com/@al-sahm1) | Al Sahm channel: technical and financial analysis of the market and stocks |

## Communities

| Resource | Description |
|---|---|
| [Egyptian Exchange Group (Facebook)](https://www.facebook.com/groups/4021602644518797/) | The largest Egyptian Exchange Facebook group (222k members) |
| [Yala Naksab Group (Facebook)](https://www.facebook.com/groups/1494663974078146/) | The Yala Naksab channel's Facebook group for discussing EGX opportunities |
| [Radar El Maker Group (Facebook)](https://www.facebook.com/groups/1952333012829080) | The Economic Radar channel's Facebook group for following the market |
| [Radar El Maker (Telegram)](https://t.me/economyradar) | The Economic Radar channel's Telegram channel for following the market |
| [Al Sahm with El Refaei Page (Facebook)](https://www.facebook.com/alsahm4) | Facebook page of the Al Sahm channel with Alaa El Refaei |
| [Yala Naksab Page (Facebook)](https://www.facebook.com/yalaanksab) | Facebook page of the Yala Naksab channel |

## EGX Prices Script

`egx_prices.py` fetches Egyptian Exchange closing prices from Yahoo Finance's public chart API (v8) — no API key, no account. It depends on `requests` only (no `yfinance`).

```bash
pip install -r requirements.txt
python egx_prices.py                  # index + default watchlist
python egx_prices.py --index          # EGX 30 index only
python egx_prices.py --symbols COMI.CA TMGH.CA
python egx_prices.py --json           # JSON output
python egx_prices.py --from-csv my_prices.csv   # offline mode (CSV with symbol,close,date[,volume])
```

Sample output (real test run, December 2, 2026):

```
Symbol     Stock / Index                  Last close     As of   Change %        Volume
^CASE30    EGX 30 Index                    51,508.20  2026-12-02         —     82,904,600
COMI.CA    Commercial International Bank      125.90  2026-12-01    +1.53%      3,211,528
TMGH.CA    Talaat Moustafa Group               87.00  2026-12-01    +1.16%      6,735,166
```

**Script limits — read before trusting its numbers:**

- **End-of-day data only.** Prices are the last available daily close, not live intraday prices (EGX trades Sunday–Thursday).
- **The source is Yahoo's unofficial API** — free and keyless, but with no SLA: it may be throttled, changed, or lose coverage without notice. The script fails with a clear message and never presents a stale price as today's (always check the date column).
- **The index is available as `^CASE30` only** (EGX 30); EGX 70 and EGX 100 are not on Yahoo at all. Yahoo keeps no history for the index — it returns a single bar only (live during session hours, so no change % is shown for the index row).
- **The script never uses Yahoo's `regularMarketPrice` field** — it has been frozen since July 2024 — it reads the last non-null daily bar close instead.
- **If Yahoo is unreachable**, use `--from-csv` mode with your own price file.
- Exit code `0` means fresh data arrived for at least one symbol; `2` means no fresh data for any symbol.

**Key-based alternatives (not tested live, as they need an account):** [marketstack](https://marketstack.com/) (free: 100 requests/month, end-of-day data) and [Alpha Vantage](https://www.alphavantage.co/) (free: 25 requests/day).

## Contributing

The list grows with your contributions. Suggest a new source from your browser in two minutes — no GitHub experience needed. Read the [contribution guide (CONTRIBUTING.md)](CONTRIBUTING.md).

## License

[MIT](LICENSE) — content is open for everyone.
