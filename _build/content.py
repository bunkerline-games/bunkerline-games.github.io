# -*- coding: utf-8 -*-
"""All words on the site, English and Arabic.

Tokens inside bodies: [[url:path/]] -> relative link to a site page or file, [[play]] -> Google Play link,
[[email]] -> press e-mail, [[img:path]] -> relative link to assets/img/path.
Facts and their sources (checked 2026-12-01):
- AppBrain, Google Play Top New Free / Strategy, 1 Dec 2026: US 52, ID 27, IN 34, IR 43, TR 45, PT 46, SA 46, AT 48, CZ 48, DK 48.
- Play Console device acquisitions: 26 Nov 4, 27 Nov 616, 28 Nov 1,383 (the last day the console had on 1 Dec).
- Play Console average rating, last 28 days: 4.91.
- Global launch (the campaign) 27 Nov 2026; 1.0.5 27 Nov, 1.0.6 28 Nov, 1.0.7 29 Nov, 1.0.8 submitted and live 1 Dec.
Evening of 1 December 2026, AppsXray (appsxray.com/app/com.bunkerline.game and the dated chart pages):
- Trending, Strategy: IQ 1 (10 on 30 Nov), LY 1 new, YE 1 new, CO 2, CA 3, EG 3, EC 3, PE 3, AR 4, GB 5, TH 5, UZ 5, MX 6, DZ 6,
  US 7 (33 on 30 Nov), KZ 7, PK 11, ID 13, VN 16, MA 19, PH 20, IN 29, TR 36. Top ten = 16 countries of 23.
- Trending, all games: YE 14, LY 28, EG 52, IQ 67, CA 72, TH 100, PK 110, GB 119, PE 122, EC 128, AR 132, UZ 142, CO 163, DZ 179.
- Top Free, Strategy: EC 54, LY 98, PE 109, AR 112, IQ 131, YE 136, CO 139, CA 175, GB 190, EG 192.
- Top New Free, Strategy: MX 10, GB 13, CA 15, ID 15, PK 18, VN 18, IN 26, US 29, PH 30, TR 38; most other countries show one shared list.
- Google Ads installs 27 Nov - 1 Dec: 8,181. Play Console rating, last 28 days: 4.909. Play badge 5K+.
- Play event "1.0.8 Major update": 3 - 22 December 2026.
4 December 2026 (the New Zealand news; the same facts as msstudiogames.com):
- Trending, Strategy, 3 Dec: NZ 1 (not on the chart on 2 Dec), SG 2, GE 3. Top Free, Strategy, NZ, 3 Dec: 36.
- Best Trending, Strategy position of each country, 28 Nov - 3 Dec (AppsXray, all 143 countries read on 4 Dec; 25 in the top ten):
  NZ 1, SG 2, CO 2, CA 3, GE 3, PE 3, EC 3, KZ 4, AR 4, GB 5, TH 5, UZ 5, MX 6, ES 7, TR 7, US 7, CL 8, AZ 9;
  Arab countries (always a note under the others, the owner's rule): IQ 1, LY 1, YE 1, EG 3, LB 6, DZ 6, JO 7.
- Installs: Google Play Console device acquisitions 26 Nov - 1 Dec = 11,730 ("11,700+ in the first six days"); about seven in
  ten came through our Google Ads campaign, so the words say most of them came from it. NZ and SG are campaign countries.
- Rating: 4.7, the public Google Play store page, 3 Dec. Updates: 1.0.5 27 Nov ... 1.0.9 2 Dec (five in the first week).
"""

ARTICLE_ORDER = ["number-one-in-new-zealand", "number-one-trending","update-1-0-8-dead-tide", "the-developer", "charts-five-days", "first-week-updates", "whats-next"]

