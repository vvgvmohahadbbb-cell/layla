# ليلة المطر — قرارات البناء

كل قرار اتُّخذ في مكان لم يحدده كتاب اللعبة أو ملف الحوارات، مع سببه.
الكود النهائي `index.html`، ومصدره `src/game.template.html` + `data/dialogues.json`.

## البناء
- `python3 build/parse_dialogues.py` يقرأ ملف الحوارات ويخرج `data/dialogues.json`.
  النص منسوخ حرفياً ومُتحقَّق: كل سطر موجود حرفياً في المصدر، والعدد مطابق
  (١٠ أيام، ٨ قرارات، ١٦ خياراً، ١٠٠ سطر، ٢٠ حدثاً، ونص الراوي الختامي).
- `python3 build/inject_data.py` يُدرج البيانات داخل القالب وينتج `index.html`،
  فيبقى التسليم ملف HTML واحد كما يطلب الكتاب.

## الاتجاه
- أفقي 1280×720، مع قفل الاتجاه في Capacitor/Android، وشاشة «لفّ الجهاز» إن كان
  الهاتف طولياً. هذا قرار المالك الأخير ويلغي الطولي السابق.
- الخلفيات تُرسم cover-fit: أقصى قصّ مركزي ٣٪ بلا أشرطة سوداء، والصور لا تُعدّل.

## الصوت
- لا موسيقى. كل شيء مُولَّد بـ Web Audio: مطر بطبقات، ريح، قطرات، خطوات حسب السطح،
  سعال، أنفاس، نبض، رعد، طنين، عصافير، وصمت درامي.
- نواقل ambience/sfx/voice/body، compressor على المخرج، reverb مُولَّد بالكود بثلاث
  غرف، وducking عند الحوار.
- زر القراءة الصوتية يظهر فقط إذا وُجد صوت عربي فعلي، وينطفئ بهدوء بدونه.

## المؤشرات والقرارات
- أربعة مؤشرات كما في الكتاب، تنخفض كل يوم (`DECAY`)، والقرار يغيّرها بصمت دون
  إظهار رقم يتحرك أمام اللاعب.
- خريطة ألفاظ التأثير (قرار بناء، واللفظ الأصلي محفوظ في `effectText`):
  «برد +» و«برد سلمى +» ← البرد يشتد (‑8)، «برد -» ← يخف (+6)؛
  «معنويات +/-» ← ‑8/+8؛ «صحة سلمى +/-» ← ‑8/+8؛ «جوع +» ← ‑8، «جوع -» ← +6؛
  «عطش» لا مؤشر له فحُوِّل للجوع مع flag؛ «قرب عاطفي +» ← معنويات +4.
  وما لا مؤشر له صار flag لا يُفقد: lost_items, has_notebook, no_notebook,
  water_rises_faster, less_water_inside, less_firewood, guilt, yousef_tired,
  salma_exhausted, closer_to_salma. و«ثقل بسيط على الضمير» بقي flag بلا رقم.

## الخلفيات لكل يوم (DAY_BG)
١ الخيمة · ٢ صباح الطين · ٣ طابور المساعدات · ٤ الخيمة ثم النقطة الطبية ·
٥ الخيمة ثم بعد الانهيار · ٦ الطريق · ٧ خيمة المدرسة · ٨ نقطة المياه ·
٩ الخيمة ثم المقبرة · ١٠ الفجر ثم المقبرة.

## النهايات (finishGame)
- صحة سلمى < 32 ← الفقد الكبير · معنويات < 34 ← الصمت ·
  صحة سلمى ≥ 62 ومعنويات ≥ 62 ← الأمل · غير ذلك ← الصمود.
ثم شاشة النهاية ثم الشاشة الختامية بنص الراوي على أسود، حرفياً.

## الألبوم
خمس بطاقات: رسمة سلمى (٧)، كوب أبو سعيد (٥)، دلو أحمد (٨)، صفحة الدفتر (٩)،
الصورة القديمة (٢). بطاقة قلم الأب أُسقطت: جاءت واقعية بلا خطوط، وتحويلها برمجياً
أنتج صورة مفلترة لا تناسب الباقي. الملف الأصلي محفوظ.

## حدّ الطريق
`bg_road` فيه حشد مرسوم بين x 400‑680، فلا توضع أي شخصية تحت x 900 في اليوم السادس.

