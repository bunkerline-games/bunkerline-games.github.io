# -*- coding: utf-8 -*-
"""All words on the site, English and Arabic.

Tokens inside bodies: [[url:path/]] -> relative link to a site page or file, [[play]] -> Google Play link,
[[email]] -> press e-mail, [[img:path]] -> relative link to assets/img/path.
Facts and their sources (checked 2026-12-01):
- AppBrain, Google Play Top New Free / Strategy, 1 Dec 2026: US 52, ID 27, IN 34, IR 43, TR 45, PT 46, SA 46, AT 48, CZ 48, DK 48.
  IR, PT, AT, CZ, DK were never advertised in.
- Play Console device acquisitions: 26 Nov 4, 27 Nov 616, 28 Nov 1,383 (the last day the console had on 1 Dec).
- Play Console average rating, last 28 days: 4.91.
- Global launch (the campaign) 27 Nov 2026; 1.0.5 27 Nov, 1.0.6 28 Nov, 1.0.7 29 Nov, 1.0.8 submitted 1 Dec.
"""

ARTICLE_ORDER = ["charts-five-days", "update-1-0-8-dead-tide", "the-developer", "first-week-updates", "whats-next"]

ARTICLES = {
# ---------------------------------------------------------------------------------------------------------------
"charts-five-days": {
  "date": "2026-12-01",
  "hero": {"en": ("hero-launch-en", (960, 1920)), "ar": ("hero-launch-ar", (960, 1920))},
  "og": {"en": "og/og-launch-en.jpg", "ar": "og/og-launch-ar.jpg"},
  "card": {"en": "hero-launch-en-card-960", "ar": "hero-launch-ar-card-960"},
  "en": {
    "kicker": "Press release",
    "title": "From Baghdad to the charts: BUNKER LINE reaches #27 in Indonesia and #52 in the US in its first five days",
    "short": "BUNKER LINE reaches #27 in Indonesia and #52 in the US in its first five days",
    "dek": "The WW2 tower-defense game by Iraqi engineer Mohammed Samir entered Google Play’s Top New Free Strategy charts in ten countries, five of them countries where it was never advertised.",
    "hero_alt": "Five BUNKER LINE screenshots: the beach, the Secret Lab, a boss battle, the endless mode and the harbour",
    "body": """
<p class="dateline"><strong>BAGHDAD, IRAQ — 1 December 2026.</strong> BUNKER LINE, a World War II tower-defense strategy game designed and developed by Iraqi engineer Mohammed Samir, has entered Google Play’s Top New Free charts in the Strategy category in ten countries within five days of its global launch on 27 November 2026.</p>
<p>According to AppBrain, which tracks Google Play’s charts, on 1 December the game stood at <strong>#27 in Indonesia</strong> and <strong>#52 in the United States</strong> on the Top New Free Strategy chart. It also ranked #34 in India, #43 in Iran, #45 in Turkey, #46 in Portugal and Saudi Arabia, and #48 in Austria, the Czech Republic and Denmark.</p>
<ul class="ranks">
<li class="hl">Indonesia <b>#27</b></li><li>India <b>#34</b></li><li>Iran <b>#43</b></li><li>Turkey <b>#45</b></li><li>Portugal <b>#46</b></li>
<li>Saudi Arabia <b>#46</b></li><li>Austria <b>#48</b></li><li>Czech Republic <b>#48</b></li><li>Denmark <b>#48</b></li><li class="hl">United States <b>#52</b></li>
</ul>
<p class="note">The Top New Free chart ranks free games released recently. It is not Google Play’s overall strategy chart. Positions: AppBrain, Google Play Top New Free — Strategy, 1 December 2026.</p>

<h2>A small campaign, and the part nobody paid for</h2>
<p>The studio is open about how the first players arrived: through a small, self-funded Google Ads campaign in a handful of regions. Google Play Console data show more than 2,000 downloads in the game’s first three days on Google Play (26–28 November).</p>
<p>What followed was not paid for. BUNKER LINE also appeared on the new-strategy charts in Iran, Portugal, Austria, the Czech Republic and Denmark, five countries where it has never been advertised. Early players have given the game an average rating of 4.9 out of 5, according to Google Play Console.</p>

<h2>The game</h2>
<p>In BUNKER LINE, players defend a 1940s coastline against wave after wave of landing craft, infantry, tanks, bombers and kamikaze planes. They build and upgrade guns in the middle of a battle, call in air strikes and an armored train, research experimental weapons in a Secret Lab, choose tactics sent from HQ and lead with one of four commanders across four regions: the Beach, the Harbour, the Pacific and the Arctic. The full campaign can be played offline, and the game is available in 13 languages.</p>

<h2>One developer, now a studio</h2>
<p>Mohammed Samir, 30, is an engineer and a graduate of the University of Technology in Baghdad. He built BUNKER LINE on his own. A second team member has since joined, and the project has become MS Studio Games, an independent studio that plans to release six games.</p>
<blockquote>“I have loved games all my life, and I wanted to show that a game made in Baghdad can stand on the same charts as games made anywhere in the world. Seeing BUNKER LINE appear in countries where we never advertised told us that players are finding it on their own. For a team our size, that means everything.”<cite>Mohammed Samir, founder, MS Studio Games</cite></blockquote>

<h2>Four updates in the first week</h2>
<p>Since launch, BUNKER LINE has received three updates (1.0.5 to 1.0.7), which added real Google Play payments, optional rewarded ads, a new boss and a 7-day login calendar. A fourth, the major update 1.0.8, was submitted to Google Play on 1 December. It brings <a href="[[url:news/update-1-0-8-dead-tide/]]">DEAD TIDE, a zombie survival mode, and the Mad Inventions Workshop</a>, where players build machines inspired by real experimental designs of the Second World War.</p>

<h2>Availability</h2>
<p>BUNKER LINE: WW2 Tower Defense is free to play on <a href="[[play]]">Google Play</a>, with optional in-app purchases.</p>

<div class="boiler"><h3>About MS Studio Games</h3>
<p>MS Studio Games is an independent game studio based in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game, BUNKER LINE: WW2 Tower Defense, launched worldwide on Google Play in November 2026. The studio is working on five more games.</p>
<p><strong>Media contact:</strong> Mohammed Samir, founder — <a href="mailto:[[email]]">[[email]]</a><br><strong>Press kit:</strong> <a href="[[url:press/]]">fact sheet, key art, screenshots and logos</a></p></div>

<h3>Sources</h3>
<ul class="sources">
<li>Chart positions: AppBrain, Google Play “Top New Free” — Strategy, by country, 1 December 2026.</li>
<li>Downloads: Google Play Console, device acquisitions, 26–28 November 2026 (the latest days in the console on 1 December).</li>
<li>Player rating: Google Play Console, average rating over the last 28 days, as of 1 December 2026.</li>
</ul>
""",
  },
  "ar": {
    "kicker": "بيان صحفي",
    "title": "من بغداد إلى القوائم العالمية: BUNKER LINE في المركز 27 بإندونيسيا و52 بأمريكا خلال أول خمسة أيام",
    "short": "BUNKER LINE في المركز 27 بإندونيسيا و52 بأمريكا خلال أول خمسة أيام",
    "dek": "لعبة الدفاع الاستراتيجية المستوحاة من الحرب العالمية الثانية، من تطوير المهندس العراقي محمد سمير، دخلت قوائم «أفضل الألعاب المجانية الجديدة» في فئة الاستراتيجية على Google Play في عشر دول، خمس منها لم تُعرض فيها أي إعلانات للعبة.",
    "hero_alt": "خمس لقطات من BUNKER LINE: الشاطئ، والمختبر السري، ومعركة زعيم، والطور اللانهائي، والميناء",
    "body": """
<p class="dateline"><strong>بغداد، العراق — 1 كانون الأول (ديسمبر) 2026.</strong> دخلت لعبة BUNKER LINE، وهي لعبة استراتيجية ودفاع (Tower Defense) مستوحاة من أجواء الحرب العالمية الثانية صمّمها وطوّرها المهندس العراقي محمد سمير، قوائم «أفضل الألعاب المجانية الجديدة» في فئة الاستراتيجية على متجر Google Play في عشر دول، وذلك خلال خمسة أيام من إطلاقها العالمي في 27 تشرين الثاني (نوفمبر) 2026.</p>
<p>وبحسب منصة AppBrain المتخصصة في رصد قوائم Google Play، احتلت اللعبة في 1 كانون الأول <strong>المركز 27 في إندونيسيا</strong> و<strong>المركز 52 في الولايات المتحدة</strong> ضمن قائمة «أفضل الألعاب المجانية الجديدة – استراتيجية»، كما جاءت في المركز 34 في الهند، و43 في إيران، و45 في تركيا، و46 في البرتغال والسعودية، و48 في النمسا والتشيك والدنمارك.</p>
<ul class="ranks">
<li class="hl">إندونيسيا <b>27</b></li><li>الهند <b>34</b></li><li>إيران <b>43</b></li><li>تركيا <b>45</b></li><li>البرتغال <b>46</b></li>
<li>السعودية <b>46</b></li><li>النمسا <b>48</b></li><li>التشيك <b>48</b></li><li>الدنمارك <b>48</b></li><li class="hl">الولايات المتحدة <b>52</b></li>
</ul>
<p class="note">قائمة «أفضل الألعاب المجانية الجديدة» ترتّب الألعاب المجانية التي صدرت حديثاً، وليست القائمة العامة لكل ألعاب الاستراتيجية على Google Play. المصدر: AppBrain، 1 كانون الأول 2026.</p>

<h2>حملة إعلانية صغيرة، وما جاء بعدها دون إعلان</h2>
<p>يتحدث الاستوديو بشفافية عن مصدر لاعبيه الأوائل: حملة إعلانية صغيرة على Google Ads بتمويل ذاتي، استهدفت عدداً محدوداً من المناطق. وتُظهر بيانات Google Play Console أكثر من 2,000 تنزيل خلال أول ثلاثة أيام للعبة على Google Play (من 26 إلى 28 تشرين الثاني).</p>
<p>أما ما تلا ذلك فلم يكن مدفوعاً: فقد ظهرت BUNKER LINE أيضاً في قوائم الاستراتيجية الجديدة في إيران والبرتغال والنمسا والتشيك والدنمارك، وهي خمس دول لم تُعرض فيها أي إعلانات للعبة. ومنح اللاعبون الأوائل اللعبة متوسط تقييم 4.9 من 5، بحسب Google Play Console.</p>

<h2>عن اللعبة</h2>
<p>في BUNKER LINE يدافع اللاعب عن ساحل من أربعينيات القرن الماضي أمام موجات متلاحقة من زوارق الإنزال والمشاة والدبابات والقاذفات وطائرات الكاميكازي. يبني مدافعه ويطوّرها في قلب المعركة، ويستدعي الغارات الجوية والقطار المدرّع، ويطوّر أسلحة تجريبية في المختبر السري، ويختار تكتيكات ترسلها القيادة، ويقود المعارك مع واحد من أربعة قادة عبر أربع مناطق: الشاطئ، والميناء، والمحيط الهادئ، والقطب الشمالي. ويمكن لعب الحملة كاملة دون اتصال بالإنترنت، واللعبة متاحة بـ13 لغة.</p>

<h2>مطوّر واحد، ثم استوديو</h2>
<p>محمد سمير مهندس يبلغ من العمر 30 عاماً، تخرّج في الجامعة التكنولوجية ببغداد، وطوّر BUNKER LINE وحده. ثم انضم إليه عضو ثانٍ في الفريق، ليتحوّل المشروع إلى MS Studio Games، وهو استوديو مستقل يخطط لإصدار ست ألعاب.</p>
<blockquote>«أحب الألعاب طوال حياتي، وأردت أن أُثبت أن لعبة صُنعت في بغداد تستطيع أن تقف في القوائم نفسها مع ألعاب صُنعت في أي مكان في العالم. وحين رأينا BUNKER LINE تظهر في دول لم نعلن فيها أبداً، عرفنا أن اللاعبين يجدونها بأنفسهم. وبالنسبة لفريق بحجمنا، هذا يعني لنا الكثير.»<cite>محمد سمير، مؤسس MS Studio Games</cite></blockquote>

<h2>أربعة تحديثات في الأسبوع الأول</h2>
<p>منذ إطلاقها حصلت اللعبة على ثلاثة تحديثات (من 1.0.5 إلى 1.0.7) أضافت الدفع الحقيقي عبر Google Play، وإعلانات اختيارية مقابل مكافآت، وزعيماً جديداً، وتقويم دخول لسبعة أيام. أما التحديث الرابع، التحديث الكبير 1.0.8، فقد أُرسل إلى Google Play في 1 كانون الأول، ويضيف <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">طور الزومبي «المدّ الميت» و«مصنع الاختراعات المجنونة»</a> الذي يصنع فيه اللاعبون آلات مستوحاة من تصاميم تجريبية حقيقية من الحرب العالمية الثانية.</p>

<h2>التوفّر</h2>
<p>لعبة BUNKER LINE: WW2 Tower Defense مجانية على <a href="[[play]]">Google Play</a>، وفيها مشتريات اختيارية داخل اللعبة.</p>

<div class="boiler"><h3>عن MS Studio Games</h3>
<p>MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق، أسّسه المهندس محمد سمير. أطلق أولى ألعابه، BUNKER LINE: WW2 Tower Defense، عالمياً على Google Play في تشرين الثاني (نوفمبر) 2026، ويعمل حالياً على خمس ألعاب أخرى.</p>
<p><strong>للتواصل الإعلامي:</strong> محمد سمير، المؤسس — <a href="mailto:[[email]]">[[email]]</a><br><strong>الملف الصحفي:</strong> <a href="[[url:ar/press/]]">البطاقة التعريفية والصور والشعارات</a></p></div>

<h3>المصادر</h3>
<ul class="sources">
<li>مواقع الترتيب: AppBrain، قائمة «أفضل الألعاب المجانية الجديدة» – استراتيجية على Google Play حسب الدولة، 1 كانون الأول 2026.</li>
<li>التنزيلات: Google Play Console، عدد الأجهزة المكتسبة، 26–28 تشرين الثاني 2026 (آخر الأيام المتوفرة في الكونسول بتاريخ 1 كانون الأول).</li>
<li>تقييم اللاعبين: Google Play Console، متوسط التقييم لآخر 28 يوماً حتى 1 كانون الأول 2026.</li>
</ul>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"update-1-0-8-dead-tide": {
  "date": "2026-12-01",
  "hero": {"en": ("keyart-108", (960, 1600, 2400)), "ar": ("keyart-108", (960, 1600, 2400))},
  "og": {"en": "og/og-108.jpg", "ar": "og/og-108.jpg"},
  "en": {
    "kicker": "Update 1.0.8 · Event",
    "title": "Update 1.0.8: DEAD TIDE and the Mad Inventions Workshop",
    "short": "Update 1.0.8: DEAD TIDE and the Mad Inventions Workshop",
    "dek": "BUNKER LINE’s biggest update yet adds a zombie survival mode, a workshop for building the strangest machines of the Second World War, and four legendary weapons.",
    "hero_alt": "BUNKER LINE update 1.0.8 key art: THE TIDE GIANT and a zombie horde meet a rocket machine bursting out of the workshop",
    "body": """
<div class="event-box"><div class="cal"><b dir="ltr">3–22</b><span>Dec 2026</span></div>
<div><p><strong>Launch event: DEAD TIDE + Mad Inventions Workshop</strong></p>
<p>Update 1.0.8 was submitted to Google Play on 1 December and reaches every player as soon as Google’s review is complete.</p></div></div>
<p>The dead are walking out of the fog. Update 1.0.8 is the largest update to BUNKER LINE since its launch. It adds two new ways to play and a set of improvements guided by what players told us, in their reviews and in the way they play.</p>

<h2>New mode: DEAD TIDE</h2>
<p>A pale dawn fog rolls over the beach, and the dead walk out of it. DEAD TIDE is a survival mode played in chapters: hold the line against a packed horde, and bring down THE TIDE GIANT, a towering boss that only falls to well-timed strikes. Barbed wire, air strikes and every gun in your lineup have a new job here. The mode unlocks after battle 10 of the campaign.</p>
<div class="gallery">
[[shot:zombie-strike:Stop the DEAD TIDE: an air strike lands on the horde]]
[[shot:zombie-giant-strike:Bomb the giant: a strike on THE TIDE GIANT]]
[[shot:zombie-giant:THE TIDE GIANT walks out of the fog]]
[[shot:zombie-wire:The horde reaches the wire]]
</div>

<h2>New: Mad Inventions Workshop</h2>
<p>The Second World War produced some of the strangest machines ever built, and many of them never made it past testing. The Workshop brings them back. Collect parts, assemble machines inspired by real experimental designs, such as the Great Panjandrum, a rocket-driven wheel packed with explosives, and send them into battle in place of a support. Every machine you build is good for one battle, so the bench is always worth another visit.</p>

<h2>Also in 1.0.8</h2>
<ul>
<li><strong>Four legendary weapons</strong> in the Secret Lab.</li>
<li><strong>THE LAST LINE:</strong> Maj. SCORCH returns every 10 waves, joined by four new enemies.</li>
<li><strong>Commanders for gold:</strong> recruit ADA, DUKE and HAWK with gold.</li>
<li><strong>STRENGTHEN:</strong> after a defeat, one tap shows the most useful upgrade, and the campaign map now shows the next region.</li>
<li>A smaller download, earnings while you are away, and clearer store messages.</li>
</ul>

<h2>The launch event</h2>
<p>From 3 to 22 December 2026, DEAD TIDE and the Mad Inventions Workshop are BUNKER LINE’s launch event. The update is free for every player on <a href="[[play]]">Google Play</a>.</p>
<p class="note">For media: the key art and the DEAD TIDE screenshots are in the <a href="[[url:press/]]">press kit</a>, free to use in coverage of the game.</p>
""",
  },
  "ar": {
    "kicker": "التحديث 1.0.8 · حدث",
    "title": "التحديث 1.0.8: المدّ الميت ومصنع الاختراعات المجنونة",
    "short": "التحديث 1.0.8: المدّ الميت ومصنع الاختراعات المجنونة",
    "dek": "أكبر تحديث للعبة حتى الآن: طور بقاء في مواجهة الزومبي، ومصنع لصناعة أغرب آلات الحرب العالمية الثانية، وأربعة أسلحة أسطورية.",
    "hero_alt": "الصورة الرئيسية لتحديث BUNKER LINE 1.0.8: العملاق وحشد الزومبي في مواجهة آلة صاروخية تنطلق من المصنع",
    "body": """
<div class="event-box"><div class="cal"><b dir="ltr">3–22</b><span>كانون الأول 2026</span></div>
<div><p><strong>حدث الإطلاق: المدّ الميت + مصنع الاختراعات المجنونة</strong></p>
<p>أُرسل التحديث 1.0.8 إلى Google Play في 1 كانون الأول، ويصل إلى جميع اللاعبين فور انتهاء مراجعة Google.</p></div></div>
<p>الموتى يخرجون من الضباب. التحديث 1.0.8 هو الأكبر في BUNKER LINE منذ إطلاقها، ويضيف طريقتين جديدتين للعب ومجموعة من التحسينات بُنيت على ما قاله لنا اللاعبون، في تقييماتهم وفي طريقة لعبهم.</p>

<h2>طور جديد: المدّ الميت</h2>
<p>ضباب فجر شاحب يزحف فوق الشاطئ، والموتى يخرجون منه. «المدّ الميت» طور بقاء يُلعب على فصول: اصمد أمام حشد كثيف، وأسقط THE TIDE GIANT، الزعيم العملاق الذي لا يسقط إلا بضربات محسوبة التوقيت. للأسلاك الشائكة والغارات الجوية وكل مدفع في تشكيلتك دور جديد هنا. ويُفتح الطور بعد المعركة العاشرة من الحملة.</p>
<div class="gallery">
[[shot:zombie-strike:أوقف المدّ الميت: غارة جوية تسقط على الحشد]]
[[shot:zombie-giant-strike:اقصف العملاق: ضربة على THE TIDE GIANT]]
[[shot:zombie-giant:العملاق يخرج من الضباب]]
[[shot:zombie-wire:الحشد يصل إلى الأسلاك]]
</div>

<h2>جديد: مصنع الاختراعات المجنونة</h2>
<p>أنتجت الحرب العالمية الثانية بعضاً من أغرب الآلات التي صُنعت يوماً، ولم يتجاوز كثير منها مرحلة الاختبار. والمصنع يعيدها إلى الحياة: اجمع القطع، وركّب آلات مستوحاة من تصاميم تجريبية حقيقية، مثل Great Panjandrum، العجلة العملاقة المحشوة بالمتفجرات التي تدفعها الصواريخ، ثم أرسلها إلى المعركة بدلاً من أحد أسلحة الدعم. كل آلة تصنعها تكفي لمعركة واحدة، لذلك تستحق طاولة العمل زيارة جديدة دائماً.</p>

<h2>وأيضاً في 1.0.8</h2>
<ul>
<li><strong>أربعة أسلحة أسطورية</strong> في المختبر السري.</li>
<li><strong>الخط الأخير:</strong> MAJ. SCORCH يعود كل 10 موجات، ومعه أربعة أعداء جدد.</li>
<li><strong>القادة بالذهب:</strong> جنّد ADA وDUKE وHAWK بالذهب.</li>
<li><strong>زر «تقوية»:</strong> بعد الهزيمة، ضغطة واحدة تدلّك على أنفع ترقية، وخريطة الحملة تعرض المنطقة القادمة.</li>
<li>حجم تنزيل أصغر، وأرباح وأنت غائب، ورسائل أوضح في المتجر.</li>
</ul>

<h2>حدث الإطلاق</h2>
<p>من 3 إلى 22 كانون الأول (ديسمبر) 2026، يكون «المدّ الميت» و«مصنع الاختراعات المجنونة» حدثَ الإطلاق في BUNKER LINE. والتحديث مجاني لكل اللاعبين على <a href="[[play]]">Google Play</a>.</p>
<p class="note">للإعلاميين: الصورة الرئيسية ولقطات «المدّ الميت» موجودة في <a href="[[url:ar/press/]]">الملف الصحفي</a>، ومتاحة للاستخدام في التغطيات الإعلامية عن اللعبة.</p>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"the-developer": {
  "date": "2026-12-01",
  "hero": {"en": ("hero-studio", (960, 1920)), "ar": ("hero-studio", (960, 1920))},
  "og": {"en": "og/og-studio.jpg", "ar": "og/og-studio.jpg"},
  "en": {
    "kicker": "Studio",
    "title": "One engineer, one city: the story behind BUNKER LINE",
    "short": "One engineer, one city: the story behind BUNKER LINE",
    "dek": "Mohammed Samir, a 30-year-old engineer from Baghdad, built BUNKER LINE on his own. Five days after its global launch it was on the charts, and the one-man project had become a studio.",
    "hero_alt": "The four BUNKER LINE commanders: ADA, BULLDOG, DUKE and HAWK",
    "body": """
<p>Mohammed Samir is an engineer, a graduate of the University of Technology in Baghdad, and a lover of games for as long as he can remember. His first game, BUNKER LINE, is a World War II tower-defense strategy game for phones. He designed and developed it on his own.</p>
<blockquote>“I’m an engineer from Baghdad, and I have loved games all my life. I wanted to build one myself, and I did.”<cite>Mohammed Samir</cite></blockquote>

<h2>Five days</h2>
<p>BUNKER LINE launched worldwide on Google Play on 27 November 2026. Five days later, on 1 December, it stood at #27 in Indonesia and #52 in the United States on Google Play’s Top New Free Strategy chart, according to AppBrain. In total it appeared on that chart in ten countries, and five of them were countries where the game had never been advertised. <a href="[[url:news/charts-five-days/]]">Read the press release</a>.</p>

<h2>From one developer to a studio</h2>
<p>The project did not stay a one-man effort for long. A second team member has joined, and the work now carries a studio name: MS Studio Games. The plan is ambitious for a team of two: six games, with BUNKER LINE as the first.</p>
<blockquote>“We are a studio now, and this is only the beginning. Soon we will be releasing six games.”<cite>Mohammed Samir, founder, MS Studio Games</cite></blockquote>

<h2>Building in the open</h2>
<p>The studio ships fast. BUNKER LINE received three updates in its first week, and the major update 1.0.8, with the zombie mode DEAD TIDE and the Mad Inventions Workshop, followed on 1 December. Each update was shaped by what players actually did in the game. <a href="[[url:news/first-week-updates/]]">See every update since launch</a>.</p>

<div class="factbox"><h3>Fast facts</h3><dl>
<dt>Name</dt><dd>Eng. Mohammed Samir</dd>
<dt>Age</dt><dd>30</dd>
<dt>City</dt><dd>Baghdad, Iraq</dd>
<dt>Education</dt><dd>University of Technology, Baghdad</dd>
<dt>Role</dt><dd>Founder, MS Studio Games</dd>
<dt>First game</dt><dd>BUNKER LINE: WW2 Tower Defense (2026)</dd>
</dl></div>
<p>For interviews: <a href="mailto:[[email]]">[[email]]</a></p>
""",
  },
  "ar": {
    "kicker": "الاستوديو",
    "title": "مهندس واحد ومدينة واحدة: القصة وراء BUNKER LINE",
    "short": "مهندس واحد ومدينة واحدة: القصة وراء BUNKER LINE",
    "dek": "محمد سمير، مهندس من بغداد يبلغ 30 عاماً، طوّر BUNKER LINE وحده. وبعد خمسة أيام من إطلاقها عالمياً كانت في القوائم، وكان مشروع الرجل الواحد قد صار استوديو.",
    "hero_alt": "قادة BUNKER LINE الأربعة: ADA وBULLDOG وDUKE وHAWK",
    "body": """
<p>محمد سمير مهندس تخرّج في الجامعة التكنولوجية ببغداد، وعاشق للألعاب منذ أن يتذكّر. لعبته الأولى، BUNKER LINE، لعبة استراتيجية ودفاع للهواتف مستوحاة من الحرب العالمية الثانية، صمّمها وطوّرها بنفسه.</p>
<blockquote>«أنا مهندس من بغداد، وأحب الألعاب طوال حياتي. أردت أن أصنع لعبتي بنفسي، وقد فعلت.»<cite>محمد سمير</cite></blockquote>

<h2>خمسة أيام</h2>
<p>أُطلقت BUNKER LINE عالمياً على Google Play في 27 تشرين الثاني (نوفمبر) 2026. وبعد خمسة أيام، في 1 كانون الأول، كانت في المركز 27 في إندونيسيا والمركز 52 في الولايات المتحدة ضمن قائمة «أفضل الألعاب المجانية الجديدة – استراتيجية» على Google Play بحسب AppBrain، وظهرت في القائمة نفسها في عشر دول، خمس منها لم تُعرض فيها أي إعلانات للعبة. <a href="[[url:ar/news/charts-five-days/]]">اقرأ البيان الصحفي</a>.</p>

<h2>من مطوّر واحد إلى استوديو</h2>
<p>لم يبقَ المشروع جهد شخص واحد طويلاً. انضم عضو ثانٍ إلى الفريق، وصار العمل يحمل اسم استوديو: MS Studio Games. والخطة طموحة لفريق من شخصين: ست ألعاب، أولاها BUNKER LINE.</p>
<blockquote>«صرنا استوديو، وهذه مجرد البداية. قريباً سننشر ست ألعاب.»<cite>محمد سمير، مؤسس MS Studio Games</cite></blockquote>

<h2>تطوير أمام اللاعبين</h2>
<p>يعمل الاستوديو بسرعة: حصلت BUNKER LINE على ثلاثة تحديثات في أسبوعها الأول، ثم جاء التحديث الكبير 1.0.8 بطور الزومبي «المدّ الميت» و«مصنع الاختراعات المجنونة» في 1 كانون الأول. وكل تحديث منها بُني على ما فعله اللاعبون فعلاً داخل اللعبة. <a href="[[url:ar/news/first-week-updates/]]">شاهد كل التحديثات منذ الإطلاق</a>.</p>

<div class="factbox"><h3>بطاقة سريعة</h3><dl>
<dt>الاسم</dt><dd>المهندس محمد سمير</dd>
<dt>العمر</dt><dd>30 عاماً</dd>
<dt>المدينة</dt><dd>بغداد، العراق</dd>
<dt>الدراسة</dt><dd>الجامعة التكنولوجية، بغداد</dd>
<dt>الدور</dt><dd>مؤسس MS Studio Games</dd>
<dt>أول لعبة</dt><dd>BUNKER LINE: WW2 Tower Defense (2026)</dd>
</dl></div>
<p>لطلبات المقابلات: <a href="mailto:[[email]]">[[email]]</a></p>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"first-week-updates": {
  "date": "2026-12-01",
  "hero": {"en": ("hero-updates-en", (960, 1920)), "ar": ("hero-updates-ar", (960, 1920))},
  "og": {"en": "og/og-updates-en.jpg", "ar": "og/og-updates-ar.jpg"},
  "en": {
    "kicker": "Updates",
    "title": "Four updates in the first week: how BUNKER LINE is built in the open",
    "short": "Four updates in the first week: how BUNKER LINE is built in the open",
    "dek": "Real prices and rewarded ads, opt-in play statistics, a new boss and a zombie mode: a look at every update since launch, and why they came so fast.",
    "hero_alt": "Three BUNKER LINE screenshots: THE BRUTE boss, the DEAD TIDE zombie mode and an upgrade in the Arctic",
    "body": """
<p>Most games take a breath after launch. BUNKER LINE went the other way: one update a day for its first three days, and a major update on day five. The reason is simple. A small studio learns fastest from its players, and the sooner a fix ships, the sooner it helps them.</p>
<ol class="timeline">
<li><time>27 November</time><h3>Global launch</h3><p>BUNKER LINE launches worldwide on Google Play.</p></li>
<li><time>27 November · 1.0.5</time><h3>Real prices and rewarded ads</h3><p>Real Google Play prices and payments. Optional short ads that pay out rewards: retry a lost wave, a free supply crate, a doubled victory. The odds of every crate shown in the shop, and privacy settings for players in Europe and the UK.</p></li>
<li><time>28 November · 1.0.6</time><h3>Play statistics that players control</h3><p>SHARE PLAY STATS: anonymous statistics show where the game is too hard or unclear. Players can switch them off at any time, and in Europe, the UK and Switzerland they stay off until a player turns them on. THE LAST LINE now speaks every language in the game.</p></li>
<li><time>29 November · 1.0.7</time><h3>A new boss and a reason to come back</h3><p>THE BRUTE, a gas-mask giant with a machine gun, now holds the beach at battle 10. A New Year bundle with three limited holiday weapons, a 7-day login calendar, CONTINUE from the wave you lost, x3 victory rewards and a welcome gift.</p></li>
<li><time>1 December · 1.0.8 (in review)</time><h3>DEAD TIDE and the Workshop</h3><p>The zombie mode DEAD TIDE, the Mad Inventions Workshop, four legendary weapons, commanders for gold, STRENGTHEN after a defeat and a smaller download. <a href="[[url:news/update-1-0-8-dead-tide/]]">Read about update 1.0.8</a>.</p></li>
</ol>

<h2>What the data changed</h2>
<p>Several of these changes came straight from how people played. When the play statistics showed where players stopped after a defeat, update 1.0.8 added STRENGTHEN, a one-tap pointer to the most useful upgrade. And because a strategy game lives on players coming back, the Workshop gives them a reason to return between battles.</p>
<blockquote>“Players tell you what the game needs. Sometimes they say it in reviews, but mostly they show it in how they play. Our job is to listen fast.”<cite>Mohammed Samir, founder, MS Studio Games</cite></blockquote>
""",
  },
  "ar": {
    "kicker": "التحديثات",
    "title": "أربعة تحديثات في الأسبوع الأول: كيف تُبنى BUNKER LINE أمام لاعبيها",
    "short": "أربعة تحديثات في الأسبوع الأول: كيف تُبنى BUNKER LINE أمام لاعبيها",
    "dek": "أسعار حقيقية وإعلانات بمكافآت، وإحصاءات لعب يتحكم بها اللاعب، وزعيم جديد، وطور زومبي: نظرة على كل تحديث منذ الإطلاق، ولماذا جاءت بهذه السرعة.",
    "hero_alt": "ثلاث لقطات من BUNKER LINE: الزعيم THE BRUTE، وطور الزومبي «المدّ الميت»، وترقية في القطب الشمالي",
    "body": """
<p>تأخذ معظم الألعاب استراحة بعد إطلاقها، أما BUNKER LINE فسارت في الاتجاه المعاكس: تحديث كل يوم في أيامها الثلاثة الأولى، ثم تحديث كبير في اليوم الخامس. والسبب بسيط: الاستوديو الصغير يتعلّم أسرع ما يتعلّم من لاعبيه، وكلما وصل الإصلاح أسرع، نفعهم أسرع.</p>
<ol class="timeline">
<li><time>27 تشرين الثاني</time><h3>الإطلاق العالمي</h3><p>BUNKER LINE تنطلق عالمياً على Google Play.</p></li>
<li><time>27 تشرين الثاني · 1.0.5</time><h3>أسعار حقيقية وإعلانات بمكافآت</h3><p>أسعار ومدفوعات Google Play الحقيقية. إعلانات قصيرة اختيارية تمنح مكافآت: إعادة موجة خاسرة، وصندوق إمدادات مجاني، ومضاعفة غنائم النصر. وعرض احتمالات كل صندوق في المتجر، وإعدادات خصوصية للاعبين في أوروبا والمملكة المتحدة.</p></li>
<li><time>28 تشرين الثاني · 1.0.6</time><h3>إحصاءات لعب يتحكم بها اللاعب</h3><p>«مشاركة إحصاءات اللعب»: إحصاءات مجهولة الهوية تُظهر أين تكون اللعبة صعبة أو غير واضحة، ويستطيع اللاعب إيقافها في أي وقت، وفي أوروبا والمملكة المتحدة وسويسرا تبقى متوقفة حتى يشغّلها اللاعب بنفسه. و«الخط الأخير» صار يتحدث كل لغات اللعبة.</p></li>
<li><time>29 تشرين الثاني · 1.0.7</time><h3>زعيم جديد وسبب للعودة</h3><p>THE BRUTE، عملاق بقناع غاز ورشاش، يحرس الشاطئ في المعركة العاشرة. حزمة رأس السنة بثلاثة أسلحة احتفالية محدودة، وتقويم دخول لسبعة أيام، والمتابعة من الموجة التي خسرتها، ومكافآت نصر مضاعفة ثلاث مرات، وهدية ترحيب.</p></li>
<li><time>1 كانون الأول · 1.0.8 (قيد المراجعة)</time><h3>المدّ الميت والمصنع</h3><p>طور الزومبي «المدّ الميت»، و«مصنع الاختراعات المجنونة»، وأربعة أسلحة أسطورية، والقادة بالذهب، وزر «تقوية» بعد الهزيمة، وحجم تنزيل أصغر. <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">اقرأ عن التحديث 1.0.8</a>.</p></li>
</ol>

<h2>ما الذي غيّرته البيانات</h2>
<p>جاءت عدة تغييرات مباشرةً من طريقة لعب الناس. فعندما أظهرت إحصاءات اللعب أين يتوقف اللاعبون بعد الهزيمة، أضاف التحديث 1.0.8 زر «تقوية» الذي يدلّ بضغطة واحدة على أنفع ترقية. ولأن لعبة الاستراتيجية تعيش على عودة لاعبيها، يمنحهم المصنع سبباً للعودة بين المعارك.</p>
<blockquote>«اللاعبون يخبرونك بما تحتاجه اللعبة؛ أحياناً في التقييمات، لكن غالباً في طريقة لعبهم. ومهمتنا أن نسمع بسرعة.»<cite>محمد سمير، مؤسس MS Studio Games</cite></blockquote>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"whats-next": {
  "date": "2026-12-01",
  "hero": {"en": ("hero-next-en", (960, 1920)), "ar": ("hero-next-ar", (960, 1920))},
  "og": {"en": "og/og-next-en.jpg", "ar": "og/og-next-ar.jpg"},
  "en": {
    "kicker": "Roadmap",
    "title": "What’s next: new weapons, new supports and a first Season Pass",
    "short": "What’s next: new weapons, new supports and a first Season Pass",
    "dek": "A first look at what MS Studio Games is planning for BUNKER LINE after update 1.0.8. Plans can change, but this is where we are heading.",
    "hero_alt": "Three BUNKER LINE screenshots: the Secret Lab, the tactics cards and the Pacific",
    "body": """
<p>With update 1.0.8 on its way, the studio is already planning the next one. Here is what we are working toward for BUNKER LINE 1.0.9 and beyond. As with any roadmap, details may change before release.</p>

<h2>Nine new weapons and four new supports</h2>
<p>The arsenal is growing. Update 1.0.9 is planned to add nine new weapons and four new supports, built in the same spirit as the current ones: unlocked through the campaign, upgraded in the Armory, and each with a clear role on the battlefield.</p>

<h2>A first Season Pass</h2>
<p>BUNKER LINE’s first Season Pass is planned for update 1.0.9: a free track and a premium track, seasonal missions, and exclusive rewards that cannot be found anywhere else in the game.</p>

<h2>More DEAD TIDE</h2>
<p>The zombie mode will keep growing after launch, starting with new missions.</p>

<h2>Beyond BUNKER LINE</h2>
<p>MS Studio Games is preparing five more games, and two of them are already in closed testing on Google Play. The studio will share more about them when they are ready.</p>
<p class="note">Follow the news here, or get BUNKER LINE free on <a href="[[play]]">Google Play</a> to see each update first.</p>
""",
  },
  "ar": {
    "kicker": "خارطة الطريق",
    "title": "ما القادم: أسلحة جديدة، ودعم جديد، وأول تذكرة موسم",
    "short": "ما القادم: أسلحة جديدة، ودعم جديد، وأول تذكرة موسم",
    "dek": "نظرة أولى على ما يخطط له MS Studio Games في BUNKER LINE بعد التحديث 1.0.8. الخطط قابلة للتغيير، لكن هذا هو الاتجاه.",
    "hero_alt": "ثلاث لقطات من BUNKER LINE: المختبر السري، وبطاقات التكتيك، والمحيط الهادئ",
    "body": """
<p>مع اقتراب التحديث 1.0.8، بدأ الاستوديو التخطيط للتحديث التالي. هذا ما نعمل عليه للإصدار 1.0.9 وما بعده، ومثل أي خارطة طريق، قد تتغيّر التفاصيل قبل الإصدار.</p>

<h2>تسعة أسلحة جديدة وأربعة أسلحة دعم</h2>
<p>الترسانة تكبر: يُخطَّط أن يضيف التحديث 1.0.9 تسعة أسلحة جديدة وأربعة أسلحة دعم جديدة، بالروح نفسها للأسلحة الحالية: تُفتح عبر الحملة، وتُطوَّر في الترسانة، ولكل منها دور واضح في ساحة المعركة.</p>

<h2>أول تذكرة موسم</h2>
<p>يُخطَّط لإطلاق أول تذكرة موسم (Season Pass) في التحديث 1.0.9: مسار مجاني ومسار مميّز، ومهام موسمية، ومكافآت حصرية لا توجد في أي مكان آخر في اللعبة.</p>

<h2>المزيد من المدّ الميت</h2>
<p>سيواصل طور الزومبي النمو بعد إطلاقه، بدءاً بمهام جديدة.</p>

<h2>ما بعد BUNKER LINE</h2>
<p>يعمل MS Studio Games على خمس ألعاب أخرى، اثنتان منها في مرحلة الاختبار المغلق على Google Play حالياً، وسيكشف الاستوديو المزيد عنها حين تصبح جاهزة.</p>
<p class="note">تابع الأخبار هنا، أو حمّل BUNKER LINE مجاناً من <a href="[[play]]">Google Play</a> لتكون أول من يرى كل تحديث.</p>
""",
  },
},
}

# ---------------------------------------------------------------------------------------------------------------
UI = {
"en": {
  "dir": "ltr", "html_lang": "en", "og_locale": "en_US",
  "site_name": "BUNKER LINE",
  "studio_line": "MS Studio Games",
  "nav": [("", "Game"), ("news/", "News"), ("press/", "Press kit"), ("studio/", "Studio")],
  "lang_label": "العربية", "lang_name": "Arabic",
  "cta": "Get it on Google Play",
  "skip": "Skip to content",
  "menu": "Menu",
  "home_title": "BUNKER LINE — WW2 tower-defense strategy game | MS Studio Games",
  "home_desc": "BUNKER LINE is a free WW2 tower-defense strategy game for Android, made in Baghdad by MS Studio Games. #27 in Indonesia and #52 in the US on Google Play’s Top New Free Strategy chart in its first five days.",
  "hero_pill_tag": "New",
  "hero_pill": "Update 1.0.8: DEAD TIDE + Mad Inventions Workshop",
  "hero_tag": "<strong>Hold the line.</strong> A WW2 tower-defense strategy game where every battle can be won more than one way. Made in Baghdad.",
  "press_btn": "Press kit",
  "stats": [("#27", "Indonesia · Top New Free Strategy"), ("#52", "United States · Top New Free Strategy"), ("10", "countries on the new-strategy charts"), ("2,000+", "downloads in the first three days on Google Play"), ("4.9", "average player rating")],
  "stats_src": "Chart positions: AppBrain, Google Play Top New Free — Strategy, 1 December 2026. Downloads (26–28 November) and rating: Google Play Console.",
  "game_kicker": "The game",
  "game_title": "Every battle can be won more than one way.",
  "game_lead": "Landing craft storm a 1940s coastline wave after wave: infantry, flamers, tanks, bombers, kamikaze planes and suicide boats. Build your guns, call in the air strike, set your traps and hold the line.",
  "features": [
    ("defend", "Hold the beach", "Machine guns shred infantry, howitzers crack tanks and flak tears planes from the sky. Drag an air strike across a landing at exactly the right moment."),
    ("upgrade", "Upgrade mid-battle", "Tap any gun during the fight to see its numbers, then upgrade it on the spot, all the way to MAX."),
    ("lab", "The Secret Lab", "Find secret weapon pieces, research them and assemble experimental weapons such as the PHANTOM WING."),
    ("tactics", "Orders from HQ", "Every few waves HQ sends new tactics. Pick one and build a plan that beats the enemy coming next."),
    ("boss", "Boss battles", "Every region ends with a boss that needs its own plan, like THE BRUTE at battle 10."),
    ("endless", "Four regions, one endless line", "The Beach, the Harbour, the Pacific and the Arctic, then THE LAST LINE: an endless mode from dawn into the storm."),
  ],
  "tide_kicker": "New in 1.0.8",
  "tide_title": "DEAD TIDE",
  "tide_text": "A pale dawn fog rolls over the beach, and the dead walk out of it. Hold the line against the horde and THE TIDE GIANT in BUNKER LINE’s new survival mode, and build the strangest machines of the war in the Mad Inventions Workshop.",
  "tide_link": "Read about update 1.0.8",
  "tide_alts": ("An air strike lands on the zombie horde", "THE TIDE GIANT walks out of the fog"),
  "news_kicker": "Newsroom", "news_title": "Latest news", "news_all": "All news",
  "made_kicker": "Made in Baghdad",
  "made_title": "One engineer. Now a studio.",
  "made_text": "BUNKER LINE was designed and developed by one engineer in Baghdad, Mohammed Samir. Today it is the first game from MS Studio Games, a small studio with six games on its roadmap.",
  "made_story": "Read the story", "made_studio": "About the studio",
  "presscta_title": "For press and creators",
  "presscta_text": "Fact sheet, key art, screenshots in English and Arabic, logos and commander renders. Everything is free to use in coverage of BUNKER LINE.",
  "presscta_open": "Open the press kit", "presscta_zip": "Download all",
  "news_page_title": "News", "news_page_lead": "Announcements, updates and stories from BUNKER LINE and MS Studio Games.",
  "news_page_desc": "News, updates and press releases about BUNKER LINE, the WW2 tower-defense game from MS Studio Games in Baghdad.",
  "by": "MS Studio Games", "min_read": "min read", "published": "Published",
  "share": "Share", "copy_link": "Copy link", "copied": "Link copied",
  "back_news": "All news", "related": "More news",
  "foot_about": "BUNKER LINE is a WW2 tower-defense strategy game for Android by MS Studio Games, an independent studio in Baghdad, Iraq.",
  "foot_game": "Game", "foot_studio": "Studio", "foot_contact": "Contact",
  "foot_links_game": [("[[play]]", "Google Play"), ("news/update-1-0-8-dead-tide/", "Update 1.0.8"), ("[[privacy]]", "Privacy policy")],
  "foot_links_studio": [("studio/", "About MS Studio Games"), ("news/the-developer/", "The developer"), ("news/", "News")],
  "foot_links_contact": [("press/", "Press kit"), ("mailto:[[email]]", "E-mail us")],
  "legal": "© 2026 MS Studio Games · Baghdad, Iraq",
  "legal2": "Google Play is a trademark of Google LLC.",
  "nf_title": "Lost behind the line", "nf_text": "This page doesn’t exist, or it has moved.", "nf_home": "Back to the front",
},
"ar": {
  "dir": "rtl", "html_lang": "ar", "og_locale": "ar_AR",
  "site_name": "BUNKER LINE",
  "studio_line": "MS Studio Games",
  "nav": [("ar/", "اللعبة"), ("ar/news/", "الأخبار"), ("ar/press/", "الملف الصحفي"), ("ar/studio/", "الاستوديو")],
  "lang_label": "English", "lang_name": "English",
  "cta": "حمّلها من Google Play",
  "skip": "انتقل إلى المحتوى",
  "menu": "القائمة",
  "home_title": "BUNKER LINE — لعبة استراتيجية ودفاع من الحرب العالمية الثانية | MS Studio Games",
  "home_desc": "BUNKER LINE لعبة استراتيجية ودفاع مجانية لأندرويد من أجواء الحرب العالمية الثانية، صُنعت في بغداد على يد MS Studio Games. المركز 27 في إندونيسيا و52 في الولايات المتحدة ضمن قائمة أفضل الألعاب المجانية الجديدة – استراتيجية على Google Play خلال أول خمسة أيام.",
  "hero_pill_tag": "جديد",
  "hero_pill": "التحديث 1.0.8: المدّ الميت + مصنع الاختراعات المجنونة",
  "hero_tag": "<strong>اصمد على الخط.</strong> لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة. صُنعت في بغداد.",
  "press_btn": "الملف الصحفي",
  "stats": [("#27", "إندونيسيا · أفضل الألعاب المجانية الجديدة – استراتيجية"), ("#52", "الولايات المتحدة · أفضل الألعاب المجانية الجديدة – استراتيجية"), ("10", "دول في قوائم الاستراتيجية الجديدة"), ("+2,000", "تنزيل في أول ثلاثة أيام على Google Play"), ("4.9", "متوسط تقييم اللاعبين")],
  "stats_src": "مواقع الترتيب: AppBrain، قائمة «أفضل الألعاب المجانية الجديدة» – استراتيجية على Google Play، 1 كانون الأول 2026. التنزيلات (26–28 تشرين الثاني) والتقييم: Google Play Console.",
  "game_kicker": "اللعبة",
  "game_title": "كل معركة يمكن الفوز بها بأكثر من طريقة.",
  "game_lead": "زوارق الإنزال تهاجم ساحلاً من أربعينيات القرن الماضي موجةً بعد موجة: مشاة، وجنود لهب، ودبابات، وقاذفات، وطائرات كاميكازي، وزوارق انتحارية. ابنِ مدافعك، واستدعِ الغارة الجوية، وانصب فخاخك، واصمد على الخط.",
  "features": [
    ("defend", "اصمد على الشاطئ", "الرشاشات تحصد المشاة، والهاوتزر يحطّم الدبابات، ومضادات الطائرات تُسقطها من السماء. اسحب الغارة الجوية فوق الإنزال في اللحظة المناسبة تماماً."),
    ("upgrade", "طوّر وسط المعركة", "اضغط على أي مدفع أثناء القتال لترى أرقامه، وطوّره في اللحظة نفسها حتى أعلى مستوى."),
    ("lab", "المختبر السري", "اجمع قطع الأسلحة السرية، وابحث فيها، وركّب أسلحة تجريبية مثل PHANTOM WING."),
    ("tactics", "أوامر القيادة", "كل بضع موجات ترسل القيادة تكتيكات جديدة. اختر واحداً منها وابنِ خطة تهزم العدو القادم."),
    ("boss", "معارك الزعماء", "كل منطقة تنتهي بزعيم يحتاج خطة خاصة به، مثل THE BRUTE في المعركة العاشرة."),
    ("endless", "أربع مناطق وخط بلا نهاية", "الشاطئ والميناء والمحيط الهادئ والقطب الشمالي، ثم «الخط الأخير»: طور بلا نهاية من الفجر حتى العاصفة."),
  ],
  "tide_kicker": "جديد في 1.0.8",
  "tide_title": "المدّ الميت",
  "tide_text": "ضباب فجر شاحب يغطي الشاطئ، والموتى يخرجون منه. اصمد أمام الحشد وTHE TIDE GIANT في طور البقاء الجديد، واصنع أغرب آلات الحرب في «مصنع الاختراعات المجنونة».",
  "tide_link": "اقرأ عن التحديث 1.0.8",
  "tide_alts": ("غارة جوية تسقط على حشد الزومبي", "العملاق يخرج من الضباب"),
  "news_kicker": "غرفة الأخبار", "news_title": "آخر الأخبار", "news_all": "كل الأخبار",
  "made_kicker": "صُنعت في بغداد",
  "made_title": "مهندس واحد. واليوم استوديو.",
  "made_text": "صمّم BUNKER LINE وطوّرها مهندس واحد من بغداد، هو محمد سمير. واليوم هي أولى ألعاب MS Studio Games، الاستوديو الصغير الذي يعمل على ست ألعاب.",
  "made_story": "اقرأ القصة", "made_studio": "عن الاستوديو",
  "presscta_title": "للصحافة وصنّاع المحتوى",
  "presscta_text": "البطاقة التعريفية، والصورة الرئيسية، ولقطات الشاشة بالعربية والإنجليزية، والشعارات وصور القادة. كلها متاحة للاستخدام في التغطيات الإعلامية عن BUNKER LINE.",
  "presscta_open": "افتح الملف الصحفي", "presscta_zip": "تنزيل الكل",
  "news_page_title": "الأخبار", "news_page_lead": "إعلانات وتحديثات وقصص من BUNKER LINE وMS Studio Games.",
  "news_page_desc": "أخبار وتحديثات وبيانات صحفية عن BUNKER LINE، لعبة الدفاع من أجواء الحرب العالمية الثانية من MS Studio Games في بغداد.",
  "by": "MS Studio Games", "min_read": "دقائق للقراءة", "published": "نُشر في",
  "share": "شارك", "copy_link": "انسخ الرابط", "copied": "تم نسخ الرابط",
  "back_news": "كل الأخبار", "related": "أخبار أخرى",
  "foot_about": "BUNKER LINE لعبة استراتيجية ودفاع لأندرويد من أجواء الحرب العالمية الثانية، من MS Studio Games، الاستوديو المستقل في بغداد، العراق.",
  "foot_game": "اللعبة", "foot_studio": "الاستوديو", "foot_contact": "تواصل",
  "foot_links_game": [("[[play]]", "Google Play"), ("ar/news/update-1-0-8-dead-tide/", "التحديث 1.0.8"), ("[[privacy]]", "سياسة الخصوصية")],
  "foot_links_studio": [("ar/studio/", "عن MS Studio Games"), ("ar/news/the-developer/", "المطوّر"), ("ar/news/", "الأخبار")],
  "foot_links_contact": [("ar/press/", "الملف الصحفي"), ("mailto:[[email]]", "راسلنا")],
  "legal": "© 2026 MS Studio Games · بغداد، العراق",
  "legal2": "Google Play علامة تجارية لشركة Google LLC.",
  "nf_title": "ضعت خلف الخط", "nf_text": "هذه الصفحة غير موجودة، أو نُقلت.", "nf_home": "العودة إلى الجبهة",
},
}

# ---------------------------------------------------------------------------------------------------------------
PRESS = {
"en": {
  "title": "Press kit", "lead": "Everything you need to cover BUNKER LINE. All images are free to use in articles, videos and reviews about the game.",
  "desc": "BUNKER LINE press kit: fact sheet, description, chart positions, key art, screenshots, logos and contact for MS Studio Games.",
  "fs_title": "Fact sheet",
  "facts": [
    ("Developer", "MS Studio Games<br>Baghdad, Iraq"),
    ("Founder", "Eng. Mohammed Samir"),
    ("Release date", "26 November 2026 on Google Play; worldwide launch 27 November 2026"),
    ("Platform", "Android (Google Play)"),
    ("Price", "Free to play, optional in-app purchases and optional rewarded ads"),
    ("Genre", "Tower defense, strategy"),
    ("Setting", "Second World War, a 1940s coastline"),
    ("Languages", "13: English, Arabic, French, German, Spanish, Italian, Portuguese (Brazil), Russian, Turkish, Indonesian, Japanese, Korean, Chinese (Simplified)"),
    ("Offline", "The full campaign plays offline"),
    ("Website", "<a href=\"https://bunkerline-games.github.io/\">bunkerline-games.github.io</a>"),
    ("Google Play", "<a href=\"[[play]]\">BUNKER LINE: WW2 Tower Defense</a>"),
    ("Press contact", "<a href=\"mailto:[[email]]\">[[email]]</a>"),
  ],
  "zip_btn": "Download the press kit",
  "s_desc": "Description",
  "description": "<p>BUNKER LINE is a World War II tower-defense strategy game where every battle can be won more than one way. Landing craft storm a 1940s coastline wave after wave: infantry squads, flamers, tanks, bombers, kamikaze planes and suicide boats. Players build and upgrade guns in the middle of the fight, call in air strikes and an armored train, research experimental weapons in a Secret Lab and lead with one of four commanders across four regions.</p><p>Update 1.0.8 adds DEAD TIDE, a zombie survival mode, and the Mad Inventions Workshop, where players build machines inspired by real experimental designs of the war.</p>",
  "s_history": "History",
  "history": "<p>BUNKER LINE was designed and developed by Mohammed Samir, an engineer from Baghdad, working alone. The game launched worldwide on Google Play on 27 November 2026, supported by a small, self-funded ad campaign. Within five days it had entered Google Play’s Top New Free Strategy charts in ten countries, including five where it was never advertised, and it had received three updates, with the major update 1.0.8 following on 1 December. A second team member has since joined, and the project has grown into MS Studio Games.</p>",
  "s_features": "Features",
  "features": [
    "Tower defense with more than one way to win: guns, air strikes, barbed wire, minefields, depth charges, naval bombardment and an armored train.",
    "Upgrade any gun in the middle of a battle.",
    "The Secret Lab: research and assemble experimental weapons.",
    "Orders from HQ: tactics cards that change a whole battle.",
    "Four commanders, BULLDOG, ADA, DUKE and HAWK, each with a special ability.",
    "Four regions, each ending in a boss: the Beach, the Harbour, the Pacific and the Arctic.",
    "THE LAST LINE: an endless mode from dawn into the storm.",
    "New in 1.0.8: the DEAD TIDE zombie mode and the Mad Inventions Workshop.",
    "The full campaign plays offline, in 13 languages.",
  ],
  "s_charts": "Chart positions",
  "charts_intro": "Google Play, Top New Free — Strategy, by country. Source: AppBrain, 1 December 2026, five days after the global launch.",
  "charts_cols": ("Position", "Country", ""),
  "charts": [("27", "Indonesia", ""), ("34", "India", ""), ("43", "Iran", "No advertising"), ("45", "Turkey", ""), ("46", "Portugal", "No advertising"), ("46", "Saudi Arabia", ""), ("48", "Austria", "No advertising"), ("48", "Czech Republic", "No advertising"), ("48", "Denmark", "No advertising"), ("52", "United States", "")],
  "charts_note": "The Top New Free chart ranks free games released recently; it is not the overall strategy chart.",
  "s_numbers": "Key numbers",
  "numbers": [("2,000+", "downloads in the first three days on Google Play", "Google Play Console, 26–28 Nov 2026"), ("4.9 / 5", "average player rating", "Google Play Console, last 28 days"), ("4", "updates in the first week", "1.0.5 to 1.0.8"), ("13", "languages", "in the game")],
  "s_images": "Images",
  "img_keyart": "Key art, update 1.0.8 (3840 × 2160)",
  "img_shots": "Screenshots (English)",
  "img_tide": "DEAD TIDE (English)",
  "img_other": "The Arabic screenshots are on the <a href=\"[[url:ar/press/]]\">Arabic press page</a> and in the ZIP.",
  "s_logo": "Logo and icon",
  "logo_dl": [("press/bunker-line-logo-transparent.png", "Logo, transparent PNG"), ("press/bunker-line-app-icon-1024.png", "App icon, 1024 px"), ("press/bunker-line-1.0.8-key-art-3840x2160.jpg", "Key art, 3840 × 2160")],
  "logo_note": "Please don’t alter, recolour or crop the logo.",
  "s_cmdrs": "Commanders",
  "cmdrs_note": "Transparent PNG renders of the four commanders are in the ZIP.",
  "s_about": "About MS Studio Games",
  "about": "MS Studio Games is an independent game studio based in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game, BUNKER LINE: WW2 Tower Defense, launched worldwide on Google Play in November 2026. The studio is working on five more games.",
  "copy": "Copy text", "copied": "Copied",
  "s_team": "Team",
  "team": "<p><strong>Mohammed Samir</strong>, founder: design and development. Engineer, University of Technology, Baghdad.<br>A second team member joined in November 2026.</p>",
  "s_contact": "Contact",
  "contact": "<p>Press, interviews and partnerships: <a href=\"mailto:[[email]]\">[[email]]</a></p>",
  "zip_label": "ZIP",
},
"ar": {
  "title": "الملف الصحفي", "lead": "كل ما تحتاجه لتغطية BUNKER LINE. جميع الصور متاحة للاستخدام في المقالات والفيديوهات والمراجعات عن اللعبة.",
  "desc": "الملف الصحفي للعبة BUNKER LINE: البطاقة التعريفية، والوصف، ومواقع الترتيب، والصورة الرئيسية، ولقطات الشاشة، والشعارات، ووسائل التواصل مع MS Studio Games.",
  "fs_title": "البطاقة التعريفية",
  "facts": [
    ("المطوّر", "MS Studio Games<br>بغداد، العراق"),
    ("المؤسس", "المهندس محمد سمير"),
    ("تاريخ الإصدار", "26 تشرين الثاني (نوفمبر) 2026 على Google Play، والإطلاق العالمي في 27 تشرين الثاني 2026"),
    ("المنصة", "أندرويد (Google Play)"),
    ("السعر", "مجانية، مع مشتريات اختيارية داخل اللعبة وإعلانات اختيارية بمكافآت"),
    ("النوع", "دفاع الأبراج (Tower Defense)، استراتيجية"),
    ("الأجواء", "الحرب العالمية الثانية، ساحل من أربعينيات القرن الماضي"),
    ("اللغات", "13 لغة: العربية، والإنجليزية، والفرنسية، والألمانية، والإسبانية، والإيطالية، والبرتغالية (البرازيل)، والروسية، والتركية، والإندونيسية، واليابانية، والكورية، والصينية المبسطة"),
    ("بدون إنترنت", "الحملة كاملة تعمل دون اتصال"),
    ("الموقع", "<a href=\"https://bunkerline-games.github.io/ar/\">bunkerline-games.github.io</a>"),
    ("Google Play", "<a href=\"[[play]]\">BUNKER LINE: WW2 Tower Defense</a>"),
    ("التواصل الصحفي", "<a href=\"mailto:[[email]]\">[[email]]</a>"),
  ],
  "zip_btn": "تنزيل الملف الصحفي",
  "s_desc": "الوصف",
  "description": "<p>BUNKER LINE لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة. زوارق الإنزال تهاجم ساحلاً من أربعينيات القرن الماضي موجةً بعد موجة: فرق مشاة، وجنود لهب، ودبابات، وقاذفات، وطائرات كاميكازي، وزوارق انتحارية. يبني اللاعب مدافعه ويطوّرها في قلب المعركة، ويستدعي الغارات الجوية والقطار المدرّع، ويطوّر أسلحة تجريبية في المختبر السري، ويقود المعارك مع واحد من أربعة قادة عبر أربع مناطق.</p><p>ويضيف التحديث 1.0.8 طور الزومبي «المدّ الميت»، و«مصنع الاختراعات المجنونة» الذي يصنع فيه اللاعبون آلات مستوحاة من تصاميم تجريبية حقيقية من الحرب.</p>",
  "s_history": "القصة",
  "history": "<p>صمّم BUNKER LINE وطوّرها المهندس محمد سمير من بغداد، وحده. أُطلقت اللعبة عالمياً على Google Play في 27 تشرين الثاني (نوفمبر) 2026، بدعم من حملة إعلانية صغيرة بتمويل ذاتي. وخلال خمسة أيام دخلت قوائم «أفضل الألعاب المجانية الجديدة» في فئة الاستراتيجية على Google Play في عشر دول، منها خمس دول لم تُعرض فيها أي إعلانات للعبة، وحصلت على ثلاثة تحديثات، ثم جاء التحديث الكبير 1.0.8 في 1 كانون الأول. وانضم لاحقاً عضو ثانٍ إلى الفريق، ليتحوّل المشروع إلى MS Studio Games.</p>",
  "s_features": "المزايا",
  "features": [
    "دفاع بأكثر من طريقة للفوز: مدافع، وغارات جوية، وأسلاك شائكة، وحقول ألغام، وشحنات أعماق، وقصف بحري، وقطار مدرّع.",
    "طوّر أي مدفع في قلب المعركة.",
    "المختبر السري: ابحث في الأسلحة التجريبية وركّبها.",
    "أوامر القيادة: بطاقات تكتيك تغيّر المعركة كلها.",
    "أربعة قادة، BULLDOG وADA وDUKE وHAWK، لكل منهم قدرة خاصة.",
    "أربع مناطق، تنتهي كل منها بزعيم: الشاطئ، والميناء، والمحيط الهادئ، والقطب الشمالي.",
    "«الخط الأخير»: طور بلا نهاية من الفجر حتى العاصفة.",
    "جديد في 1.0.8: طور الزومبي «المدّ الميت» و«مصنع الاختراعات المجنونة».",
    "الحملة كاملة تعمل دون إنترنت، وبـ13 لغة.",
  ],
  "s_charts": "مواقع الترتيب",
  "charts_intro": "Google Play، قائمة «أفضل الألعاب المجانية الجديدة» – استراتيجية، حسب الدولة. المصدر: AppBrain، 1 كانون الأول 2026، بعد خمسة أيام من الإطلاق العالمي.",
  "charts_cols": ("المركز", "الدولة", ""),
  "charts": [("27", "إندونيسيا", ""), ("34", "الهند", ""), ("43", "إيران", "دون إعلانات"), ("45", "تركيا", ""), ("46", "البرتغال", "دون إعلانات"), ("46", "السعودية", ""), ("48", "النمسا", "دون إعلانات"), ("48", "التشيك", "دون إعلانات"), ("48", "الدنمارك", "دون إعلانات"), ("52", "الولايات المتحدة", "")],
  "charts_note": "قائمة «أفضل الألعاب المجانية الجديدة» ترتّب الألعاب المجانية التي صدرت حديثاً، وليست القائمة العامة لألعاب الاستراتيجية.",
  "s_numbers": "أرقام رئيسية",
  "numbers": [("+2,000", "تنزيل في أول ثلاثة أيام على Google Play", "Google Play Console، 26–28 تشرين الثاني 2026"), ("4.9 / 5", "متوسط تقييم اللاعبين", "Google Play Console، آخر 28 يوماً"), ("4", "تحديثات في الأسبوع الأول", "من 1.0.5 إلى 1.0.8"), ("13", "لغة", "داخل اللعبة")],
  "s_images": "الصور",
  "img_keyart": "الصورة الرئيسية للتحديث 1.0.8 (3840 × 2160)",
  "img_shots": "لقطات الشاشة (العربية)",
  "img_tide": "المدّ الميت (العربية)",
  "img_other": "لقطات الشاشة الإنجليزية موجودة في <a href=\"[[url:press/]]\">الصفحة الإنجليزية</a> وفي ملف ZIP.",
  "s_logo": "الشعار والأيقونة",
  "logo_dl": [("press/bunker-line-logo-transparent.png", "الشعار، PNG بخلفية شفافة"), ("press/bunker-line-app-icon-1024.png", "أيقونة اللعبة، 1024 بكسل"), ("press/bunker-line-1.0.8-key-art-3840x2160.jpg", "الصورة الرئيسية، 3840 × 2160")],
  "logo_note": "نرجو عدم تعديل الشعار أو تغيير ألوانه أو قصّه.",
  "s_cmdrs": "القادة",
  "cmdrs_note": "صور القادة الأربعة بخلفية شفافة (PNG) موجودة في ملف ZIP.",
  "s_about": "عن MS Studio Games",
  "about": "MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق، أسّسه المهندس محمد سمير. أطلق أولى ألعابه، BUNKER LINE: WW2 Tower Defense، عالمياً على Google Play في تشرين الثاني (نوفمبر) 2026، ويعمل حالياً على خمس ألعاب أخرى.",
  "copy": "انسخ النص", "copied": "تم النسخ",
  "s_team": "الفريق",
  "team": "<p><strong>محمد سمير</strong>، المؤسس: التصميم والتطوير. مهندس، الجامعة التكنولوجية، بغداد.<br>انضم عضو ثانٍ إلى الفريق في تشرين الثاني (نوفمبر) 2026.</p>",
  "s_contact": "التواصل",
  "contact": "<p>للصحافة والمقابلات والشراكات: <a href=\"mailto:[[email]]\">[[email]]</a></p>",
  "zip_label": "ZIP",
},
}

STUDIO = {
"en": {
  "title": "MS Studio Games", "lead": "An independent game studio from Baghdad, Iraq.",
  "desc": "MS Studio Games is an independent game studio in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game is BUNKER LINE.",
  "s_who": "Who we are",
  "who": "<p>MS Studio Games is an independent game studio based in Baghdad, Iraq. It began as one developer, engineer Mohammed Samir, and one game, BUNKER LINE. Today it is a team of two, with six games on its roadmap.</p>",
  "s_founder": "Founder",
  "founder_name": "Eng. Mohammed Samir", "founder_role": "Founder · Design and development",
  "founder_meta": ["30 · Baghdad, Iraq", "University of Technology, Baghdad"],
  "founder_text": "<p>Mohammed Samir is an engineer and a lifelong lover of games. He designed and developed BUNKER LINE on his own; five days after its global launch, the game was on Google Play’s Top New Free Strategy charts in ten countries. A second team member has since joined, and the project became MS Studio Games.</p><blockquote>“We are a studio now, and this is only the beginning. Soon we will be releasing six games.”</blockquote>",
  "founder_link": "Read the full story",
  "s_games": "Our games",
  "bl_badge": "Out now on Google Play",
  "bl_text": "A WW2 tower-defense strategy game where every battle can be won more than one way.",
  "soon_num": "5", "soon_text": "more games in development. Two are already in closed testing on Google Play.",
  "s_values": "How we work",
  "values": [("Ship fast, listen faster", "Four updates in the first week, each one shaped by what players did in the game."), ("Respect the player", "The campaign plays offline, ads are optional and pay a reward, and the odds of every crate are shown."), ("Made in Baghdad, for everyone", "13 languages from day one, and players on four continents.")],
  "s_contact": "Contact",
  "contact": "<p>Press, interviews and partnerships: <a href=\"mailto:[[email]]\">[[email]]</a>. Journalists will find everything else in the <a href=\"[[url:press/]]\">press kit</a>.</p>",
  "hero_alt": "The four BUNKER LINE commanders",
},
"ar": {
  "title": "MS Studio Games", "lead": "استوديو ألعاب مستقل من بغداد، العراق.",
  "desc": "MS Studio Games استوديو ألعاب مستقل في بغداد، العراق، أسّسه المهندس محمد سمير. أولى ألعابه BUNKER LINE.",
  "s_who": "من نحن",
  "who": "<p>MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق. بدأ بمطوّر واحد، المهندس محمد سمير، ولعبة واحدة، BUNKER LINE. واليوم هو فريق من شخصين يعمل على ست ألعاب.</p>",
  "s_founder": "المؤسس",
  "founder_name": "المهندس محمد سمير", "founder_role": "المؤسس · التصميم والتطوير",
  "founder_meta": ["30 عاماً · بغداد، العراق", "الجامعة التكنولوجية، بغداد"],
  "founder_text": "<p>محمد سمير مهندس وعاشق للألعاب طوال حياته. صمّم BUNKER LINE وطوّرها وحده، وبعد خمسة أيام من إطلاقها عالمياً كانت في قوائم «أفضل الألعاب المجانية الجديدة» – استراتيجية على Google Play في عشر دول. ثم انضم عضو ثانٍ إلى الفريق، وصار المشروع MS Studio Games.</p><blockquote>«صرنا استوديو، وهذه مجرد البداية. قريباً سننشر ست ألعاب.»</blockquote>",
  "founder_link": "اقرأ القصة كاملة",
  "s_games": "ألعابنا",
  "bl_badge": "متوفرة الآن على Google Play",
  "bl_text": "لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة.",
  "soon_num": "5", "soon_text": "ألعاب أخرى قيد التطوير، اثنتان منها في مرحلة الاختبار المغلق على Google Play.",
  "s_values": "كيف نعمل",
  "values": [("نُطلق بسرعة، ونسمع أسرع", "أربعة تحديثات في الأسبوع الأول، وكل واحد منها بُني على ما فعله اللاعبون داخل اللعبة."), ("نحترم اللاعب", "الحملة تعمل دون إنترنت، والإعلانات اختيارية وتمنح مكافأة، واحتمالات كل صندوق معروضة."), ("صُنعت في بغداد، للجميع", "13 لغة منذ اليوم الأول، ولاعبون في أربع قارات.")],
  "s_contact": "التواصل",
  "contact": "<p>للصحافة والمقابلات والشراكات: <a href=\"mailto:[[email]]\">[[email]]</a>. وسيجد الصحفيون كل ما يحتاجونه في <a href=\"[[url:ar/press/]]\">الملف الصحفي</a>.</p>",
  "hero_alt": "قادة BUNKER LINE الأربعة",
},
}