ARTICLES = {
# ---------------------------------------------------------------------------------------------------------------
"number-one-in-new-zealand": {
  "date": "2026-12-04", "time": "10:00",
  "hero": {"en": ("hero-nz-en", (960, 1920)), "ar": ("hero-nz-ar", (960, 1920))},
  "og": {"en": "og/og-nz-en.jpg", "ar": "og/og-nz-ar.jpg"},
  "en": {
    "kicker": "On the charts",
    "title": "One week after launch, BUNKER LINE is number one on Google Play’s Trending Strategy chart in New Zealand",
    "short": "BUNKER LINE is #1 on Google Play’s Trending Strategy chart in New Zealand",
    "dek": "The WW2 strategy game from Baghdad entered New Zealand’s chart straight at the top on 3 December, and in its first week it reached the top ten in 25 countries, among them Singapore, Canada, the United Kingdom and the United States.",
    "hero_alt": "BUNKER LINE’s commanders behind a golden number one, with the flag of New Zealand: #1 trending strategy game",
    "body": """
<p class="dateline"><strong>BAGHDAD, IRAQ — 4 December 2026.</strong> One week after its global launch, BUNKER LINE is <strong>number one on Google Play’s Trending chart for strategy games in New Zealand</strong>. The World War II tower-defense game, designed and developed by Iraqi engineer Mohammed Samir, entered New Zealand’s chart on 3 December straight at the top, ahead of games such as Whiteout Survival. The same day it was second in Singapore and third in Georgia, according to AppsXray, a service that reads Google Play’s charts every day.</p>
<div class="podium">
<div>[[flag:nz]]<b dir="ltr">#1</b><span>New Zealand</span><small>New on the chart, 3 December</small></div>
<div>[[flag:sg]]<b dir="ltr">#2</b><span>Singapore</span><small>3 December</small></div>
<div>[[flag:ge]]<b dir="ltr">#3</b><span>Georgia</span><small>3 December</small></div>
</div>
<p>In its first week on Google Play, from 28 November to 3 December, the game reached the <strong>top ten of the same chart in 25 countries</strong>. Besides New Zealand, Singapore and Georgia, these are its best positions outside the Arab world:</p>
<ul class="board">
<li>[[flag:co]]<span>Colombia</span><b>#2</b></li><li>[[flag:ca]]<span>Canada</span><b>#3</b></li><li>[[flag:pe]]<span>Peru</span><b>#3</b></li>
<li>[[flag:ec]]<span>Ecuador</span><b>#3</b></li><li>[[flag:kz]]<span>Kazakhstan</span><b>#4</b></li><li>[[flag:ar]]<span>Argentina</span><b>#4</b></li>
<li>[[flag:gb]]<span>United Kingdom</span><b>#5</b></li><li>[[flag:th]]<span>Thailand</span><b>#5</b></li><li>[[flag:uz]]<span>Uzbekistan</span><b>#5</b></li>
<li>[[flag:mx]]<span>Mexico</span><b>#6</b></li><li>[[flag:es]]<span>Spain</span><b>#7</b></li><li>[[flag:tr]]<span>Türkiye</span><b>#7</b></li>
<li>[[flag:us]]<span>United States</span><b>#7</b></li><li>[[flag:cl]]<span>Chile</span><b>#8</b></li><li>[[flag:az]]<span>Azerbaijan</span><b>#9</b></li>
</ul>
<p class="note">In the Arab world, BUNKER LINE was first in Iraq, Libya and Yemen on 1 December, third in Egypt, sixth in Lebanon and Algeria, and seventh in Jordan. <a href="[[url:news/number-one-trending/]]">Read that news</a>.</p>
<p class="note">Google Play’s Trending chart highlights, country by country, the games whose installs are growing quickly. It is not the chart of the most-downloaded games. Positions: each country’s best position on Google Play Trending, Strategy, from 28 November to 3 December 2026, as read by AppsXray.</p>

<h2>On the Top Free chart too</h2>
<p>In New Zealand, BUNKER LINE also stood at #36 on Google Play’s main <strong>Top Free</strong> chart for strategy games on 3 December, the chart that ranks new and established games together.</p>

<h2>How the players arrive</h2>
<p>The studio is open about where its players come from. A small, self-funded Google Ads campaign runs in some of these countries, New Zealand and Singapore among them, and most of the more than 11,700 installs of the first six days came through it, according to Google Play Console (26 November to 1 December). The chart positions show how quickly the game is growing there. What players think after they play is in their rating: 4.7 out of 5 on Google Play.</p>

<h2>Five updates in the first week</h2>
<p>The game has received five updates since its launch. The latest, <strong>1.0.9</strong> on 2 December, brings the first <strong>BUNKER PASS</strong>: Season 1, TIDE HUNTERS, with 30 levels of rewards over 30 days, two exclusive weapons and KRAKEN, a new commander found only in the pass. <a href="[[url:news/update-1-0-8-dead-tide/]]">DEAD TIDE, the zombie survival mode of update 1.0.8</a>, now opens after the fifth battle of the campaign, and its week has seven different nights.</p>
<p>Next comes MY BASE, the player’s own island behind the front line, built from the iron of every battle. It is in development for the next big update, and the studio has shared <a href="https://msstudiogames.com/news/first-look-my-base/" rel="noopener">a first look</a>.</p>

<h2>Made in Baghdad</h2>
<p>Mohammed Samir, 30, is an engineer and a graduate of the University of Technology in Baghdad. He built BUNKER LINE on his own. A second team member has since joined, and the project has become MS Studio Games, an independent studio that plans to release six games. <a href="[[url:news/the-developer/]]">Read his story</a>.</p>

<h2>Availability</h2>
<p>BUNKER LINE: WW2 Tower Defense is free to play on <a href="[[play]]">Google Play</a> in 13 languages, with optional in-app purchases. The full campaign can be played offline.</p>

<div class="boiler"><h3>About MS Studio Games</h3>
<p>MS Studio Games is an independent game studio based in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game, BUNKER LINE: WW2 Tower Defense, launched worldwide on Google Play in November 2026. The studio is working on five more games.</p>
<p><strong>Media contact:</strong> Mohammed Samir, founder — <a href="mailto:[[email]]">[[email]]</a><br><strong>Press kit:</strong> <a href="[[url:press/]]">fact sheet, key art, screenshots and logos</a></p></div>

<h3>Sources</h3>
<ul class="sources">
<li>Chart positions: Google Play charts, read by AppsXray. Trending, Strategy, 3 December 2026: <a href="https://appsxray.com/charts?country=NZ&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">New Zealand</a>, <a href="https://appsxray.com/charts?country=SG&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">Singapore</a>, <a href="https://appsxray.com/charts?country=GE&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">Georgia</a>. Best positions: the daily Trending, Strategy chart of each country from 28 November to 3 December 2026 (143 countries read). Top Free, Strategy: New Zealand, 3 December 2026.</li>
<li>Installs: Google Play Console, device acquisitions, 26 November – 1 December 2026.</li>
<li>Player rating: the public Google Play store page, 3 December 2026.</li>
<li>Flag icons: Twemoji, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>.</li>
</ul>
""",
  },
  "ar": {
    "kicker": "على القوائم",
    "title": "بعد أسبوع من إطلاقها: BUNKER LINE الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا",
    "short": "BUNKER LINE الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا",
    "dek": "دخلت لعبة الاستراتيجية القادمة من بغداد قائمة نيوزيلندا مباشرة في القمة يوم 3 كانون الأول، وبلغت في أسبوعها الأول العشرة الأوائل في 25 دولة، منها سنغافورة وكندا والمملكة المتحدة والولايات المتحدة.",
    "hero_alt": "قادة BUNKER LINE خلف الرقم واحد الذهبي، ومعه علم نيوزيلندا: الأولى بين ألعاب الاستراتيجية الرائجة",
    "body": """
<p class="dateline"><strong>بغداد، العراق — 4 كانون الأول (ديسمبر) 2026.</strong> بعد أسبوع من إطلاقها العالمي، تحتل لعبة BUNKER LINE <strong>المركز الأول في قائمة «الرائجة» (Trending) لألعاب الاستراتيجية على Google Play في نيوزيلندا</strong>. دخلت اللعبة، المستوحاة من أجواء الحرب العالمية الثانية والتي صمّمها وطوّرها المهندس العراقي محمد سمير، قائمة نيوزيلندا يوم 3 كانون الأول مباشرة في القمة، متقدّمة على ألعاب مثل Whiteout Survival. وفي اليوم نفسه كانت الثانية في سنغافورة والثالثة في جورجيا، بحسب AppsXray، المنصة التي تقرأ قوائم Google Play يومياً.</p>
<div class="podium">
<div>[[flag:nz]]<b dir="ltr">#1</b><span>نيوزيلندا</span><small>دخول جديد، 3 كانون الأول</small></div>
<div>[[flag:sg]]<b dir="ltr">#2</b><span>سنغافورة</span><small>3 كانون الأول</small></div>
<div>[[flag:ge]]<b dir="ltr">#3</b><span>جورجيا</span><small>3 كانون الأول</small></div>
</div>
<p>وفي أسبوعها الأول على Google Play، من 28 تشرين الثاني إلى 3 كانون الأول، دخلت اللعبة <strong>العشرة الأوائل على القائمة نفسها في 25 دولة</strong>. وإلى جانب نيوزيلندا وسنغافورة وجورجيا، هذه أعلى مراكزها خارج العالم العربي:</p>
<ul class="board">
<li>[[flag:co]]<span>كولومبيا</span><b dir="ltr">#2</b></li><li>[[flag:ca]]<span>كندا</span><b dir="ltr">#3</b></li><li>[[flag:pe]]<span>بيرو</span><b dir="ltr">#3</b></li>
<li>[[flag:ec]]<span>الإكوادور</span><b dir="ltr">#3</b></li><li>[[flag:kz]]<span>كازاخستان</span><b dir="ltr">#4</b></li><li>[[flag:ar]]<span>الأرجنتين</span><b dir="ltr">#4</b></li>
<li>[[flag:gb]]<span>المملكة المتحدة</span><b dir="ltr">#5</b></li><li>[[flag:th]]<span>تايلاند</span><b dir="ltr">#5</b></li><li>[[flag:uz]]<span>أوزبكستان</span><b dir="ltr">#5</b></li>
<li>[[flag:mx]]<span>المكسيك</span><b dir="ltr">#6</b></li><li>[[flag:es]]<span>إسبانيا</span><b dir="ltr">#7</b></li><li>[[flag:tr]]<span>تركيا</span><b dir="ltr">#7</b></li>
<li>[[flag:us]]<span>الولايات المتحدة</span><b dir="ltr">#7</b></li><li>[[flag:cl]]<span>تشيلي</span><b dir="ltr">#8</b></li><li>[[flag:az]]<span>أذربيجان</span><b dir="ltr">#9</b></li>
</ul>
<p class="note">وفي العالم العربي كانت BUNKER LINE الأولى في العراق وليبيا واليمن يوم 1 كانون الأول، والثالثة في مصر، والسادسة في لبنان والجزائر، والسابعة في الأردن. <a href="[[url:ar/news/number-one-trending/]]">اقرأ ذلك الخبر</a>.</p>
<p class="note">قائمة «الرائجة» على Google Play تُبرز، في كل دولة على حدة، الألعاب التي تنمو تثبيتاتها بسرعة، وليست قائمة الألعاب الأكثر تنزيلاً. المراكز: أعلى مركز لكل دولة في قائمة «الرائجة» – استراتيجية على Google Play، من 28 تشرين الثاني إلى 3 كانون الأول 2026، كما قرأتها AppsXray.</p>

<h2>وعلى قائمة أفضل الألعاب المجانية أيضاً</h2>
<p>في نيوزيلندا جاءت BUNKER LINE أيضاً في المركز 36 بقائمة <strong>«أفضل الألعاب المجانية»</strong> الرئيسية لألعاب الاستراتيجية يوم 3 كانون الأول، وهي القائمة التي ترتّب الألعاب الجديدة والقديمة معاً.</p>

<h2>كيف يصل اللاعبون</h2>
<p>يتحدث الاستوديو بشفافية عن مصدر لاعبيه: حملة إعلانية صغيرة على Google Ads بتمويل ذاتي تعمل في بعض هذه الدول، ومنها نيوزيلندا وسنغافورة، وجاء عبرها أغلب التثبيتات التي تجاوزت 11,700 في أول ستة أيام، بحسب Google Play Console (من 26 تشرين الثاني إلى 1 كانون الأول). المراكز تُظهر سرعة نمو اللعبة هناك، أما رأي اللاعبين بعد أن يلعبوا فيظهر في تقييمهم: 4.7 من 5 على Google Play.</p>

<h2>خمسة تحديثات في الأسبوع الأول</h2>
<p>حصلت اللعبة على خمسة تحديثات منذ إطلاقها. آخرها <strong>1.0.9</strong> في 2 كانون الأول، وجاء بأول <strong>«باتل باس BUNKER»</strong>: الموسم الأول، «صيادو المدّ»، فيه 30 مستوى من الجوائز على مدى 30 يوماً، ومعه سلاحان حصريان والقائد KRAKEN، قائد جديد لا تجده إلا في الباتل باس. وصار <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">طور الزومبي «المدّ الميت» من التحديث 1.0.8</a> يُفتح بعد المعركة الخامسة من الحملة، وفي أسبوعه سبع ليالٍ مختلفة.</p>
<p>والقادم «قاعدتي»: جزيرة اللاعب الخاصة خلف خط الجبهة، تُبنى من حديد كل معركة. وهي قيد التطوير للتحديث الكبير القادم، وقد نشر الاستوديو <a href="https://msstudiogames.com/ar/news/first-look-my-base/" rel="noopener">نظرة أولى عليها</a>.</p>

<h2>صُنعت في بغداد</h2>
<p>محمد سمير مهندس يبلغ من العمر 30 عاماً، تخرّج في الجامعة التكنولوجية ببغداد، وطوّر BUNKER LINE وحده. ثم انضم إليه عضو ثانٍ في الفريق، ليتحوّل المشروع إلى MS Studio Games، وهو استوديو مستقل يخطط لإصدار ست ألعاب. <a href="[[url:ar/news/the-developer/]]">اقرأ قصته</a>.</p>

<h2>التوفّر</h2>
<p>لعبة BUNKER LINE: WW2 Tower Defense مجانية على <a href="[[play]]">Google Play</a> بـ13 لغة، وفيها مشتريات اختيارية داخل اللعبة. ويمكن لعب الحملة كاملة دون اتصال بالإنترنت.</p>

<div class="boiler"><h3>عن MS Studio Games</h3>
<p>MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق، أسّسه المهندس محمد سمير. أطلق أولى ألعابه، BUNKER LINE: WW2 Tower Defense، عالمياً على Google Play في تشرين الثاني (نوفمبر) 2026، ويعمل حالياً على خمس ألعاب أخرى.</p>
<p><strong>للتواصل الإعلامي:</strong> محمد سمير، المؤسس — <a href="mailto:[[email]]">[[email]]</a><br><strong>الملف الصحفي:</strong> <a href="[[url:ar/press/]]">البطاقة التعريفية والصور والشعارات</a></p></div>

<h3>المصادر</h3>
<ul class="sources">
<li>مواقع الترتيب: قوائم Google Play كما قرأتها AppsXray. قائمة «الرائجة» – استراتيجية، 3 كانون الأول 2026: <a href="https://appsxray.com/charts?country=NZ&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">نيوزيلندا</a>، <a href="https://appsxray.com/charts?country=SG&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">سنغافورة</a>، <a href="https://appsxray.com/charts?country=GE&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-03" rel="noopener">جورجيا</a>. أعلى المراكز: القائمة اليومية «الرائجة» – استراتيجية لكل دولة من 28 تشرين الثاني إلى 3 كانون الأول 2026 (143 دولة). أفضل الألعاب المجانية – استراتيجية: نيوزيلندا، 3 كانون الأول 2026.</li>
<li>التثبيتات: Google Play Console، تثبيتات الأجهزة، من 26 تشرين الثاني إلى 1 كانون الأول 2026.</li>
<li>تقييم اللاعبين: صفحة اللعبة العامة على Google Play، 3 كانون الأول 2026.</li>
<li>أيقونات الأعلام: Twemoji، رخصة <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>.</li>
</ul>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"number-one-trending": {
  "date": "2026-12-01", "time": "20:30", "modified": "2026-12-04T10:00:00+03:00",
  "hero": {"en": ("hero-number-one-en", (960, 1920)), "ar": ("hero-number-one-ar", (960, 1920))},
  "og": {"en": "og/og-number-one-en.jpg", "ar": "og/og-number-one-ar.jpg"},
  "card": {"en": "hero-number-one-en-card-960", "ar": "hero-number-one-ar-card-960"},
  "en": {
    "kicker": "On the charts",
    "title": "Number one at home: BUNKER LINE tops Google Play’s Trending Strategy chart in Iraq, Libya and Yemen",
    "short": "BUNKER LINE is #1 on Google Play’s Trending Strategy chart in Iraq, Libya and Yemen",
    "dek": "Five days after its global launch, the strategy game made by one engineer in Baghdad leads the chart in its home country and is in the top ten in 16 countries, including Canada, the United Kingdom and the United States.",
    "hero_alt": "BUNKER LINE’s commanders celebrate behind a golden number one: #1 trending strategy game in Iraq, Libya and Yemen",
    "body": """
<p class="note update"><strong>Update, 4 December 2026:</strong> on 3 December BUNKER LINE also took first place on this chart in New Zealand, and in its first week it reached the top ten in 25 countries. <a href="[[url:news/number-one-in-new-zealand/]]">Read the news</a>.</p>
<p class="dateline"><strong>BAGHDAD, IRAQ — 1 December 2026.</strong> Five days after its global launch, BUNKER LINE is <strong>number one on Google Play’s Trending chart for strategy games in Iraq</strong>, the country where it was made. The World War II tower-defense game, designed and developed by Iraqi engineer Mohammed Samir, also leads the chart in <strong>Libya</strong> and <strong>Yemen</strong>, according to AppsXray, a service that reads Google Play’s charts every day.</p>
<div class="podium">
<div>[[flag:iq]]<b dir="ltr">#1</b><span>Iraq</span><small>From #10 in one day</small></div>
<div>[[flag:ly]]<b dir="ltr">#1</b><span>Libya</span><small>New on the chart</small></div>
<div>[[flag:ye]]<b dir="ltr">#1</b><span>Yemen</span><small>New on the chart</small></div>
</div>
<p>In Iraq, the game entered the chart at #10 on 30 November and was first a day later. On the same chart it now stands in the <strong>top ten in 16 countries</strong>, among them Canada, the United Kingdom and the United States, where it climbed from #33 to #7 in a single day.</p>
<ul class="board">
<li>[[flag:co]]<span>Colombia</span><b>#2</b></li><li>[[flag:ca]]<span>Canada</span><b>#3</b></li><li>[[flag:eg]]<span>Egypt</span><b>#3</b></li>
<li>[[flag:ec]]<span>Ecuador</span><b>#3</b></li><li>[[flag:pe]]<span>Peru</span><b>#3</b></li><li>[[flag:ar]]<span>Argentina</span><b>#4</b></li>
<li>[[flag:gb]]<span>United Kingdom</span><b>#5</b></li><li>[[flag:th]]<span>Thailand</span><b>#5</b></li><li>[[flag:uz]]<span>Uzbekistan</span><b>#5</b></li>
<li>[[flag:mx]]<span>Mexico</span><b>#6</b></li><li>[[flag:dz]]<span>Algeria</span><b>#6</b></li><li>[[flag:us]]<span>United States</span><b>#7</b></li>
<li>[[flag:kz]]<span>Kazakhstan</span><b>#7</b></li><li class="lo">[[flag:pk]]<span>Pakistan</span><b>#11</b></li><li class="lo">[[flag:id]]<span>Indonesia</span><b>#13</b></li>
<li class="lo">[[flag:vn]]<span>Vietnam</span><b>#16</b></li><li class="lo">[[flag:ma]]<span>Morocco</span><b>#19</b></li><li class="lo">[[flag:ph]]<span>Philippines</span><b>#20</b></li>
<li class="lo">[[flag:in]]<span>India</span><b>#29</b></li><li class="lo">[[flag:tr]]<span>Turkey</span><b>#36</b></li>
</ul>
<p class="note">Google Play’s Trending chart highlights, country by country, the games whose installs are growing quickly. It is not the chart of the most-downloaded games. Positions: Google Play Trending, Strategy, 1 December 2026, as read by AppsXray.</p>

<h2>Beyond the strategy category</h2>
<p>On the Trending chart for <strong>all games</strong>, BUNKER LINE stands at #14 in Yemen and #28 in Libya, and it appears in 14 countries, including Canada (#72) and the United Kingdom (#119).</p>
<p>It has also entered Google Play’s main <strong>Top Free</strong> chart for strategy games, which ranks new and established games together, in ten countries: Ecuador (#54), Libya (#98), Peru (#109), Argentina (#112), Iraq (#131), Yemen (#136), Colombia (#139), Canada (#175), the United Kingdom (#190) and Egypt (#192). On the <strong>Top New Free</strong> strategy chart it has climbed to #10 in Mexico, #13 in the United Kingdom, #15 in Canada and Indonesia, #26 in India and #29 in the United States.</p>

<h2>How the first players arrived</h2>
<p>The studio is open about where its first players came from: a small, self-funded Google Ads campaign, which brought more than 8,100 installs in the first five days, according to Google Ads (27 November to 1 December). The countries on the Trending chart are among those where the campaign runs. What no campaign can buy is what players say after they play: their average rating is 4.9 out of 5, according to Google Play Console.</p>

<h2>A big update on the same day</h2>
<p>The news arrived on the day of the game’s largest update so far. Update 1.0.8 is <strong>out now for every player</strong>. It adds <a href="[[url:news/update-1-0-8-dead-tide/]]">DEAD TIDE, a zombie survival mode, and the Mad Inventions Workshop</a>, where players build machines inspired by real experimental designs of the Second World War. The launch event runs on Google Play from 3 to 22 December.</p>

<h2>Made in Baghdad</h2>
<p>Mohammed Samir, 30, is an engineer and a graduate of the University of Technology in Baghdad. He built BUNKER LINE on his own. A second team member has since joined, and the project has become MS Studio Games, an independent studio that plans to release six games. <a href="[[url:news/the-developer/]]">Read his story</a>.</p>
<blockquote>“I have loved games all my life, and I wanted to show that a game made in Baghdad can stand on the same charts as games made anywhere in the world.”<cite>Mohammed Samir, founder, MS Studio Games</cite></blockquote>

<h2>Availability</h2>
<p>BUNKER LINE: WW2 Tower Defense is free to play on <a href="[[play]]">Google Play</a> in 13 languages, with optional in-app purchases. The full campaign can be played offline.</p>

<div class="boiler"><h3>About MS Studio Games</h3>
<p>MS Studio Games is an independent game studio based in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game, BUNKER LINE: WW2 Tower Defense, launched worldwide on Google Play in November 2026. The studio is working on five more games.</p>
<p><strong>Media contact:</strong> Mohammed Samir, founder — <a href="mailto:[[email]]">[[email]]</a><br><strong>Press kit:</strong> <a href="[[url:press/]]">fact sheet, key art, screenshots and logos</a></p></div>

<h3>Sources</h3>
<ul class="sources">
<li>Chart positions: Google Play charts of 1 December 2026, read by AppsXray. Trending, Strategy: <a href="https://appsxray.com/charts?country=IQ&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">Iraq</a>, <a href="https://appsxray.com/charts?country=LY&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">Libya</a>, <a href="https://appsxray.com/charts?country=YE&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">Yemen</a>, <a href="https://appsxray.com/charts?country=CA&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">Canada</a>, <a href="https://appsxray.com/charts?country=GB&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">United Kingdom</a>, <a href="https://appsxray.com/charts?chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">United States</a>.</li>
<li>Installs: Google Ads, app campaign installs, 27 November – 1 December 2026. Chart services show Google Play’s public install counter, which is updated later.</li>
<li>Player rating: Google Play Console, average rating over the last 28 days, as of 1 December 2026.</li>
<li>Flag icons: Twemoji, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>.</li>
</ul>
""",
  },
  "ar": {
    "kicker": "على القوائم",
    "title": "الأولى في بلدها: BUNKER LINE تتصدّر ألعاب الاستراتيجية الرائجة على Google Play في العراق وليبيا واليمن",
    "short": "BUNKER LINE الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في العراق وليبيا واليمن",
    "dek": "بعد خمسة أيام من إطلاقها العالمي، تتصدّر اللعبة التي طوّرها مهندس واحد في بغداد القائمة في بلدها، وهي ضمن العشرة الأوائل في 16 دولة، منها كندا والمملكة المتحدة والولايات المتحدة.",
    "hero_alt": "قادة BUNKER LINE يحتفلون خلف الرقم واحد الذهبي: الأولى بين ألعاب الاستراتيجية الرائجة في العراق وليبيا واليمن",
    "body": """
<p class="note update"><strong>تحديث، 4 كانون الأول 2026:</strong> في 3 كانون الأول تصدّرت BUNKER LINE القائمة نفسها في نيوزيلندا أيضاً، ودخلت في أسبوعها الأول العشرة الأوائل في 25 دولة. <a href="[[url:ar/news/number-one-in-new-zealand/]]">اقرأ الخبر</a>.</p>
<p class="dateline"><strong>بغداد، العراق — 1 كانون الأول (ديسمبر) 2026.</strong> بعد خمسة أيام من إطلاقها العالمي، تحتل لعبة BUNKER LINE <strong>المركز الأول في قائمة «الرائجة» (Trending) لألعاب الاستراتيجية على Google Play في العراق</strong>، البلد الذي صُنعت فيه. وتتصدّر اللعبة، المستوحاة من أجواء الحرب العالمية الثانية والتي صمّمها وطوّرها المهندس العراقي محمد سمير، القائمة نفسها في <strong>ليبيا</strong> و<strong>اليمن</strong> أيضاً، بحسب AppsXray، المنصة التي تقرأ قوائم Google Play يومياً.</p>
<div class="podium">
<div>[[flag:iq]]<b dir="ltr">#1</b><span>العراق</span><small>من المركز 10 في يوم واحد</small></div>
<div>[[flag:ly]]<b dir="ltr">#1</b><span>ليبيا</span><small>دخول جديد إلى القائمة</small></div>
<div>[[flag:ye]]<b dir="ltr">#1</b><span>اليمن</span><small>دخول جديد إلى القائمة</small></div>
</div>
<p>في العراق دخلت اللعبة القائمة في المركز 10 يوم 30 تشرين الثاني، وصارت الأولى بعد يوم واحد. وهي اليوم <strong>ضمن العشرة الأوائل في 16 دولة</strong> على القائمة نفسها، منها كندا والمملكة المتحدة والولايات المتحدة، التي صعدت فيها من المركز 33 إلى المركز 7 في يوم واحد.</p>
<ul class="board">
<li>[[flag:co]]<span>كولومبيا</span><b dir="ltr">#2</b></li><li>[[flag:ca]]<span>كندا</span><b dir="ltr">#3</b></li><li>[[flag:eg]]<span>مصر</span><b dir="ltr">#3</b></li>
<li>[[flag:ec]]<span>الإكوادور</span><b dir="ltr">#3</b></li><li>[[flag:pe]]<span>بيرو</span><b dir="ltr">#3</b></li><li>[[flag:ar]]<span>الأرجنتين</span><b dir="ltr">#4</b></li>
<li>[[flag:gb]]<span>المملكة المتحدة</span><b dir="ltr">#5</b></li><li>[[flag:th]]<span>تايلاند</span><b dir="ltr">#5</b></li><li>[[flag:uz]]<span>أوزبكستان</span><b dir="ltr">#5</b></li>
<li>[[flag:mx]]<span>المكسيك</span><b dir="ltr">#6</b></li><li>[[flag:dz]]<span>الجزائر</span><b dir="ltr">#6</b></li><li>[[flag:us]]<span>الولايات المتحدة</span><b dir="ltr">#7</b></li>
<li>[[flag:kz]]<span>كازاخستان</span><b dir="ltr">#7</b></li><li class="lo">[[flag:pk]]<span>باكستان</span><b dir="ltr">#11</b></li><li class="lo">[[flag:id]]<span>إندونيسيا</span><b dir="ltr">#13</b></li>
<li class="lo">[[flag:vn]]<span>فيتنام</span><b dir="ltr">#16</b></li><li class="lo">[[flag:ma]]<span>المغرب</span><b dir="ltr">#19</b></li><li class="lo">[[flag:ph]]<span>الفلبين</span><b dir="ltr">#20</b></li>
<li class="lo">[[flag:in]]<span>الهند</span><b dir="ltr">#29</b></li><li class="lo">[[flag:tr]]<span>تركيا</span><b dir="ltr">#36</b></li>
</ul>
<p class="note">قائمة «الرائجة» على Google Play تُبرز، في كل دولة على حدة، الألعاب التي تنمو تثبيتاتها بسرعة، وليست قائمة الألعاب الأكثر تنزيلاً. المصدر: قائمة «الرائجة» – استراتيجية على Google Play، 1 كانون الأول 2026، كما قرأتها AppsXray.</p>

<h2>خارج فئة الاستراتيجية أيضاً</h2>
<p>على قائمة «الرائجة» التي تضم <strong>كل الألعاب</strong>، جاءت BUNKER LINE في المركز 14 في اليمن و28 في ليبيا، وظهرت في 14 دولة، منها كندا (72) والمملكة المتحدة (119).</p>
<p>ودخلت أيضاً قائمة <strong>«أفضل الألعاب المجانية»</strong> الرئيسية في فئة الاستراتيجية، التي ترتّب الألعاب الجديدة والقديمة معاً، في عشر دول: الإكوادور (54)، وليبيا (98)، وبيرو (109)، والأرجنتين (112)، والعراق (131)، واليمن (136)، وكولومبيا (139)، وكندا (175)، والمملكة المتحدة (190)، ومصر (192). أما في قائمة <strong>«أفضل الألعاب المجانية الجديدة»</strong> فصعدت إلى المركز 10 في المكسيك، و13 في المملكة المتحدة، و15 في كندا وإندونيسيا، و26 في الهند، و29 في الولايات المتحدة.</p>

<h2>كيف وصل اللاعبون الأوائل</h2>
<p>يتحدث الاستوديو بشفافية عن مصدر لاعبيه الأوائل: حملة إعلانية صغيرة على Google Ads بتمويل ذاتي، جلبت أكثر من 8,100 تثبيت خلال أول خمسة أيام، بحسب Google Ads (من 27 تشرين الثاني إلى 1 كانون الأول). والدول الموجودة على قائمة «الرائجة» من بين الدول التي تعمل فيها الحملة. أما ما لا تشتريه أي حملة فهو رأي اللاعبين بعد أن يلعبوا: متوسط تقييمهم 4.9 من 5، بحسب Google Play Console.</p>

<h2>وتحديث كبير في اليوم نفسه</h2>
<p>جاء الخبر في يوم أكبر تحديث للعبة حتى الآن. التحديث 1.0.8 <strong>متوفر الآن لكل اللاعبين</strong>، ويضيف <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">طور الزومبي «المدّ الميت» و«مصنع الاختراعات المجنونة»</a> الذي يصنع فيه اللاعبون آلات مستوحاة من تصاميم تجريبية حقيقية من الحرب العالمية الثانية. ويستمر حدث الإطلاق على Google Play من 3 إلى 22 كانون الأول.</p>

<h2>صُنعت في بغداد</h2>
<p>محمد سمير مهندس يبلغ من العمر 30 عاماً، تخرّج في الجامعة التكنولوجية ببغداد، وطوّر BUNKER LINE وحده. ثم انضم إليه عضو ثانٍ في الفريق، ليتحوّل المشروع إلى MS Studio Games، وهو استوديو مستقل يخطط لإصدار ست ألعاب. <a href="[[url:ar/news/the-developer/]]">اقرأ قصته</a>.</p>
<blockquote>«أحب الألعاب طوال حياتي، وأردت أن أُثبت أن لعبة صُنعت في بغداد تستطيع أن تقف في القوائم نفسها مع ألعاب صُنعت في أي مكان في العالم.»<cite>محمد سمير، مؤسس MS Studio Games</cite></blockquote>

<h2>التوفّر</h2>
<p>لعبة BUNKER LINE: WW2 Tower Defense مجانية على <a href="[[play]]">Google Play</a> بـ13 لغة، وفيها مشتريات اختيارية داخل اللعبة. ويمكن لعب الحملة كاملة دون اتصال بالإنترنت.</p>

<div class="boiler"><h3>عن MS Studio Games</h3>
<p>MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق، أسّسه المهندس محمد سمير. أطلق أولى ألعابه، BUNKER LINE: WW2 Tower Defense، عالمياً على Google Play في تشرين الثاني (نوفمبر) 2026، ويعمل حالياً على خمس ألعاب أخرى.</p>
<p><strong>للتواصل الإعلامي:</strong> محمد سمير، المؤسس — <a href="mailto:[[email]]">[[email]]</a><br><strong>الملف الصحفي:</strong> <a href="[[url:ar/press/]]">البطاقة التعريفية والصور والشعارات</a></p></div>

<h3>المصادر</h3>
<ul class="sources">
<li>مواقع الترتيب: قوائم Google Play ليوم 1 كانون الأول 2026، كما قرأتها AppsXray. قائمة «الرائجة» – استراتيجية: <a href="https://appsxray.com/charts?country=IQ&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">العراق</a>، <a href="https://appsxray.com/charts?country=LY&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">ليبيا</a>، <a href="https://appsxray.com/charts?country=YE&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">اليمن</a>، <a href="https://appsxray.com/charts?country=CA&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">كندا</a>، <a href="https://appsxray.com/charts?country=GB&amp;chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">المملكة المتحدة</a>، <a href="https://appsxray.com/charts?chart=trending&amp;category=GAME_STRATEGY&amp;date=2026-12-01" rel="noopener">الولايات المتحدة</a>.</li>
<li>التثبيتات: Google Ads، تثبيتات الحملة الإعلانية، من 27 تشرين الثاني إلى 1 كانون الأول 2026. ومنصات رصد القوائم تعرض عدّاد Google Play العام، وهو يتحدّث في وقت لاحق.</li>
<li>تقييم اللاعبين: Google Play Console، متوسط التقييم لآخر 28 يوماً حتى 1 كانون الأول 2026.</li>
<li>أيقونات الأعلام: Twemoji، رخصة <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>.</li>
</ul>
""",
  },
},
# ---------------------------------------------------------------------------------------------------------------
"charts-five-days": {
  "date": "2026-12-01", "modified": "2026-12-01T20:30:00+03:00",
  "hero": {"en": ("hero-launch-en", (960, 1920)), "ar": ("hero-launch-ar", (960, 1920))},
  "og": {"en": "og/og-launch-en.jpg", "ar": "og/og-launch-ar.jpg"},
  "card": {"en": "hero-launch-en-card-960", "ar": "hero-launch-ar-card-960"},
  "en": {
    "kicker": "Press release",
    "title": "From Baghdad to the charts: BUNKER LINE reaches #27 in Indonesia and #52 in the US in its first five days",
    "short": "BUNKER LINE reaches #27 in Indonesia and #52 in the US in its first five days",
    "dek": "The WW2 tower-defense game by Iraqi engineer Mohammed Samir entered Google Play’s Top New Free Strategy charts in ten countries within five days of its global launch.",
    "hero_alt": "Five BUNKER LINE screenshots: the beach, the Secret Lab, a boss battle, the endless mode and the harbour",
    "body": """
<p class="note update"><strong>Update, 1 December, evening:</strong> BUNKER LINE has since reached <a href="[[url:news/number-one-trending/]]">number one on Google Play’s Trending Strategy chart in Iraq, Libya and Yemen</a>.</p>
<p class="dateline"><strong>BAGHDAD, IRAQ — 1 December 2026.</strong> BUNKER LINE, a World War II tower-defense strategy game designed and developed by Iraqi engineer Mohammed Samir, has entered Google Play’s Top New Free charts in the Strategy category in ten countries within five days of its global launch on 27 November 2026.</p>
<p>According to AppBrain, which tracks Google Play’s charts, on 1 December the game stood at <strong>#27 in Indonesia</strong> and <strong>#52 in the United States</strong> on the Top New Free Strategy chart. It also ranked #34 in India, #43 in Iran, #45 in Turkey, #46 in Portugal and Saudi Arabia, and #48 in Austria, the Czech Republic and Denmark.</p>
<ul class="ranks">
<li class="hl">Indonesia <b>#27</b></li><li>India <b>#34</b></li><li>Iran <b>#43</b></li><li>Turkey <b>#45</b></li><li>Portugal <b>#46</b></li>
<li>Saudi Arabia <b>#46</b></li><li>Austria <b>#48</b></li><li>Czech Republic <b>#48</b></li><li>Denmark <b>#48</b></li><li class="hl">United States <b>#52</b></li>
</ul>
<p class="note">The Top New Free chart ranks free games released recently. It is not Google Play’s overall strategy chart, and Google Play serves one shared list to many countries, so several of these positions come from the same list. Positions: AppBrain, Google Play Top New Free — Strategy, 1 December 2026.</p>

<h2>A small campaign</h2>
<p>The studio is open about how the first players arrived: through a small, self-funded Google Ads campaign in a handful of regions. That campaign alone brought more than 5,400 installs in the first four days after the global launch, according to Google Ads (27–30 November).</p>
<p>Early players have given the game an average rating of 4.9 out of 5, according to Google Play Console.</p>

<h2>The game</h2>
<p>In BUNKER LINE, players defend a 1940s coastline against wave after wave of landing craft, infantry, tanks, bombers and kamikaze planes. They build and upgrade guns in the middle of a battle, call in air strikes and an armored train, research experimental weapons in a Secret Lab, choose tactics sent from HQ and lead with one of four commanders across four regions: the Beach, the Harbour, the Pacific and the Arctic. The full campaign can be played offline, and the game is available in 13 languages.</p>

<h2>One developer, now a studio</h2>
<p>Mohammed Samir, 30, is an engineer and a graduate of the University of Technology in Baghdad. He built BUNKER LINE on his own. A second team member has since joined, and the project has become MS Studio Games, an independent studio that plans to release six games.</p>
<blockquote>“I have loved games all my life, and I wanted to show that a game made in Baghdad can stand on the same charts as games made anywhere in the world. For a team our size, that means everything.”<cite>Mohammed Samir, founder, MS Studio Games</cite></blockquote>

<h2>Four updates in the first week</h2>
<p>Since launch, BUNKER LINE has received three updates (1.0.5 to 1.0.7), which added real Google Play payments, optional rewarded ads, a new boss and a 7-day login calendar. A fourth, the major update 1.0.8, arrived on 1 December. It brings <a href="[[url:news/update-1-0-8-dead-tide/]]">DEAD TIDE, a zombie survival mode, and the Mad Inventions Workshop</a>, where players build machines inspired by real experimental designs of the Second World War.</p>

<h2>Availability</h2>
<p>BUNKER LINE: WW2 Tower Defense is free to play on <a href="[[play]]">Google Play</a>, with optional in-app purchases.</p>

<div class="boiler"><h3>About MS Studio Games</h3>
<p>MS Studio Games is an independent game studio based in Baghdad, Iraq, founded by engineer Mohammed Samir. Its first game, BUNKER LINE: WW2 Tower Defense, launched worldwide on Google Play in November 2026. The studio is working on five more games.</p>
<p><strong>Media contact:</strong> Mohammed Samir, founder — <a href="mailto:[[email]]">[[email]]</a><br><strong>Press kit:</strong> <a href="[[url:press/]]">fact sheet, key art, screenshots and logos</a></p></div>

<h3>Sources</h3>
<ul class="sources">
<li>Chart positions: AppBrain, Google Play “Top New Free” — Strategy, by country, 1 December 2026.</li>
<li>Installs: Google Ads, app campaign installs, 27–30 November 2026.</li>
<li>Player rating: Google Play Console, average rating over the last 28 days, as of 1 December 2026.</li>
</ul>
""",
  },
  "ar": {
    "kicker": "بيان صحفي",
    "title": "من بغداد إلى القوائم العالمية: BUNKER LINE في المركز 27 بإندونيسيا و52 بأمريكا خلال أول خمسة أيام",
    "short": "BUNKER LINE في المركز 27 بإندونيسيا و52 بأمريكا خلال أول خمسة أيام",
    "dek": "لعبة الدفاع الاستراتيجية المستوحاة من الحرب العالمية الثانية، من تطوير المهندس العراقي محمد سمير، دخلت قوائم «أفضل الألعاب المجانية الجديدة» في فئة الاستراتيجية على Google Play في عشر دول خلال خمسة أيام من إطلاقها العالمي.",
    "hero_alt": "خمس لقطات من BUNKER LINE: الشاطئ، والمختبر السري، ومعركة زعيم، والطور اللانهائي، والميناء",
    "body": """
<p class="note update"><strong>تحديث، مساء 1 كانون الأول:</strong> وصلت BUNKER LINE بعدها إلى <a href="[[url:ar/news/number-one-trending/]]">المركز الأول بين ألعاب الاستراتيجية الرائجة على Google Play في العراق وليبيا واليمن</a>.</p>
<p class="dateline"><strong>بغداد، العراق — 1 كانون الأول (ديسمبر) 2026.</strong> دخلت لعبة BUNKER LINE، وهي لعبة استراتيجية ودفاع (Tower Defense) مستوحاة من أجواء الحرب العالمية الثانية صمّمها وطوّرها المهندس العراقي محمد سمير، قوائم «أفضل الألعاب المجانية الجديدة» في فئة الاستراتيجية على متجر Google Play في عشر دول، وذلك خلال خمسة أيام من إطلاقها العالمي في 27 تشرين الثاني (نوفمبر) 2026.</p>
<p>وبحسب منصة AppBrain المتخصصة في رصد قوائم Google Play، احتلت اللعبة في 1 كانون الأول <strong>المركز 27 في إندونيسيا</strong> و<strong>المركز 52 في الولايات المتحدة</strong> ضمن قائمة «أفضل الألعاب المجانية الجديدة – استراتيجية»، كما جاءت في المركز 34 في الهند، و43 في إيران، و45 في تركيا، و46 في البرتغال والسعودية، و48 في النمسا والتشيك والدنمارك.</p>
<ul class="ranks">
<li class="hl">إندونيسيا <b>27</b></li><li>الهند <b>34</b></li><li>إيران <b>43</b></li><li>تركيا <b>45</b></li><li>البرتغال <b>46</b></li>
<li>السعودية <b>46</b></li><li>النمسا <b>48</b></li><li>التشيك <b>48</b></li><li>الدنمارك <b>48</b></li><li class="hl">الولايات المتحدة <b>52</b></li>
</ul>
<p class="note">قائمة «أفضل الألعاب المجانية الجديدة» ترتّب الألعاب المجانية التي صدرت حديثاً، وليست القائمة العامة لكل ألعاب الاستراتيجية على Google Play. وتعرض Google Play قائمة واحدة مشتركة في دول كثيرة، لذلك تأتي عدة مواقع هنا من القائمة نفسها. المصدر: AppBrain، 1 كانون الأول 2026.</p>

<h2>حملة إعلانية صغيرة</h2>
<p>يتحدث الاستوديو بشفافية عن مصدر لاعبيه الأوائل: حملة إعلانية صغيرة على Google Ads بتمويل ذاتي، استهدفت عدداً محدوداً من المناطق. وجلبت هذه الحملة وحدها أكثر من 5,400 تثبيت خلال أول أربعة أيام من الإطلاق العالمي، بحسب Google Ads (من 27 إلى 30 تشرين الثاني).</p>
<p>ومنح اللاعبون الأوائل اللعبة متوسط تقييم 4.9 من 5، بحسب Google Play Console.</p>

<h2>عن اللعبة</h2>
<p>في BUNKER LINE يدافع اللاعب عن ساحل من أربعينيات القرن الماضي أمام موجات متلاحقة من زوارق الإنزال والمشاة والدبابات والقاذفات وطائرات الكاميكازي. يبني مدافعه ويطوّرها في قلب المعركة، ويستدعي الغارات الجوية والقطار المدرّع، ويطوّر أسلحة تجريبية في المختبر السري، ويختار تكتيكات ترسلها القيادة، ويقود المعارك مع واحد من أربعة قادة عبر أربع مناطق: الشاطئ، والميناء، والمحيط الهادئ، والقطب الشمالي. ويمكن لعب الحملة كاملة دون اتصال بالإنترنت، واللعبة متاحة بـ13 لغة.</p>

<h2>مطوّر واحد، ثم استوديو</h2>
<p>محمد سمير مهندس يبلغ من العمر 30 عاماً، تخرّج في الجامعة التكنولوجية ببغداد، وطوّر BUNKER LINE وحده. ثم انضم إليه عضو ثانٍ في الفريق، ليتحوّل المشروع إلى MS Studio Games، وهو استوديو مستقل يخطط لإصدار ست ألعاب.</p>
<blockquote>«أحب الألعاب طوال حياتي، وأردت أن أُثبت أن لعبة صُنعت في بغداد تستطيع أن تقف في القوائم نفسها مع ألعاب صُنعت في أي مكان في العالم. وبالنسبة لفريق بحجمنا، هذا يعني لنا الكثير.»<cite>محمد سمير، مؤسس MS Studio Games</cite></blockquote>

<h2>أربعة تحديثات في الأسبوع الأول</h2>
<p>منذ إطلاقها حصلت اللعبة على ثلاثة تحديثات (من 1.0.5 إلى 1.0.7) أضافت الدفع الحقيقي عبر Google Play، وإعلانات اختيارية مقابل مكافآت، وزعيماً جديداً، وتقويم دخول لسبعة أيام. أما التحديث الرابع، التحديث الكبير 1.0.8، فقد صدر في 1 كانون الأول، ويضيف <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">طور الزومبي «المدّ الميت» و«مصنع الاختراعات المجنونة»</a> الذي يصنع فيه اللاعبون آلات مستوحاة من تصاميم تجريبية حقيقية من الحرب العالمية الثانية.</p>

<h2>التوفّر</h2>
<p>لعبة BUNKER LINE: WW2 Tower Defense مجانية على <a href="[[play]]">Google Play</a>، وفيها مشتريات اختيارية داخل اللعبة.</p>

<div class="boiler"><h3>عن MS Studio Games</h3>
<p>MS Studio Games استوديو ألعاب مستقل مقرّه بغداد، العراق، أسّسه المهندس محمد سمير. أطلق أولى ألعابه، BUNKER LINE: WW2 Tower Defense، عالمياً على Google Play في تشرين الثاني (نوفمبر) 2026، ويعمل حالياً على خمس ألعاب أخرى.</p>
<p><strong>للتواصل الإعلامي:</strong> محمد سمير، المؤسس — <a href="mailto:[[email]]">[[email]]</a><br><strong>الملف الصحفي:</strong> <a href="[[url:ar/press/]]">البطاقة التعريفية والصور والشعارات</a></p></div>

<h3>المصادر</h3>
<ul class="sources">
<li>مواقع الترتيب: AppBrain، قائمة «أفضل الألعاب المجانية الجديدة» – استراتيجية على Google Play حسب الدولة، 1 كانون الأول 2026.</li>
<li>التثبيتات: Google Ads، تثبيتات الحملة الإعلانية، 27–30 تشرين الثاني 2026.</li>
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
<p>Update 1.0.8 is out now, free for every player on <a href="[[play]]">Google Play</a>.</p></div></div>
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
<p>التحديث 1.0.8 متوفر الآن، مجاناً لكل اللاعبين على <a href="[[play]]">Google Play</a>.</p></div></div>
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
    "dek": "Mohammed Samir, a 30-year-old engineer from Baghdad, built BUNKER LINE on his own. Five days after its global launch it was number one at home, and the one-man project had become a studio.",
    "hero_alt": "The four BUNKER LINE commanders: ADA, BULLDOG, DUKE and HAWK",
    "body": """
<p>Mohammed Samir is an engineer, a graduate of the University of Technology in Baghdad, and a lover of games for as long as he can remember. His first game, BUNKER LINE, is a World War II tower-defense strategy game for phones. He designed and developed it on his own.</p>
<blockquote>“I’m an engineer from Baghdad, and I have loved games all my life. I wanted to build one myself, and I did.”<cite>Mohammed Samir</cite></blockquote>

<h2>Five days</h2>
<p>BUNKER LINE launched worldwide on Google Play on 27 November 2026. Five days later, on 1 December, it was <strong>number one on Google Play’s Trending Strategy chart in Iraq</strong>, the country where it was made, and in Libya and Yemen, according to AppsXray. It was in the top ten in 16 countries, among them Canada (#3), the United Kingdom (#5) and the United States (#7). <a href="[[url:news/number-one-trending/]]">Read the news</a>.</p>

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
    "dek": "محمد سمير، مهندس من بغداد يبلغ 30 عاماً، طوّر BUNKER LINE وحده. وبعد خمسة أيام من إطلاقها عالمياً كانت الأولى في بلدها، وكان مشروع الرجل الواحد قد صار استوديو.",
    "hero_alt": "قادة BUNKER LINE الأربعة: ADA وBULLDOG وDUKE وHAWK",
    "body": """
<p>محمد سمير مهندس تخرّج في الجامعة التكنولوجية ببغداد، وعاشق للألعاب منذ أن يتذكّر. لعبته الأولى، BUNKER LINE، لعبة استراتيجية ودفاع للهواتف مستوحاة من الحرب العالمية الثانية، صمّمها وطوّرها بنفسه.</p>
<blockquote>«أنا مهندس من بغداد، وأحب الألعاب طوال حياتي. أردت أن أصنع لعبتي بنفسي، وقد فعلت.»<cite>محمد سمير</cite></blockquote>

<h2>خمسة أيام</h2>
<p>أُطلقت BUNKER LINE عالمياً على Google Play في 27 تشرين الثاني (نوفمبر) 2026. وبعد خمسة أيام، في 1 كانون الأول، كانت في <strong>المركز الأول بين ألعاب الاستراتيجية الرائجة على Google Play في العراق</strong>، البلد الذي صُنعت فيه، وفي ليبيا واليمن، بحسب AppsXray. وكانت ضمن العشرة الأوائل في 16 دولة، منها كندا (الثالثة) والمملكة المتحدة (الخامسة) والولايات المتحدة (السابعة). <a href="[[url:ar/news/number-one-trending/]]">اقرأ الخبر</a>.</p>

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
<li><time>1 December · 1.0.8</time><h3>DEAD TIDE and the Workshop</h3><p>The zombie mode DEAD TIDE, the Mad Inventions Workshop, four legendary weapons, commanders for gold, STRENGTHEN after a defeat and a smaller download. <a href="[[url:news/update-1-0-8-dead-tide/]]">Read about update 1.0.8</a>.</p></li>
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
<li><time>1 كانون الأول · 1.0.8</time><h3>المدّ الميت والمصنع</h3><p>طور الزومبي «المدّ الميت»، و«مصنع الاختراعات المجنونة»، وأربعة أسلحة أسطورية، والقادة بالذهب، وزر «تقوية» بعد الهزيمة، وحجم تنزيل أصغر. <a href="[[url:ar/news/update-1-0-8-dead-tide/]]">اقرأ عن التحديث 1.0.8</a>.</p></li>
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
<p>With update 1.0.8 out, the studio is already working on the next one. Here is what we are working toward for BUNKER LINE 1.0.9 and beyond. As with any roadmap, details may change before release.</p>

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
<p>بعد صدور التحديث 1.0.8، بدأ الاستوديو العمل على التحديث التالي. هذا ما نعمل عليه للإصدار 1.0.9 وما بعده، ومثل أي خارطة طريق، قد تتغيّر التفاصيل قبل الإصدار.</p>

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
  "home_desc": "BUNKER LINE is a free WW2 tower-defense strategy game for Android, made in Baghdad by MS Studio Games. #1 on Google Play’s Trending Strategy chart in New Zealand (3 December 2026), and top ten in 25 countries in its first week.",
  "hero_pill_tag": "Out now",
  "award_title": "Trending strategy game", "award_src": "Google Play, 3 December 2026",
  "award_label": "Number one trending strategy game on Google Play in New Zealand: read the news",
  "strip_title": "Google Play Trending, Strategy: best position in each country, first week",
  "strip_note": "In the Arab world: #1 in Iraq, Libya and Yemen (1 December), #3 in Egypt, #6 in Lebanon and Algeria, and #7 in Jordan.",
  "hero_pill": "Update 1.0.8: DEAD TIDE + Mad Inventions Workshop",
  "hero_tag": "<strong>Hold the line.</strong> A WW2 tower-defense strategy game where every battle can be won more than one way. Made in Baghdad.",
  "press_btn": "Press kit",
  "stats": [("#1", "New Zealand · Trending Strategy, 3 December"), ("#2", "Singapore · Trending Strategy, 3 December"), ("25", "countries in the top ten · Trending Strategy, first week"), ("11,700+", "installs in the first six days"), ("4.7", "rating on Google Play")],
  "stats_src": "Chart positions: Google Play Trending — Strategy, 28 November – 3 December 2026, read by AppsXray. Installs: Google Play Console, 26 November – 1 December; most of them came through our own small Google Ads campaign. Rating: Google Play, 3 December. Flag icons: Twemoji, CC BY 4.0.",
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
  "tide_kicker": "Out now · Update 1.0.8",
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
  "home_desc": "BUNKER LINE لعبة استراتيجية ودفاع مجانية لأندرويد من أجواء الحرب العالمية الثانية، صُنعت في بغداد على يد MS Studio Games. الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا (3 كانون الأول 2026)، وضمن العشرة الأوائل في 25 دولة في أسبوعها الأول.",
  "hero_pill_tag": "متوفر الآن",
  "award_title": "بين ألعاب الاستراتيجية الرائجة", "award_src": "Google Play، 3 كانون الأول 2026",
  "award_label": "الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا: اقرأ الخبر",
  "strip_title": "قائمة «الرائجة» – استراتيجية على Google Play: أعلى مركز في كل دولة، الأسبوع الأول",
  "strip_note": "وفي العالم العربي: الأولى في العراق وليبيا واليمن (1 كانون الأول)، والثالثة في مصر، والسادسة في لبنان والجزائر، والسابعة في الأردن.",
  "hero_pill": "التحديث 1.0.8: المدّ الميت + مصنع الاختراعات المجنونة",
  "hero_tag": "<strong>اصمد على الخط.</strong> لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة. صُنعت في بغداد.",
  "press_btn": "الملف الصحفي",
  "stats": [("#1", "نيوزيلندا · ألعاب الاستراتيجية الرائجة، 3 كانون الأول"), ("#2", "سنغافورة · ألعاب الاستراتيجية الرائجة، 3 كانون الأول"), ("25", "دولة ضمن العشرة الأوائل · الأسبوع الأول"), ("+11,700", "تثبيت في أول ستة أيام"), ("4.7", "التقييم على Google Play")],
  "stats_src": "مواقع الترتيب: قائمة «الرائجة» – استراتيجية على Google Play، من 28 تشرين الثاني إلى 3 كانون الأول 2026، كما قرأتها AppsXray. التثبيتات: Google Play Console، من 26 تشرين الثاني إلى 1 كانون الأول، وأغلبها جاء عبر حملتنا الصغيرة على Google Ads. التقييم: Google Play، 3 كانون الأول. أيقونات الأعلام: Twemoji، رخصة CC BY 4.0.",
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
  "tide_kicker": "متوفر الآن · التحديث 1.0.8",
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
    ("Latest update", "1.0.9, 2 December 2026"),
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
  "description": "<p>BUNKER LINE is a World War II tower-defense strategy game where every battle can be won more than one way. Landing craft storm a 1940s coastline wave after wave: infantry squads, flamers, tanks, bombers, kamikaze planes and suicide boats. Players build and upgrade guns in the middle of the fight, call in air strikes and an armored train, research experimental weapons in a Secret Lab and lead with one of four commanders across four regions.</p><p>Update 1.0.8 adds DEAD TIDE, a zombie survival mode, and the Mad Inventions Workshop, where players build machines inspired by real experimental designs of the war. Update 1.0.9 brings the first BUNKER PASS, with two exclusive weapons and the commander KRAKEN.</p>",
  "s_history": "History",
  "history": "<p>BUNKER LINE was designed and developed by Mohammed Samir, an engineer from Baghdad, working alone. The game launched worldwide on Google Play on 27 November 2026, supported by a small, self-funded ad campaign. One week later, on 3 December, it was number one on Google Play’s Trending Strategy chart in New Zealand, and in its first week it reached the top ten of that chart in 25 countries; in the Arab world it was first in Iraq, Libya and Yemen on 1 December. It received five updates in the first week, the last of them 1.0.9 on 2 December, with the first BUNKER PASS. A second team member has since joined, and the project has grown into MS Studio Games.</p>",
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
    "New in 1.0.9: the first BUNKER PASS, with two exclusive weapons and the commander KRAKEN.",
    "The full campaign plays offline, in 13 languages.",
  ],
  "s_charts": "Chart positions",
  "charts_intro": "Google Play, Trending — Strategy: the best position of each country in the game’s first week, 28 November – 3 December 2026. Source: AppsXray.",
  "charts_cols": ("Best position", "Country"),
  "charts": [("1", "nz", "New Zealand", ""), ("2", "sg", "Singapore", ""), ("2", "co", "Colombia", ""), ("3", "ca", "Canada", ""), ("3", "ge", "Georgia", ""), ("3", "pe", "Peru", ""), ("3", "ec", "Ecuador", ""), ("4", "kz", "Kazakhstan", ""), ("4", "ar", "Argentina", ""), ("5", "gb", "United Kingdom", ""), ("5", "th", "Thailand", ""), ("5", "uz", "Uzbekistan", ""), ("6", "mx", "Mexico", ""), ("7", "es", "Spain", ""), ("7", "tr", "Türkiye", ""), ("7", "us", "United States", ""), ("8", "cl", "Chile", ""), ("9", "az", "Azerbaijan", "")],
  "charts_more": [
    ("In the Arab world, best position", "Iraq #1, Libya #1 and Yemen #1 (1 December), Egypt #3, Lebanon #6, Algeria #6, Jordan #7"),
    ("Top Free, Strategy", "New Zealand #36 (3 December). On 1 December: Ecuador #54, Libya #98, Peru #109, Argentina #112, Iraq #131, Yemen #136, Colombia #139, Canada #175, United Kingdom #190, Egypt #192"),
    ("Trending, all games (1 December)", "Yemen #14, Libya #28, Egypt #52, Iraq #67, Canada #72, Thailand #100, Pakistan #110, United Kingdom #119, Peru #122, Ecuador #128, Argentina #132, Uzbekistan #142, Colombia #163, Algeria #179"),
    ("Top New Free, Strategy (1 December)", "Mexico #10, United Kingdom #13, Canada #15, Indonesia #15, Pakistan #18, Vietnam #18, India #26, United States #29, Philippines #30, Turkey #38"),
  ],
  "charts_note": "The Trending chart highlights games whose installs are growing quickly; it is not the chart of the most-downloaded games. Our small, self-funded Google Ads campaign runs in some of these countries, New Zealand and Singapore among them. Google Play serves one Top New Free list to many countries, so only countries with a different list are shown. All positions read by AppsXray. Flag icons: Twemoji, CC BY 4.0.",
  "charts_link": "Read the news",
  "charts_img": "Number one visual, New Zealand (1920 × 1080)",
  "s_numbers": "Key numbers",
  "numbers": [("11,700+", "installs in the first six days", "Google Play Console, 26 Nov – 1 Dec 2026; most through our small Google Ads campaign"), ("4.7 / 5", "rating on Google Play", "public store page, 3 Dec 2026"), ("5", "updates in the first week", "1.0.5 to 1.0.9"), ("13", "languages", "in the game")],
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
    ("آخر تحديث", "1.0.9، في 2 كانون الأول 2026"),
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
  "description": "<p>BUNKER LINE لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة. زوارق الإنزال تهاجم ساحلاً من أربعينيات القرن الماضي موجةً بعد موجة: فرق مشاة، وجنود لهب، ودبابات، وقاذفات، وطائرات كاميكازي، وزوارق انتحارية. يبني اللاعب مدافعه ويطوّرها في قلب المعركة، ويستدعي الغارات الجوية والقطار المدرّع، ويطوّر أسلحة تجريبية في المختبر السري، ويقود المعارك مع واحد من أربعة قادة عبر أربع مناطق.</p><p>ويضيف التحديث 1.0.8 طور الزومبي «المدّ الميت»، و«مصنع الاختراعات المجنونة» الذي يصنع فيه اللاعبون آلات مستوحاة من تصاميم تجريبية حقيقية من الحرب. ويأتي التحديث 1.0.9 بأول «باتل باس BUNKER»، ومعه سلاحان حصريان والقائد KRAKEN.</p>",
  "s_history": "القصة",
  "history": "<p>صمّم BUNKER LINE وطوّرها المهندس محمد سمير من بغداد، وحده. أُطلقت اللعبة عالمياً على Google Play في 27 تشرين الثاني (نوفمبر) 2026، بدعم من حملة إعلانية صغيرة بتمويل ذاتي. وبعد أسبوع، في 3 كانون الأول، صارت الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا، ودخلت في أسبوعها الأول العشرة الأوائل على تلك القائمة في 25 دولة؛ وفي العالم العربي كانت الأولى في العراق وليبيا واليمن يوم 1 كانون الأول. وحصلت على خمسة تحديثات في الأسبوع الأول، آخرها 1.0.9 في 2 كانون الأول، ومعه أول «باتل باس BUNKER». وانضم لاحقاً عضو ثانٍ إلى الفريق، ليتحوّل المشروع إلى MS Studio Games.</p>",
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
    "جديد في 1.0.9: أول «باتل باس BUNKER»، ومعه سلاحان حصريان والقائد KRAKEN.",
    "الحملة كاملة تعمل دون إنترنت، وبـ13 لغة.",
  ],
  "s_charts": "مواقع الترتيب",
  "charts_intro": "Google Play، قائمة «الرائجة» – استراتيجية: أعلى مركز لكل دولة في الأسبوع الأول للعبة، من 28 تشرين الثاني إلى 3 كانون الأول 2026. المصدر: AppsXray.",
  "charts_cols": ("أعلى مركز", "الدولة"),
  "charts": [("1", "nz", "نيوزيلندا", ""), ("2", "sg", "سنغافورة", ""), ("2", "co", "كولومبيا", ""), ("3", "ca", "كندا", ""), ("3", "ge", "جورجيا", ""), ("3", "pe", "بيرو", ""), ("3", "ec", "الإكوادور", ""), ("4", "kz", "كازاخستان", ""), ("4", "ar", "الأرجنتين", ""), ("5", "gb", "المملكة المتحدة", ""), ("5", "th", "تايلاند", ""), ("5", "uz", "أوزبكستان", ""), ("6", "mx", "المكسيك", ""), ("7", "es", "إسبانيا", ""), ("7", "tr", "تركيا", ""), ("7", "us", "الولايات المتحدة", ""), ("8", "cl", "تشيلي", ""), ("9", "az", "أذربيجان", "")],
  "charts_more": [
    ("في العالم العربي، أعلى مركز", "العراق 1 وليبيا 1 واليمن 1 (1 كانون الأول)، مصر 3، لبنان 6، الجزائر 6، الأردن 7"),
    ("أفضل الألعاب المجانية – استراتيجية", "نيوزيلندا 36 (3 كانون الأول). وفي 1 كانون الأول: الإكوادور 54، ليبيا 98، بيرو 109، الأرجنتين 112، العراق 131، اليمن 136، كولومبيا 139، كندا 175، المملكة المتحدة 190، مصر 192"),
    ("الرائجة – كل الألعاب (1 كانون الأول)", "اليمن 14، ليبيا 28، مصر 52، العراق 67، كندا 72، تايلاند 100، باكستان 110، المملكة المتحدة 119، بيرو 122، الإكوادور 128، الأرجنتين 132، أوزبكستان 142، كولومبيا 163، الجزائر 179"),
    ("أفضل الألعاب المجانية الجديدة – استراتيجية (1 كانون الأول)", "المكسيك 10، المملكة المتحدة 13، كندا 15، إندونيسيا 15، باكستان 18، فيتنام 18، الهند 26، الولايات المتحدة 29، الفلبين 30، تركيا 38"),
  ],
  "charts_note": "قائمة «الرائجة» تُبرز الألعاب التي تنمو تثبيتاتها بسرعة، وليست قائمة الألعاب الأكثر تنزيلاً. وحملتنا الإعلانية الصغيرة على Google Ads، بتمويل ذاتي، تعمل في بعض هذه الدول، ومنها نيوزيلندا وسنغافورة. وتعرض Google Play قائمة واحدة لأفضل الألعاب المجانية الجديدة في دول كثيرة، لذلك تظهر هنا الدول التي تختلف قائمتها فقط. كل المواقع كما قرأتها AppsXray. أيقونات الأعلام: Twemoji، رخصة CC BY 4.0.",
  "charts_link": "اقرأ الخبر",
  "charts_img": "صورة المركز الأول، نيوزيلندا (1920 × 1080)",
  "s_numbers": "أرقام رئيسية",
  "numbers": [("+11,700", "تثبيت في أول ستة أيام", "Google Play Console، 26 تشرين الثاني – 1 كانون الأول 2026، وأغلبها عبر حملتنا الصغيرة على Google Ads"), ("4.7 / 5", "التقييم على Google Play", "صفحة اللعبة العامة، 3 كانون الأول 2026"), ("5", "تحديثات في الأسبوع الأول", "من 1.0.5 إلى 1.0.9"), ("13", "لغة", "داخل اللعبة")],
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
  "founder_text": "<p>Mohammed Samir is an engineer and a lifelong lover of games. He designed and developed BUNKER LINE on his own; one week after its global launch, the game was number one on Google Play’s Trending Strategy chart in New Zealand and in the top ten in 25 countries. A second team member has since joined, and the project became MS Studio Games.</p><blockquote>“We are a studio now, and this is only the beginning. Soon we will be releasing six games.”</blockquote>",
  "founder_link": "Read the full story",
  "s_games": "Our games",
  "bl_badge": "Out now on Google Play",
  "bl_text": "A WW2 tower-defense strategy game where every battle can be won more than one way.",
  "soon_num": "5", "soon_text": "more games in development. Two are already in closed testing on Google Play.",
  "s_values": "How we work",
  "values": [("Ship fast, listen faster", "Five updates in the first week, each one shaped by what players did in the game."), ("Respect the player", "The campaign plays offline, ads are optional and pay a reward, and the odds of every crate are shown."), ("Made in Baghdad, for everyone", "13 languages from day one, and players on four continents.")],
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
  "founder_text": "<p>محمد سمير مهندس وعاشق للألعاب طوال حياته. صمّم BUNKER LINE وطوّرها وحده، وبعد أسبوع من إطلاقها عالمياً كانت الأولى بين ألعاب الاستراتيجية الرائجة على Google Play في نيوزيلندا، وضمن العشرة الأوائل في 25 دولة. ثم انضم عضو ثانٍ إلى الفريق، وصار المشروع MS Studio Games.</p><blockquote>«صرنا استوديو، وهذه مجرد البداية. قريباً سننشر ست ألعاب.»</blockquote>",
  "founder_link": "اقرأ القصة كاملة",
  "s_games": "ألعابنا",
  "bl_badge": "متوفرة الآن على Google Play",
  "bl_text": "لعبة استراتيجية ودفاع من أجواء الحرب العالمية الثانية، وكل معركة فيها يمكن الفوز بها بأكثر من طريقة.",
  "soon_num": "5", "soon_text": "ألعاب أخرى قيد التطوير، اثنتان منها في مرحلة الاختبار المغلق على Google Play.",
  "s_values": "كيف نعمل",
  "values": [("نُطلق بسرعة، ونسمع أسرع", "خمسة تحديثات في الأسبوع الأول، وكل واحد منها بُني على ما فعله اللاعبون داخل اللعبة."), ("نحترم اللاعب", "الحملة تعمل دون إنترنت، والإعلانات اختيارية وتمنح مكافأة، واحتمالات كل صندوق معروضة."), ("صُنعت في بغداد، للجميع", "13 لغة منذ اليوم الأول، ولاعبون في أربع قارات.")],
  "s_contact": "التواصل",
  "contact": "<p>للصحافة والمقابلات والشراكات: <a href=\"mailto:[[email]]\">[[email]]</a>. وسيجد الصحفيون كل ما يحتاجونه في <a href=\"[[url:ar/press/]]\">الملف الصحفي</a>.</p>",
  "hero_alt": "قادة BUNKER LINE الأربعة",
},
}