## الأداء
DPR محدود بـ 2، لا تخصيص داخل حلقة الرسم، الصور تُحمَّل مرة واحدة، ولا ظلال ثقيلة.
إن ظهر بطء على هاتف ضعيف: تصغير الخلفيات مرة واحدة إلى 1280 قبل الرسم.

## غير مُنجز بعد
- تجربة الصوت فعلياً على جهاز (لا صوت في بيئة البناء).
- تشغيل كل نهاية من البداية للنهاية، واختبار الحفظ/التحميل يدوياً.
- APK عبر GitHub Actions.

## ٧. ملاحظات المخرج — ما تغيّر فعلاً في الكود

- **مؤشرات المعيشة صارت أيقونات، بلا أرقام ولا كلمات.** كل حاجة (جوع، برد، صحة، معنويات) إلها أيقونة صغيرة مرسومة بخطوط بسيطة: صحن، ندفة ثلج، قلب، شمس. ملوّنة بلون باهت ومرسومة تحت الفن، والشريط اللي جانبها بيضل يبيّن المقدار بدون رقم.
- **شريط الحوار:** صندوق الحوار أخد ارتفاع أكبر (٢٠٨ بكسل)، والاسم صار جوا الصندوق فوق النص عاليمين، والنص محصور بين العصا وزر «التالي» فما بيتقصّ ولا بيمرق تحت الأزرار.
- **الأزرار فوق الصندوق:** العصا وزر «التالي» صاروا يُرسموا بعد صندوق الحوار، وإلا الصندوق كان يغطّيهم.
- **خط الأرض محصور فوق صندوق الحوار:** يوسف كان واقف ورا الصندوق لأن الخيمة مرسومة لآخر الصورة. صار خط المشي = أقرب خط من الرسم أو أعلى الصندوق بـ٢٦ بكسل، أيهما أعلى.
- **الراوي على شاشة سوداء بلا أزرار:** لما يكون المتكلّم الراوي، العصا والزر ما بينرسموا، متل ما بيطلب الكتاب.
- **إصلاح التفاف النص:** دالة التفاف النص كانت ترسم بمحاذاة الجملة السابقة (وسط)، فكان نص النهاية ومطالبة القرار يطلعوا برّا الشاشة من اليسار. صارت تضبط المحاذاة لنفسها.
- **خيارات القرار بلا أرقام:** ما في أي + أو − أو نتيجة رقمية على أي خيار، متل ما طلبت الملاحظات.

## ٨. مفتاح التوقيع (قرار ١٣ كانون الأول)

كل بناء كان بيطلع بتوقيع مختلف، لأن Gradle بيولّد `~/.android/debug.keystore` جديد على رنر GitHub النظيف كل مرة — فتثبيت بناء فوق بناء قديم بيفشل بـ«App not installed». الحل: `android/debug.keystore` صار ملف واحد محفوظ بالريبو (alias `androiddebugkey`، storepass وkeypass `android`، صلاحية ٣٠ سنة)، والوركفلو بينسخه لـ`$HOME/.android/debug.keystore` قبل gradle، فكل البناءات الجاية بتصير بنفس التوقيع وبتركب فوق بعضها.

هاد مفتاح debug عادي، مش مفتاح نشر، وما بيستخدم لأي شي غير التوقيع محلياً وللتجربة. التطبيق مجاني وبلا backend، فوجود المفتاح بالريبو مقبول.

## ٩. نسخة الإصدار 1.0.1 (versionCode 2)

البناء صار `assembleRelease` موقّع بنفس `android/debug.keystore` المثبّت، بلا تصغير ولا تقليص موارد (`minifyEnabled false`، `shrinkResources false`) حتى ما يلمس R8 ملفات Capacitor أو الجافاسكربت. الملف بينشر باسم `layla-release.apk`. رقم الإصدار ظاهر على شاشة البداية تحت العنوان («إصدار 1.0.1 (2)») حتى يُعرف أي بناء شغّال.

## ١٠. أصوات الشخصيات والغرق (بناء ١.٠.٢)

**صوت كل شخصية** صار موتيف نغمتين (~٠.٢٥–٠.٣٥ ثانية) على باص `voice`، بدل النغمة الواحدة القصيرة اللي كانت تطلع كليك: يوسف ٣٩٢→٥٢٣ هرتز (مثلث، ٠.١٣+٠.١٦ث، ٠.١٦)، سلمى ٥٢٣→٦٩٨ (سين، ٠.١١+٠.١٥ث، ٠.١٥)، الجدة ١٩٦→١٧٥ (مثلث، ٠.١٧+٠.٢٠ث، ٠.١٧)، أبو سعيد ٢٦٢→٢٢٠ (سين، ٠.١٤+٠.١٧ث، ٠.١٦)، أحمد ٤٤٠→٥٨٧ (مثلث، ٠.١٢+٠.١٥ث، ٠.١٥)، المعلمة هدى ٣٤٩→٤١٥ (سين، ٠.١٣+٠.١٦ث، ٠.١٥)، الممرض ٢٩٤→٣٣٠ (سين، ٠.١٣+٠.١٦ث، ٠.١٥)، أم خليل ٣٣٠→٢٩٤ (مثلث، ٠.١٤+٠.١٧ث، ٠.١٦). الراوي مختلف بالنوع: نفس دفعة هواء (noise باندباس ٥٢٠ هرتز، ٠.٥٥ث، ٠.١٠) + نغمة ٧٠ هرتز خفيفة (٠.٠٥)، بلا موتيف. أي اسم مش معروف بياخد موتيف مشتق من هاش الاسم (سلّم ٢٣٣–٤١٥) بغين ٠.١٣، فما بيصير كل الحشد بنفس صوت يوسف.

**الغرق صار بالصورة:** `FLOOD` بيبدّل الخلفية بعد عدد أسطر معيّن باليوم، بصوره المرسومة بس: اليوم ١ و٤ يبلّشوا بالخيمة الجافّة وبعدها `bg_tent_exterior_night` (الخيمة تحت المطر والمي عند الباب)، اليوم ٥ `bg_aftermath` (الخيمة الطايحة بالطين)، اليوم ٩ `bg_aftermath` بعد أول سطر. باقي الأيام أصلاً فيها مي/طين.

**الناقص (ما في صورة تغطّيه):** ما في رسمة لـ«جوّا الخيمة والمي داخلها» — أرضية مغمورة ١٠–٢٠ سم، فرشة مبلولة، ضوء الفانوس منعكس عالماية. لهيك أيام ١ و٤ بينتقلوا لبرّا الخيمة بدل ما يضلّوا جوّا. لو انرسمت هالصورة بتصير اللقطة الداخلية صادقة.

## 1.0.3 (4) — the cast stands up, and the tent floods in the picture

- **Every loaded sprite now has a draw call.** `CAST` maps a spoken name to an
  idle/walk/sit sprite and a real height in metres; `stageSetCast()` puts everyone
  who speaks in the current beat on the stage; `drawStage()` draws them at their
  own depth offset with a per-background scale. `grandma_sit`, `grandma_walk`,
  `abusaed_idle`, `abusaed_walk`, `ahmed_idle`, `ahmed_walk`, `teacher_idle`,
  `teacher_walk`, `nurse_write`, `nurse_walk`, `salma_sit`, `salma_cry` are all
  reachable from a beat now. Before this the sprites were loaded and never drawn.
- **The speaker acts.** The person whose line is open steps 16 px toward the
  centre, lifts 6 px and scales 1.05 for as long as their line is on screen. No
  glow, no outline, no code-drawn highlight.
- **Action lines make a body move.** `ACTIONS` matches the words already in the
  dialogue (احضن / اقعد / قومي / شيل / امشي) and moves the named body: Salma comes
  130 px closer and sits, the grandmother sits or stands, Yousef picks something
  up or walks. The move plays `Audio2.S.step('cloth')` so it is heard as well as
  seen.
- **`bg_tent_flooded.png`** — the interior with water in it. Built from
  `bg_tent.png` itself: the room's own pixels below the waterline are mirrored,
  rippled, cooled, blurred into a water plane, with the lantern's own warm
  reflection under the lamp and a noise-broken waterline. Same room, same camera,
  same palette and line weight. Used by `FLOOD` on day 1 line 2, day 4 line 1 and
  from the first line of day 9. Scale numbers are `bg_tent`'s own.
- **Rain no longer falls inside a tent.** `drawRain()` returns early for
  `bg_tent`, `bg_tent_flooded`, `bg_school_tent`, `bg_medical_point`. It was
  raining on the beds.
- **Known gaps, stated plainly:** seven speakers in the dialogue have no sprite
  and are not staged — الموزّع, رجل بالطابور, طفل صغير (day 3), طفل ١, طفلة
  (day 7), أم خليل, رجل ملتحٍ (day 10). They speak from the painted crowd in the
  background, or from off-stage. Making a convincing new adult figure in his line
  weight is not something a recoloured copy of an existing sprite does.

## 1.0.4 (5) — a real painted flood frame, and a stage that has depth

- **The flood frame is painted, not composited.** `bg_tent_flooded.png` is now a
  generated painting made from `bg_tent.png` as its reference: same room, same
  camera, same objects in the same places, same palette and line weight, with
  dark water over the floor, broken ripples, the lantern's reflection, and a
  waterline that follows the floor and the mattress instead of running straight
  across the picture. The earlier version mirrored his own pixels into a water
  plane; it had a full-width waterline and a seam under the bed and read as a
  mirror. It is replaced.
- **Depth on the stage.** Each character has a position in metres: `dx` across,
  `dy` back. A body set back stands on the painted ground plane between the front
  line and the background's own far line, and shrinks with distance on top of the
  per-background ppm interpolation, so someone near the tents reads as further
  away rather than just standing higher. Feet are anchored to that foot line.
- **Grouping and overlap.** People who belong together stand together: inside the
  tent the grandmother is just behind Salma and Yousef nearest the camera, close
  enough that the silhouettes overlap. They are drawn back to front so a near
  body covers a far one.
- **Outdoors scales against the camp.** Day 2 Abu Saeed stands back among the
  tents at 3.6 m, day 7 the teacher at 3.2 m, day 8 Ahmed at 1.1 m, all scaled
  from that depth rather than from the frame.
- Layouts live in `LAYOUT` per day; `CAST` holds each character's default
  position and real height in metres.

## 1.0.5 (6) — feet on the painted floor, lantern back, water that reads

- **Feet land on the painted floor.** `groundLine()` used to be capped at the
  top of the dialogue band, which made every character stand in the air. It now
  returns the background's own painted floor line, and the dialogue band may
  cover the feet, which is how a scene is framed. A second line, `BACK_Y`, gives
  where the ground sits further back in the same painting (base of the tents,
  base of the back wall); a body set back stands on the line between the two, so
  depth moves along the floor instead of lifting bodies off it.
- **The flood frame is repainted again**, from `bg_tent.png`: lantern kept on the
  centre pole with its glow and its wavering reflection in the water, crate,
  bed, bucket and doorway all where they were, water over the whole floor with a
  visible waterline on the walls, the crate and the bed legs, and ripple rings
  across the surface. 1672×941, same camera; bg_tent's numbers scaled by 941/660.
- Nurse stands inside the room, feet on the floor, not on the tent flap.

## 1.0.6 (7) — the voice track is wired and waiting for clips

The speech tool is main-agent only, so no clip can be generated from a task
agent. Everything on this side is built and tested so the clips only have to
land:

- `data/voice_plan.json` — one row per spoken line: line id (`d01_s0_l00`),
  speaker, the chosen voice id, the delivery instructions, the exact text, and
  the file it should become (`audio/voices/<id>.mp3`). Casting keeps every named
  character on their own voice and gives the crowd a separate pool, so no crowd
  voice can sound like Yousef.
- `build/inject_data.py` inlines a `VOICES` map built only from clips that
  actually exist in `audio/voices/`. With none, the game is exactly as before and
  the tone motifs speak.
- Playback: one reusable audio element; a line's clip stops when the line
  advances, so two voices never overlap; the ambience ducks for the clip and
  comes back on end, error or stop; a missing or failed clip falls back to the
  motif silently. A scene's clips are prefetched when the scene starts, never all
  at boot.
- Tested with three synthetic clips in place: 3 clips played, 77 lines fell back
  to the motif, ten-day pass reached the ending with zero console errors. The
  test clips were then deleted, so nothing fake ships.

## 1.0.7 (8) — 66 voice clips in, six lines on the motif

- `audio/voices/` now holds 66 mono 24 kHz 48 kbps mp3 clips, one per spoken
  line, 1.73 MB, 282 seconds. `build/inject_data.py` inlines a `VOICES` map built
  only from files that exist.
- Six lines have no clip because the speech model cannot detect Arabic from one
  or two words and produced the wrong language: `d02_s0_l02`, `d07_s0_l01`,
  `d07_s0_l07`, `d10_s0_l02`, `d10_s0_l06`, `d10_s0_l08`. They fall back to the
  tone motif, which is the designed behaviour, not silence.
- `data/voice_plan.json` now records the voices actually used.
- Verified on a full ten-day pass: 66 clips played, 14 motif fallbacks (the six
  named lines plus eight narration lines that carry no id), zero console errors,
  reaches the ending.
