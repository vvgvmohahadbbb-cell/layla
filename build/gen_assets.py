# -*- coding: utf-8 -*-
"""Rebuild assets.html to the new art rules:
   - one pose per image, transparent PNG
   - every prompt opens with the full clothing description (hijab for every woman)
   - every prompt ends with the exact closing sentence
"""
import json, os, html, glob

FACE = ("Featureless face: completely blank, no eyes, no nose, no mouth, "
        "no buttons that look like eyes.")
SUFFIX = ("Keep the exact same art style, colors and proportions as the reference image. "
          + FACE + " Transparent background. Respectful, realistic, no blood or violence.")
SUFFIX_BG = ("Keep the exact same art style, colors and proportions as the reference image. "
             "Opaque full-frame background, no transparency, no text. Respectful, realistic, no blood or violence.")
SUFFIX_BG_PEOPLE = ("Keep the exact same art style, colors and proportions as the reference image. "
                    + FACE + " Opaque full-frame background, no transparency, no text. "
                    "Respectful, realistic, no blood or violence.")

STYLE = ("Style: muted desaturated palette of slate blue-grey, warm ochre and dusty rose; soft hand-drawn line work "
         "with digital gouache texture, low contrast, subtle paper grain, gentle edges, no harsh highlights, "
         "no pure black, the quiet look of a picture book for adults.")

TECH = ("Full body, feet at the bottom edge of the frame, character centred, facing the viewer at a slight "
        "three-quarter angle, clean flat line work with soft cel shading, fully transparent background, "
        "soft even light from the upper left, one soft contact shadow under the feet and no other shadow, "
        "no props other than the ones listed, PNG 512x768.")

manifest = json.load(open('/tmp/manifest.json'))
_tot = sum(os.path.getsize(f) for f in glob.glob('/downloads/layla/assets/*'))
TOTAL_MB = '%.1f' % (_tot / 1048576.0)
have_kb = {}
for ch, poses in manifest.items():
    for pose, info in poses.items():
        have_kb['%s_%s.png' % (ch, pose)] = os.path.getsize('/downloads/layla/' + info['file']) // 1024
for f in glob.glob('/downloads/layla/assets/*'):
    have_kb[os.path.basename(f)] = os.path.getsize(f) // 1024

CHARS = [
 dict(key='yousef', ar='يوسف', note='9 سنوات — الولد الذي نلعبه', status='ok',
      cloth=("Clothing and character: a nine-year-old boy, short dark brown hair, warm pale skin, slightly underfed "
             "with thin wrists. He wears an olive-green field jacket with flap pockets and small buttons over a plain "
             "grey shirt, dark grey-blue trousers, worn brown leather lace-up boots, and a small olive canvas backpack "
             "worn on both shoulders with the straps visible at the front."),
      poses=[
        ('idle',  'Standing still, weight even on both feet, arms relaxed at his sides, looking straight ahead.', 'ok'),
        ('walk',  'Walking to the right in profile, left leg forward and right arm forward, the jacket hem swinging slightly.', 'ok'),
        ('kneel', 'Kneeling on both knees on the ground, one hand flat on the ground for balance, head lowered.', 'ok'),
        ('sit',   'Sitting on the ground with his knees drawn up, both arms wrapped around them.', 'ok'),
        ('carry', 'Standing, holding the canvas backpack in front of him with both hands, looking down at it.', 'ok'),
        ('cry',   'Standing with his shoulders dropped and his head bowed, one hand pressed over his face.', 'miss'),
        ('sleep', 'Lying on his side asleep, knees slightly bent, one arm under his head, the backpack beside him.', 'ok'),
        ('fall',  'Losing his balance backwards, arms flung out to the sides, both feet off the ground.', 'miss'),
      ]),
 dict(key='salma', ar='سلمى', note='5 سنوات — أخت يوسف. الورقة الجديدة صحيحة ومقصوصة: حجاب، وجه فارغ، ودمية بلا ملامح.', status='ok',
      cloth=("Clothing and character: a five-year-old girl, warm pale skin, small. She wears a pale cream headscarf "
             "wrapped close over her hair and tied under her chin so that no hair shows at all, a soft dusty-pink wool "
             "coat with a rounded collar and long sleeves down to her wrists, grey leggings, and small dark shoes. "
             "She holds a small cloth rag doll in one hand. The doll has a plain blank cloth face: no eyes, no mouth, no buttons, no stitching that reads as a face."),
      poses=[
        ('idle',  'Standing still, the doll held in one hand at her side, the other hand hanging down.', 'ok'),
        ('walk',  'Walking to the right in profile, the doll held against her chest with both arms.', 'ok'),
        ('sit',   'Sitting on the ground with her legs folded to one side, the doll on her lap.', 'ok'),
        ('cry',   'Standing with both hands over her face, shoulders raised, body turned slightly away.', 'ok'),
        ('carry', 'Standing, holding the doll up against her shoulder with both arms, head tilted toward it.', 'ok'),
        ('sleep', 'Lying curled on her side asleep, the doll tucked under her arm.', 'ok'),
      ]),
 dict(key='grandma', ar='أم محمود — الجدة', note='سبعون سنة — صابرة، تسعل، تدعو بصوت خافت', status='ok',
      cloth=("Clothing and character: an elderly woman in her seventies, stooped, thin-shouldered, warm pale skin. "
             "She wears a dark charcoal-grey scarf wrapped over her hair, ears and neck and falling over her "
             "shoulders, a long loose dark grey house dress down to the ankles with long sleeves, a dark shawl over "
             "her shoulders, dark socks and worn dark shoes."),
      poses=[
        ('idle',  'Standing still, hands folded in front of her waist, shoulders slightly stooped.', 'ok'),
        ('walk',  'Walking to the right in profile with a slight stoop, one hand on her lower back.', 'ok'),
        ('sit',   'Sitting on the ground with her legs folded to one side, both hands on her knees.', 'ok'),
        ('cough', 'Sitting bent forward, one hand pressed to her chest, shoulders raised in a cough, head down.', 'ok'),
        ('pray',  'Kneeling on the ground, both hands raised open in front of her chest in prayer, head bowed.', 'ok'),
        ('sleep', 'Lying on her side asleep under a thin blanket, only the scarf and the top of her shoulders showing.', 'redo'),
      ]),
 dict(key='ahmed', ar='أحمد', note='10 سنوات — صديق يوسف، الدلو الأصفر', status='ok',
      cloth=("Clothing and character: a ten-year-old boy, short dark hair, warm skin. He wears a blue hooded "
             "sweatshirt with a front pocket and the hood down, dark grey trousers, and yellow rubber boots, and he "
             "carries a yellow plastic bucket by its handle."),
      poses=[
        ('idle',  'Standing still with the bucket in one hand, the other hand on his hip.', 'ok'),
        ('walk',  'Walking to the right in profile carrying the bucket, the bucket swinging slightly.', 'ok'),
        ('fill',  'Crouching low, both hands on the bucket tipped toward a thin stream of water, a few drops splashing.', 'ok'),
        ('run',   'Running to the right, the bucket in one hand, one foot off the ground, the hood bouncing.', 'ok'),
        ('show',  'Standing, holding the bucket up at chest height with both hands, looking at it.', 'ok'),
        ('sit',   'Sitting on the ground with his legs crossed, the bucket in front of him, both hands on its rim.', 'ok'),
      ]),
 dict(key='abusaed', ar='أبو سعيد', note='الجار العجوز — الكوب الأزرق لا يفارقه', status='ok',
      cloth=("Clothing and character: an old man in his seventies, thin, grey hair at the sides, warm pale skin. He "
             "wears a brown tweed flat cap, a brown wool three-piece suit with a waistcoat, a pale shirt and a tie, "
             "and worn brown shoes. He holds a wooden walking cane in his right hand and a small blue enamel mug in "
             "his left."),
      poses=[
        ('idle',  'Standing still, leaning his weight on the cane, the mug held in his other hand.', 'ok'),
        ('walk',  'Walking to the right in profile, leaning on the cane, one leg dragging slightly.', 'ok'),
        ('sit',   'Sitting on the ground with his legs stretched out, the cane across his lap, the mug on the ground beside him.', 'ok'),
        ('hunch', 'Sitting hunched forward with his elbows on his knees, the cane between his hands, head down.', 'ok'),
        ('offer', 'Standing, holding the blue mug forward with both hands as if offering it to someone.', 'ok'),
        ('sleep', 'Lying on his side on the ground asleep, the cane beside him, a thin blanket over his legs.', 'ok'),
      ]),
 dict(key='teacher', ar='المعلمة هدى', note='تعلّم الأطفال في خيمة المدرسة', status='ok',
      cloth=("Clothing and character: a woman in her thirties, upright and calm, warm pale skin. She wears a dark "
             "grey hijab wrapped closely over her hair, ears and neck and pinned at the shoulder so that no hair "
             "shows, a pale grey shawl around her shoulders, and a long dark green coat down to the ankles with long "
             "sleeves over a grey knit top, dark trousers and dark flat shoes. She carries a thin folder."),
      poses=[
        ('idle',  'Standing still, both hands holding the folder against her waist, upright and calm.', 'ok'),
        ('walk',  'Walking to the right in profile, the folder held down at her side in one hand.', 'ok'),
        ('point', 'Standing with her right arm raised and pointing to the right at something out of frame, the folder in her other hand.', 'ok'),
        ('crouch', 'Squatting low on both feet with one hand open and forward as if talking to a child, the folder resting on her knee.', 'ok'),
        ('hold',  'Standing, holding an open book in both hands at chest height, looking down at it.', 'ok'),
        ('sit',   'Sitting on the ground with her legs folded to one side, a notebook on her knee and a pen in her hand.', 'ok'),
      ]),
dict(key='nurse', ar='الممرض', note='النقطة الطبية — تعبان لكنه طيب', status='ok',
      cloth=("Clothing and character: a man in his thirties, thin, warm skin, tired posture. He wears teal medical "
             "scrubs, a short-sleeved V-neck top over a white undershirt and matching trousers, brown shoes, a "
             "stethoscope around his neck, and a khaki canvas satchel on a strap across his body."),
      poses=[
        ('idle',   'Standing still, arms at his sides, shoulders tired and slightly dropped.', 'redo'),
        ('walk',   'Walking to the right in profile, the satchel on his hip, one hand loose at his side.', 'ok'),
        ('kneel',  'Kneeling on one knee with the satchel open on the ground in front of him, both hands reaching into it.', 'redo'),
        ('bandage', 'Kneeling on one knee, both hands wrapping a white bandage around a forearm held out in front of him.', 'ok'),
        ('point',  'Standing with his right arm raised, pointing to the left, the satchel across his body.', 'ok'),
        ('write',  'Standing, writing on a clipboard held in one hand, head down.', 'ok'),
      ]),
]

BGS = [
 ('bg_tent.png', 'داخل الخيمة — ليل', 'ok',
  None,
  'Scene: the inside of a small displacement tent at night. A metal frame pole in the middle, damp canvas walls with '
  'grey patches, a thin mattress on the ground with two folded blankets, a small wooden crate used as a table, a '
  'kerosene lantern hanging from the pole and giving the only warm light, a plastic jerrycan and a pair of small '
  'boots by the entrance flap. Cold blue light through the gap of the flap, wet ground, no people.',
  '1173x660, wide landscape, drawn full-bleed'),
 ('bg_dawn.png', 'المخيم — فجر', 'ok',
  None,
  'Scene: a wide view of a displacement camp at first light. Rows of small white and grey tents on muddy ground, thin '
  'smoke rising from a few stove pipes, a rutted dirt path curving between them, puddles reflecting a pale cold sky, '
  'distant hills, no people, no text.',
  '1173x660, wide landscape, drawn full-bleed'),
 ('bg_mud_morning.png', 'صباح الطين — بين الخيام', 'ok',
  'People in this scene: two women in the middle distance, each wearing a dark grey or navy hijab covering her hair, '
  'ears and neck completely, and a long loose coat down to the ankles with long sleeves. No woman in this image has '
  'her hair showing.',
  'Scene: the muddy alley between two rows of tents in the morning. Deep wet mud with boot prints, a puddle with a '
  'wooden plank across it, laundry hanging on a rope between two tent poles, a low grey sky.',
  '1376x768 (current file)'),
 ('bg_aid_queue.png', 'طابور المساعدات', 'ok',
  'People in this scene: a queue of about a dozen people seen from the side at a distance, among them women and girls '
  'each wearing a hijab covering hair, ears and neck completely and a long loose coat or dress with long sleeves, '
  'some holding empty containers. No woman in this image has her hair showing. Children in worn jackets and rubber '
  'boots, men in old coats.',
  'Scene: a food distribution queue beside a wire fence and the back of a truck, cardboard boxes and sacks stacked '
  'on a pallet, muddy ground, cold overcast light.',
  '1408x768 (current file)'),
 ('bg_school_tent.png', 'خيمة المدرسة', 'ok',
  'People in this scene: a woman teacher standing at the back wearing a dark grey hijab covering her hair, ears and '
  'neck completely and a long dark green coat with long sleeves. A few children sit on the ground in front of her. '
  'No woman in this image has her hair showing.',
  'Scene: the inside of a tent used as a classroom. A small chalkboard leaning against the canvas, a strip of carpet '
  'on the ground for the children to sit on, a cardboard box of notebooks, daylight coming through the open flap.',
  '1408x768 (current file)'),
 ('bg_water_point.png', 'نقطة الماء', 'ok',
  'People in this scene: a short queue of women and children seen from behind at a distance, each woman and girl '
  'wearing a hijab covering hair, ears and neck completely, with a long loose coat or dress and long sleeves. No '
  'woman in this image has her hair showing.',
  'Scene: a standpipe in a concrete base at the edge of the camp, yellow and blue plastic jerrycans and buckets '
  'queued along the ground, a wet dark patch spreading around the pipe, a low wall behind, cold morning light.',
  '1536x864, wide landscape'),
 ('bg_ruins_house.png', 'أنقاض البيت', 'ok',
  None,
  'Scene: the family house after the strike, seen from outside. One standing wall with a jagged broken edge and '
  'black twisted rebar, an empty window frame, a torn curtain still hanging in the doorway, the door lying flat '
  'in the rubble in front, low broken walls and blocks on the left, open ground on the right for characters to '
  'stand and walk. No people, no bodies, no blood, no fire, no smoke column.',
  '1376x768 (current file)'),
 ('bg_medical_point.png', 'النقطة الطبية', 'ok',
  'People in this scene: one nurse standing with her back to us, hijab covering hair, ears and neck completely, '
  'long light coat and dark skirt. Her face is never visible. No other people in the frame.',
  'Scene: the outside of a plain white first-aid tent at the edge of the camp, wide open flap. A folding table '
  'outside carries a stack of folded gauze, a basin, a bottle and a metal tray. A plastic chair and a wooden bench '
  'stand beside it. Mud and standing puddles in front, other tents and a wire fence behind. No emblem, no symbol, '
  'no marking on the canvas at all. No patients, no blood.',
  '1376x768 (current file)'),
 ('bg_aftermath.png', 'بعد الانهيار', 'ok',
  None,
  'Scene: a collapsed tent after a night of wind and rain. The canvas torn and folded over on itself, a bent frame '
  'pole sticking out, bedding and a pillow in the mud, a scattered pair of shoes, water pooled in the folds, grey '
  'dawn light, no people.',
  '1536x864, wide landscape'),
 ('bg_graves.png', 'المرتفع — القبور', 'ok',
  'People in this scene: three figures standing far away with their backs to the viewer, among them a woman wearing '
  'a dark hijab covering hair, ears and neck completely and a long loose coat with long sleeves, and a boy in an '
  'olive jacket. No woman in this image has her hair showing.',
  'Scene: a bare rise of ground at the edge of the camp with a row of small unmarked mounds, a few stones placed on '
  'top, dry grass, low grey clouds, cold light, no text.',
  '1536x864, wide landscape'),
 ('bg_road.png', 'الطريق — النزوح', 'ok',
  'People in this scene: a column of displaced people walking away from the viewer at a distance, among them women '
  'and girls each wearing a hijab covering hair, ears and neck completely and a long loose coat with long sleeves, '
  'carrying bundles and plastic bags. No woman in this image has her hair showing.',
  'Scene: a wet coastal road at dusk, a line of people moving away along the shoulder, low scrub '
  'on both sides, a grey sea sky, tyre ruts full of water.',
  '1536x864, wide landscape'),
 ('bg_tent_exterior_night.png', 'الخيمة من الخارج — ليل', 'ok',
  None,
  'Scene: the outside of a small tent at night in the rain. The canvas dark with water, two bare wooden stakes driven '
  'into the mud at the corners with no rope strung between them, a '
  'warm line of lantern light under the entrance flap, rain falling through the beam, mud and puddles in front, the '
  'dark shapes of other tents behind, no people.',
  '1536x864, wide landscape'),
]

PROPS = [
 ('obj_schoolbag.png', 'الشنطة المدرسية — أغلى ما يملك يوسف', 'olive canvas school backpack with leather straps, buckles and a small torn pocket, standing upright, three-quarter view'),
 ('obj_doll_layla.png', 'دمية ليلى — دمية سلمى القماشية', 'small handmade cloth rag doll with a stitched body, a scrap-fabric dress and yarn hair, lying on its side'),
 ('obj_bucket_yellow.png', 'دلو أحمد الأصفر', 'yellow plastic bucket with a thin metal handle, worn rim, three-quarter view'),
 ('obj_cup_blue.png', 'كوب أبي سعيد الأزرق', 'small blue enamel mug with a chipped white rim and a dark interior, three-quarter view'),
 ('obj_notebook.png', 'دفتر يوسف', 'small school notebook with a bent cover and a pencil tucked into the spine, closed, three-quarter view'),
 ('obj_blanket.png', 'البطانية', 'thin folded wool blanket with a faded pattern and a worn edge'),
 ('obj_aid_box.png', 'صندوق المساعدات', 'flattened cardboard aid box with a stencilled mark and damp corners, no readable text'),
 ('obj_wood_bundle.png', 'حزمة الحطب', 'small bundle of wet firewood tied with a piece of rope'),
 ('obj_cart.png', 'العربة', 'small hand-pulled two-wheel cart with a wooden bed and rusty wheels, empty'),
 ('obj_medicine.png', 'علبة الدواء', 'small white medicine box with a blister strip beside it, no readable text'),
 ('obj_bread.png', 'الخبز', 'two flat loaves of bread wrapped in a thin cloth, one broken open'),
 ('obj_rope_stake.png', 'الحبل والوتد', 'coil of thin rope with two bent metal tent stakes'),
 ('obj_drawing.png', 'رسمة يوسف', "a child's crayon drawing on a creased sheet of paper: a small square house with one large window, a sun and a tree, no lettering"),
]
PROPS_TECH = ('Single object, centred, three-quarter view, clean flat line work with soft cel shading, fully transparent '
              'background, soft even light from the upper left, one soft contact shadow under the object and no other '
              'shadow, no text, no labels, PNG 512x512.')

ALBUM = [
 ('alb_salma_drawing.jpg', 'رسمة سلمى — بيت له نافذة', "a child's crayon drawing on creased paper: a small house with one big window, a sun, a tree, and two stick figures holding hands, no lettering"),
 ('alb_old_photo.jpg', 'صورة قديمة', 'a creased family photograph lying on a dark cloth, faded, the faces turned away from the camera and out of focus, no readable text'),
 ('alb_cup_photo.jpg', 'كوب أبي سعيد', 'the blue enamel mug standing on a wooden crate beside a window, morning light'),
 ('alb_bucket_photo.jpg', 'دلو أحمد', 'the yellow bucket left alone on wet ground, rain rings in the puddle around it'),
 ('alb_notebook_page.jpg', 'صفحة من دفتر يوسف', "an open school notebook page with a child's pencil drawing of a house and a window, no readable lettering"),
]
ALBUM_TECH = ('Square 768x768, full-frame, no border, no text, no lettering, soft even light, muted palette, '
              'the look of a worn printed photograph or a page from a notebook.')

# ---- scale, per background -------------------------------------------------
# One constant per background, taken from a figure or object already painted into
# that image, never one global number with exceptions. ppm = pixels per metre at
# the plane a character stands on; ppm_far = the same deeper in the image, where
# a character walking back has to shrink; ground_y = the y a pair of feet sits on
# at that plane, in the source image's own pixels.
SCALE = {
 'bg_tent.png': dict(ppm=220, ppm_far=150, ground_y=650,
     ref='approved night mock-up: Salma at 1.55 m stands correctly at the front of the interior (222). '
         'The mattress painted at the back measures 280 px for 1.90 m, about 147, so the back of the tent is the far plane'),
 'bg_tent_flooded.png': dict(ppm=314, ppm_far=214, ground_y=927,
     ref='painted from bg_tent.png with the same camera, so bg_tent numbers scaled by 810/660'),
 'bg_dawn.png': dict(ppm=80, ppm_far=60, ground_y=470,
     ref='the tent openings along the walkway in the same row as the path measure about 150 px for a 1.9 m opening, '
         'about 80. A wide establishing shot, no close plane in it'),
 'bg_mud_morning.png': dict(ppm=222, ppm_far=145, ground_y=540,
     ref='approved day-1 mock-up, Salma at 222 on the front plane. The painted metal bucket at mid distance is 44 px '
         'for 0.30 m (about 147) and the crate 42 px for 0.50 m (about 84), so the two objects in this image disagree '
         'and the front plane comes from the approved mock-up'),
 'bg_aid_queue.png': dict(ppm=115, ppm_far=95, ground_y=400,
     ref='the painted queue figures measure about 185 px head to foot for about 1.62 m, about 115'),
 'bg_school_tent.png': dict(ppm=115, ppm_far=100, ground_y=530,
     ref='the painted front bench seat is 48 px high for 0.45 m, about 107; 115 used for the children sitting plane. '
         'The teacher painted at the back of this image reads about 1.5x too large for the tent, so its own people '
         'are not consistent and are not the reference'),
 'bg_ruins_house.png': dict(ppm=100, ppm_far=180, ground_y=440,
     ref='the painted doorway in the standing wall measures about 130 px for a 2.0 m opening, about 65 at the wall. '
         'The wall sits behind the open foreground where characters stand, so the play plane is 100 and rises to '
         'about 180 at the bottom edge'),
 'bg_road.png': dict(ppm=180, ppm_far=115, ground_y=640,
     ref='the painted line of walkers: the nearest is about 190 px tall for about 1.65 m, about 115 at their plane. '
         'Nothing in the near mud can be measured, so the near play plane at 180 is a perspective estimate, not a '
         'measured number, and it is the one constant here that is a judgement'),
 'bg_aftermath.png': dict(ppm=240, ppm_far=190, ground_y=700,
     ref='the metal basin is 85 px wide for about 0.45 m (about 190) and the tipped crate 120 px wide for about 0.55 m '
         '(about 218) at the objects plane; the play plane in the mud in front of the collapsed tent is set at 240'),
 'bg_tent_exterior_night.png': dict(ppm=165, ppm_far=105, ground_y=545,
     ref='the jerrycan at the entrance is 60 px tall for about 0.35 m (about 170) and the bucket beside it 50 px for '
         'about 0.30 m (about 165); the tent opening itself is 190 px for about 1.9 m (about 100) at the canvas plane, '
         'so the entrance foreground is 165 and the canvas behind is 105'),
 'bg_water_point.png': dict(ppm=180, ppm_far=120, ground_y=600,
     ref='the painted queue along the concrete channel: the nearest figures are about 200 px head to foot for about '
         '1.65 m, about 120 at their plane, and the jerrycans in the queue are about 35 px for 0.35 m, about 100. The '
         'near mud in front is set at 180 as a perspective estimate, nothing in it can be measured'),
 'bg_graves.png': dict(ppm=165, ppm_far=70, ground_y=700,
     ref='the near fence post in the foreground is about 168 px above the ground for about 1.0 m, about 165, and the '
         'grave markers in the field are about 45 px for about 0.65 m, about 70'),
 'bg_medical_point.png': dict(ppm=115, ppm_far=100, ground_y=485,
     ref='the figure standing in the tent doorway measures about 190 px for about 1.62 m (about 117) and the folding '
         'table is 80 px from top to ground for 0.75 m (about 113). This is the medical point at about 115, not the '
         'mid-ground 222'),
}

def scale_rows():
    rows = []
    for fn, title, st, _p, _s, _t in BGS:
        sc = SCALE.get(fn)
        if sc:
            rows.append('<tr><td>%s<br><code>%s</code></td><td class="n">%d%s</td><td class="n">%d</td><td>%s</td></tr>'
                        % (html.escape(title), fn, sc['ppm'],
                           (' &#8594; %d' % sc['ppm_far']) if sc.get('ppm_far') else '',
                           sc['ground_y'], html.escape(sc['ref'])))
        else:
            rows.append('<tr><td>%s<br><code>%s</code></td><td class="n">&#8212;</td><td class="n">&#8212;</td>'
                        '<td>لم تصل بعد: تُقاس من جسم مرسوم فيها عند وصولها، لا من رقم عام.</td></tr>'
                        % (html.escape(title), fn))
    return '\n'.join(rows)

def prompt_pose(c, pose_text):
    return "%s\n\n%s\n\n%s\n\n%s" % (c['cloth'], "Pose: " + pose_text, TECH, SUFFIX)

SHEET_INTRO = ("Pose sheet: one single image containing the same character in %d poses in one row from left to right, "
               "all at exactly the same scale with the feet on the same baseline, clearly separated and not touching "
               "each other, on a plain flat mid-grey background (#7e878c), no labels, no numbers, no text, no frames, "
               "no dividing lines, no drop shadows between the figures.")
SHEET_TECH = ("Full body figures, feet on a common baseline at the bottom of the frame, each figure facing the viewer at "
              "a slight three-quarter angle, clean flat line work with soft cel shading, one soft contact shadow under "
              "each pair of feet and no other shadow, no props other than the ones listed, wide PNG 1536x864.")
SUFFIX_SHEET = ("Keep the exact same art style, colors and proportions as the reference image. "
                + FACE + " Flat mid-grey background, no transparency. "
                "Respectful, realistic, no blood or violence.")
SHEET_STATUS = {'yousef': 'have', 'salma': 'have', 'grandma': 'have', 'ahmed': 'have',
                'abusaed': 'have', 'teacher': 'have', 'nurse': 'have'}

def prompt_sheet(c):
    poses = "; ".join("%d) %s: %s" % (i + 1, p[0], p[1].rstrip('.')) for i, p in enumerate(c['poses']))
    return "\n\n".join([
        c['cloth'],
        SHEET_INTRO % len(c['poses']),
        "The poses, in this order, left to right: " + poses + ".",
        STYLE,
        SHEET_TECH,
        SUFFIX_SHEET,
    ])

def prompt_bg(people, scene, tech):
    parts = []
    if people: parts.append(people)
    parts.append(scene)
    parts.append("Format: %s, full-frame, no text, no lettering, no watermark." % tech)
    parts.append(SUFFIX_BG_PEOPLE if people else SUFFIX_BG)
    return "\n\n".join(parts)

def prompt_prop(desc):
    return "%s\n\n%s\n\n%s\n\n%s" % ("Object: " + desc + ".", STYLE, PROPS_TECH, SUFFIX)

def prompt_album(desc):
    return "%s\n\n%s\n\n%s\n\n%s" % ("Image: " + desc + ".", STYLE, ALBUM_TECH, SUFFIX)

BADGE = {'ok': ('e', 'جاهزة'), 'miss': ('o', 'ناقصة'), 'redo': ('r', 'تُعاد'),
         'have': ('e', 'الورقة مقصوصة'), 'wanted': ('o', 'ورقة مطلوبة')}
def card(fn, title, meta, prompt, status, cid):
    b, label = BADGE[status]
    kb = have_kb.get(fn)
    if status == 'redo':
        size = '<span class="badge r">الملف الحالي مرفوض ويُستبدل</span>' if kb else ''
    else:
        size = ('<span class="badge">%d KB</span>' % kb) if kb else ''
    return ('<div class="card"><div class="row"><span class="fname">%s</span><span class="badge %s">%s</span>%s</div>'
            '<p class="desc">%s</p><div class="meta">%s</div>'
            '<div class="promptwrap"><button class="copy" data-t="%s">نسخ البرومبت</button>'
            '<pre id="%s">%s</pre></div></div>') % (
            fn, b, label, size, title, meta, cid, cid, html.escape(prompt))

out = []
n = [0]
def cid():
    n[0] += 1
    return 'p%d' % n[0]

tot_chars = sum(len(c['poses']) for c in CHARS)
n_ok = sum(1 for c in CHARS for p in c['poses'] if p[2] == 'ok')
n_redo = sum(1 for c in CHARS for p in c['poses'] if p[2] == 'redo')
n_miss_c = tot_chars - n_ok - n_redo
n_bg_ok = sum(1 for b in BGS if b[2] == 'ok')
n_bg_miss = len(BGS) - n_bg_ok
import os as _os
_prop_ok = [fn for fn, _t, _d in PROPS if _os.path.exists('/downloads/layla/assets/' + fn)]
n_props_ok, n_props_miss = len(_prop_ok), len(PROPS) - len(_prop_ok)
_album_ok = [fn for fn, _t, _d in ALBUM if _os.path.exists('/downloads/layla/assets/' + fn)]
n_album_ok, n_album_miss = len(_album_ok), len(ALBUM) - len(_album_ok)

out.append('''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ليلة المطر — قائمة الصور</title>
<style>
:root{--bg:#0b1118;--panel:#121b25;--panel2:#0e1620;--edge:rgba(150,180,200,.16);--ink:#e6eef5;--dim:#93a6b6;
--warm:#f0bd7c;--pink:#d8a2a8;--teal:#8fc0c4;--green:#b6d99a;--amber:#e0c07a;--red:#e0969a}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Naskh Arabic","Segoe UI",system-ui,sans-serif;
line-height:1.75;font-size:16px;-webkit-text-size-adjust:100%}
header{padding:26px 18px 18px;background:linear-gradient(180deg,#14202c,#0b1118);border-bottom:1px solid var(--edge)}
h1{margin:0 0 6px;font-size:25px;color:#f4e8d6}
header p{margin:0;color:var(--dim);font-size:14px}
main{padding:16px 14px 70px;max-width:780px;margin:0 auto}
h2{font-size:20px;margin:34px 0 10px;padding-bottom:8px;border-bottom:1px solid var(--edge);color:var(--warm)}
h3{font-size:17px;margin:24px 0 6px;color:#dbe6ef}
h3 small{color:var(--dim);font-size:13px;font-weight:400}
p{margin:8px 0}
ul,ol{margin:8px 0;padding-inline-start:22px}
li{margin:5px 0}
code{font-family:ui-monospace,Menlo,monospace;direction:ltr;unicode-bidi:embed;background:rgba(255,255,255,.06);
padding:1px 6px;border-radius:5px;font-size:13px;color:#bfe0ef}
.card{background:var(--panel);border:1px solid var(--edge);border-radius:14px;padding:13px;margin:11px 0}
.row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:6px}
.fname{font-family:ui-monospace,Menlo,monospace;direction:ltr;font-size:13.5px;color:#9fd3e8;background:rgba(0,0,0,.35);
padding:3px 8px;border-radius:6px}
.badge{font-size:11.5px;padding:2px 9px;border-radius:99px;border:1px solid var(--edge);color:var(--dim)}
.badge.e{color:var(--green);border-color:rgba(182,217,154,.4)}
.badge.o{color:var(--amber);border-color:rgba(224,192,122,.4)}
.badge.r{color:var(--red);border-color:rgba(224,150,154,.45)}
.badge.d{color:var(--teal);border-color:rgba(143,192,196,.35)}
.desc{margin:4px 0 6px;font-size:15px}
.meta{font-size:12.5px;color:var(--dim);margin-bottom:6px}
.promptwrap{position:relative;margin-top:8px}
pre{direction:ltr;text-align:left;white-space:pre-wrap;word-break:break-word;background:#070c12;border:1px solid var(--edge);
border-radius:10px;padding:12px 12px 44px;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;line-height:1.6;
color:#cfe3ef;margin:0}
.copy{position:absolute;bottom:10px;left:10px;background:rgba(240,189,124,.14);color:var(--warm);
border:1px solid rgba(240,189,124,.4);border-radius:9px;padding:7px 16px;font-family:inherit;font-size:13px;cursor:pointer}
.copy.ok{background:rgba(150,210,150,.18);color:var(--green);border-color:rgba(150,210,150,.5)}
table{width:100%;border-collapse:collapse;font-size:13.5px;margin:10px 0}
th,td{border:1px solid var(--edge);padding:7px 9px;text-align:right}
th{background:rgba(255,255,255,.04);color:var(--warm);font-weight:400}
td.n{font-family:ui-monospace,Menlo,monospace;direction:ltr;text-align:left;font-size:12.5px}
.note{background:rgba(240,189,124,.07);border:1px solid rgba(240,189,124,.25);border-radius:12px;padding:12px 14px;
margin:14px 0;font-size:14px}
.warn{background:rgba(224,150,154,.08);border:1px solid rgba(224,150,154,.3)}
.ok{background:rgba(182,217,154,.07);border:1px solid rgba(182,217,154,.25)}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.toc a{color:#bfe0ef;text-decoration:none;font-size:13px;border:1px solid var(--edge);border-radius:99px;padding:5px 12px}
footer{color:var(--dim);font-size:12.5px;text-align:center;padding:24px 14px 40px}
</style>
</head>
<body>
<header>
  <h1>ليلة المطر — قائمة الصور</h1>
  <p>صورة واحدة لكل وضع. شفافة. بلا ملامح. وكل امرأة محجّبة.</p>
</header>
<main>''')

out.append('''<h2 id="rules">١) القواعد التي بُنيت عليها هذه القائمة</h2>
<div class="note">
<ul>
<li><b>كل امرأة في اللعبة محجّبة</b>، لأن هذا غزة. لا امرأة في أي صورة وشعرها ظاهر: لا في الشخصيات، ولا في الطابور، ولا في المخيم، ولا في الجنازة.</li>
<li>المعلمة هدى: حجاب رمادي غامق، معطف أخضر طويل، أكمام طويلة. سلمى: منديل رأس صغير بلون فاتح. الجدة: منديل غامق أو أبيض مع ثوب طويل.</li>
<li>الأسلوب ثابت: وجوه بلا ملامح، لوحة رمادية زرقاء باهتة، نفس الخط الذي في صورك.</li>
<li><b>صورة واحدة لكل وضع</b> — لا ورقة أوضاع. كل ملف PNG شفاف.</li>
<li><b>الدمى أيضاً بلا ملامح.</b> دمية ليلى وجهها قماش فارغ: بلا أزرار، بلا عيون مخيّطة. التعبير من الوضع والحركة والصوت فقط.</li>
<li>لا شخصية ولا خلفية ولا غرض يُرسم بالكود. الكود للرسم فقط: المطر، الماء، الضباب، النار، الإضاءة، والواجهة.</li>
</ul>
</div>
<div class="note ok"><b>سلمى:</b> الورقة الجديدة وصلت وقصصتها: حجاب على الرأس، وجه فارغ، والدمية وجهها قماش بلا عيون ولا ابتسامة. أوضاعها الستة مقبولة ومحلّة مكان القديمة.</div>
<div class="note ok"><b>ما يبقى:</b> يوسف، سلمى، أحمد، أبو سعيد، الجدة، المعلمة، الممرض. وخلفيتان جاهزتان: <code>bg_tent.png</code> و<code>bg_dawn.png</code>.</div>

<h2 id="how">٢) كيف تُستعمل الصفحة</h2>
<ol>
<li>ابدأ بورقة الأوضاع: صورة واحدة فيها كل أوضاع الشخصية في صف على رمادي مسطح. أقصّها عندي وأخرج ملفاً لكل وضع باسمه.</li>
<li>وإن أردت وضعاً واحداً وحده، تحت كل ورقة بطاقة لكل وضع ببرومبت مستقل بخلفية شفافة.</li>
<li>كل برومبت يبدأ بوصف الملابس كاملاً، وينتهي بالجملة الثابتة. لا تُضف شيئاً بعدها.</li>
<li>احفظ الملف بالاسم المكتوب على البطاقة، تماماً، بنفس الحروف.</li>
<li>ضعه في مجلد <code>assets/</code>. اللعبة تحمّله تلقائياً، وإن غاب يظهر مكانه مربّع منقّط.</li>
</ol>

<h2 id="sum">٣) الحصيلة الآن</h2>
<table>
<tr><th>المجموعة</th><th>العدد</th><th>الحالة</th></tr>
<tr><td>أوضاع الشخصيات</td><td class="n">%(tot_chars)d</td><td>%(n_ok)d جاهزة · %(n_redo)d تُعاد · %(n_miss_c)d ناقصة</td></tr>
<tr><td>الخلفيات</td><td class="n">%(n_bg)d</td><td>%(n_bg_ok)d جاهزة · %(n_bg_miss)d ناقصة</td></tr>
<tr><td>الأغراض</td><td class="n">%(n_props)d</td><td>%(n_props_ok)d جاهزة · %(n_props_miss)d ناقصة</td></tr>
<tr><td>صور الألبوم</td><td class="n">%(n_album)d</td><td>%(n_album_ok)d جاهزة · %(n_album_miss)d ناقصة</td></tr>
<tr><td><b>المجموع</b></td><td class="n">%(n_all)d</td><td>%(n_all_ok)d جاهزة · %(n_redo)d تُعاد · %(n_all_miss)d ناقصة</td></tr>
</table>
<p class="meta">حجم ما هو جاهز على القرص الآن %(total_mb)s ميغابايت. الصور تُصغَّر عند الرسم ولا تُكبَّر.</p>

<h2 id="scale">٣ب) مقياس كل خلفية</h2>
<p class="meta">كل خلفية لها ثابتها الخاص: كم بكسل في المتر عند المستوى الذي يقف عليه اللاعب فيها، والخط الأرضي الذي تقف عليه الأقدام. الرقم مأخوذ من جسم أو شخص مرسوم في الصورة نفسها، لا من رقم عام واحد. الخلفيات التي لم تصل بعد تبقى فارغة حتى تُقاس.</p>
<table>
<tr><th>الخلفية</th><th>بكسل / متر</th><th>الخط الأرضي</th><th>المرجع الذي قيست منه</th></tr>
%(scale_rows)s
</table>

<h2 id="fixed">٤) الجملة الثابتة في النهاية</h2>
<div class="note"><b>الورقة أولاً.</b> كل شخصية تبدأ بورقة أوضاع واحدة: صورة واحدة فيها كل أوضاعها في صف واحد على خلفية رمادية مسطحة. أنا أقصّها عندي وأخرج ملفاً لكل وضع. لذلك ورقة الأوضاع لا تحمل «Transparent background»، والباقي كله يحملها.</div>
<p>آخر سطر في برومبت <b>ورقة الأوضاع</b>:</p>
<div class="card"><div class="promptwrap"><button class="copy" data-t="psufsheet">نسخ</button>
<pre id="psufsheet">%(sufsheet)s</pre></div></div>
<p>وآخر سطر في كل برومبت وضع واحد (وفي الأغراض وصور الألبوم):</p>
<div class="card"><div class="promptwrap"><button class="copy" data-t="psuf">نسخ</button>
<pre id="psuf">%(suf)s</pre></div></div>
<p>وللخلفيات التي فيها ناس:</p>
<div class="card"><div class="promptwrap"><button class="copy" data-t="psufbgp">نسخ</button>
<pre id="psufbgp">%(sufbgp)s</pre></div></div>
<p>وللخلفيات الفارغة، بلا ناس، لأنها ليست شفافة:</p>
<div class="card"><div class="promptwrap"><button class="copy" data-t="psufbg">نسخ</button>
<pre id="psufbg">%(sufbg)s</pre></div></div>
<div class="note">جملة «Transparent background» تجعل الخلفية تُفرَّغ، وهذا خطأ في خلفية. لذلك أبدلتها في الخلفيات بجملة تقول العكس، وبقيت بقية الجملة كما هي.</div>
<div class="note"><b>سطر الوجه الجديد:</b> «Featureless face» صار «%(face)s» — في كل بطاقة، وفي برومبت الدمية، وفي كل خلفية فيها إنسان.</div>
<h2 id="chars">٥) الشخصيات — ورقة أوضاع، ثم صورة لكل وضع</h2>''' % dict(
    tot_chars=tot_chars, n_ok=n_ok, n_redo=n_redo, n_miss_c=n_miss_c,
    n_bg=len(BGS), n_bg_ok=n_bg_ok, n_bg_miss=n_bg_miss, n_props=len(PROPS), n_album=len(ALBUM),
    n_props_ok=n_props_ok, n_props_miss=n_props_miss,
    n_album_ok=n_album_ok, n_album_miss=n_album_miss,
    n_all=tot_chars + len(BGS) + len(PROPS) + len(ALBUM),
    n_all_ok=n_ok + n_bg_ok + n_props_ok + n_album_ok, n_all_miss=n_miss_c + n_bg_miss + n_props_miss + n_album_miss,
    suf=html.escape(SUFFIX), sufbgp=html.escape(SUFFIX_BG_PEOPLE),
    sufbg=html.escape(SUFFIX_BG), face=html.escape(FACE), sufsheet=html.escape(SUFFIX_SHEET), total_mb=TOTAL_MB,
    scale_rows=scale_rows()))

for c in CHARS:
    out.append('<h3>%s <small>%s</small></h3>' % (c['ar'], c['note']))
    if c['key'] == 'teacher':
        out.append('<div class="note warn">لا يوجد وضع ركوع للمعلمة في ورقتها: الرابع قرفصاء (crouch) لا ركوع. '
                   'أي مشهد يحتاجها جاثية على ركبة يطلب وضعاً سابعاً باسم <code>teacher_kneel.png</code>.</div>')
    sheet_meta = 'صورة واحدة · 1536×864 · خلفية رمادية، وأنا أقصّها · الملفات الناتجة هي أسماء الأوضاع تحت'
    out.append(card(c['key'] + '_sheet.png',
                    'ورقة أوضاع %s — %d أوضاع في صف واحد' % (c['ar'], len(c['poses'])),
                    sheet_meta,
                    prompt_sheet(c), SHEET_STATUS.get(c['key'], 'wanted'), cid()))
    out.append('<div class="card"><div class="row"><span class="fname">الملابس — %s</span>'
               '<span class="badge d">تُلصق في كل وضع</span></div>'
               '<div class="promptwrap"><button class="copy" data-t="%s">نسخ</button><pre id="%s">%s</pre></div></div>'
               % (c['key'], cid(), 'p%d' % n[0], html.escape(c['cloth'])))
    for pose, text, st in c['poses']:
        fn = '%s_%s.png' % (c['key'], pose)
        out.append(card(fn, '%s — %s' % (c['ar'], pose), 'وضع واحد · 512×768 · شفاف',
                        prompt_pose(c, text), st, cid()))

out.append('<h2 id="bgs">٦) الخلفيات</h2>')
out.append('<p>عريضة، كاملة الإطار، بلا شفافية. أي خلفية فيها ناس تحمل وصف الملابس والحجاب في أولها.</p>')
for fn, title, st, people, scene, tech in BGS:
    out.append(card(fn, title, tech, prompt_bg(people, scene, tech), st, cid()))

out.append('<h2 id="objs">٧) الأغراض</h2>')
out.append('<p>غرض واحد في الصورة، شفاف، 512×512.</p>')
for fn, title, desc in PROPS:
    out.append(card(fn, title, 'غرض واحد · 512×512 · شفاف', prompt_prop(desc),
                    'ok' if fn in _prop_ok else 'miss', cid()))

out.append('<h2 id="album">٨) الألبوم</h2>')
out.append('<p>الصور التي تظهر في شاشة الذكريات. غير شفافة، مربّعة.</p>')
for fn, title, desc in ALBUM:
    _ap = '/downloads/layla/assets/' + fn
    if _os.path.exists(_ap):
        from PIL import Image as _Im
        with _Im.open(_ap) as _i:
            _aw, _ah = _i.size
        out.append(card(fn, title, 'مربّعة · %d×%d · بلا شفافية' % (_aw, _ah), prompt_album(desc), 'ok', cid()))
    else:
        out.append(card(fn, title, 'مربّعة · 768×768 · بلا شفافية', prompt_album(desc), 'miss', cid()))

names = []
for c in CHARS:
    names.append('%s: %s' % (c['key'], ', '.join('%s_%s.png' % (c['key'], p[0]) for p in c['poses'])))
names.append('bg: ' + ', '.join(b[0] for b in BGS))
names.append('obj: ' + ', '.join(p[0] for p in PROPS))
names.append('album: ' + ', '.join(a[0] for a in ALBUM))
out.append('<h2 id="files">٩) كل الأسماء — للنسخ</h2>')
out.append('<div class="card"><div class="promptwrap"><button class="copy" data-t="pnames">نسخ</button>'
           '<pre id="pnames">%s</pre></div></div>' % html.escape('\n'.join(names)))

out.append('''<h2 id="never">١٠) ما لا يفعله الكود أبداً</h2>
<div class="note ok"><ul>
<li><b>القصّ ليس رسماً.</b> سكربت القصّ يفعل ثلاثة أشياء فقط: يفتح الصورة، يفرّغ الخلفية الرمادية (مفتاح لوني)، ويقصّ حول الشكل مع تنعيم حافة ١–٢ بكسل. لا يعيد التلوين، ولا يحدّد الخطوط، ولا يرسم، ولا يضيف أي شيء.</li>
<li><b>لا وجه يُرسم بالكود.</b> لا في الشخصيات ولا في الدمى: لا عيون، لا فم، لا أزرار. الشاشة ترسم الصور كما هي، وإن غابت الصورة ترسم مربّعاً منقّطاً باسم الملف.</li>
<li><b>لا إضافة ملامح إلى أي صورة تأتي منك.</b> ما ترسله يُعرض كما هو، مصغّراً عند الحاجة، بنسبته الأصلية.</li>
<li>الكود يرسم فقط: المطر، الماء، الضباب، النار، الإضاءة، الظل التماسي، والواجهة العربية.</li>
</ul></div>
''')
out.append('''<h2 id="voices">١١) الأصوات</h2>
<p>لا موسيقى في اللعبة إطلاقاً. الصوت كله يُصنع بالكود: المطر، الريح، الدلو، الكوب، خطوة في الطين، صمت. الاستثناء الوحيد أسطر منطوقة قصيرة، بصوت هادئ ومسجّل مرة واحدة لكل شخصية.</p>
<ul>
<li><b>يوسف:</b> «يلا يا سلمى…» — «أنا مش خايف.»</li>
<li><b>سلمى:</b> «ليلى بردانة.» — «بدّي بيت فيه شبّاك.»</li>
<li><b>الجدة:</b> «الله يرحمك يا ابني.» (بصوت خافت، دعاء لا خطبة)</li>
<li><b>أحمد:</b> «المي وصلت!» — «تعا نعبّي قبل ما يخلص.»</li>
<li><b>أبو سعيد:</b> «خذ كوب… الدنيا برد.»</li>
</ul>
<p class="meta">كل سطر يُسجَّل منفرداً، بلا خلفية، بلا مؤثرات، ثم يُشغَّل داخل اللعبة بمستوى منخفض.</p>

<footer>ليلة المطر — قائمة الصور · صورة واحدة لكل وضع · الشفافية نعم، والملامح لا.</footer>
</main>
<script>
document.querySelectorAll('.copy').forEach(function(b){
  b.onclick=function(){
    var t=document.getElementById(b.dataset.t);
    var txt=t.textContent;
    var done=function(){b.classList.add('ok');b.textContent='تم النسخ';
      setTimeout(function(){b.classList.remove('ok');b.textContent='نسخ البرومبت';},1400);};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done,done);}
    else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();
      try{document.execCommand('copy');}catch(e){}document.body.removeChild(ta);done();}
  };
});
</script>
</body>
</html>''')

open('/downloads/layla/assets.html','w',encoding='utf-8').write('\n'.join(out))
print('written', os.path.getsize('/downloads/layla/assets.html')//1024, 'KB')
print('\n'.join(names))


# ---- assets/manifest.json : the machine-readable list the build reads ----
from PIL import Image as _Img
_entries = []
def _dims(path):
    try:
        with _Img.open(path) as im:
            return im.size
    except Exception:
        return (None, None)
for _c in CHARS:
    for _pose, _text, _st in _c['poses']:
        _fn = '%s_%s.png' % (_c['key'], _pose)
        _p = '/downloads/layla/assets/' + _fn
        _w, _h = _dims(_p)
        _entries.append(dict(file=_fn, kind='character', character=_c['key'], pose=_pose,
                             status=_st, bytes=os.path.getsize(_p) if os.path.exists(_p) else 0,
                             w=_w, h=_h))
for _fn, _title, _st, _people, _scene, _tech in BGS:
    _p = '/downloads/layla/assets/' + _fn
    _w, _h = _dims(_p)
    _entries.append(dict(file=_fn, kind='background', status=_st,
                         bytes=os.path.getsize(_p) if os.path.exists(_p) else 0, w=_w, h=_h,
                         scale=SCALE.get(_fn)))
for _fn, _title, _desc in PROPS:
    _p = '/downloads/layla/assets/' + _fn
    _pw, _ph = _dims(_p)
    _entries.append(dict(file=_fn, kind='prop', status='ok' if os.path.exists(_p) else 'miss',
                         bytes=os.path.getsize(_p) if os.path.exists(_p) else 0, w=_pw, h=_ph))
for _fn, _title, _desc in ALBUM:
    _p = '/downloads/layla/assets/' + _fn
    _aw, _ah = _dims(_p)
    _entries.append(dict(file=_fn, kind='album', status='ok' if os.path.exists(_p) else 'miss',
                         bytes=os.path.getsize(_p) if os.path.exists(_p) else 0, w=_aw, h=_ah))
_doc = dict(project='layla_almatar', updated=None, rules=dict(
    women='hijab, no hair showing anywhere', faces='featureless, dolls included',
    one_pose_per_file=True, sheet_style='flat mid-grey background, cut locally',
    no_code_art='characters, backgrounds and props are images only'),
    notes=['teacher has no kneeling pose; the 4th is a crouch (teacher_crouch.png)',
           'the nurse is the man in the sprite sheet, per the book (الممرض, day 4 line). The woman in hijab in bg_medical_point is a patient waiting, never the nurse: do not give her the nurse dialogue and do not describe her as the nurse anywhere.',
           'day 4 places the male nurse sprite at the table outside the tent, not in the tent doorway, so he never stands where the patient is standing.',
           'sprites are edge de-matted: partially transparent edge pixels take the nearest solid pixel colour so no grey halo shows on dark backgrounds. Alpha and every solid pixel are unchanged.',
           'bg_medical_point carries no symbol on the canvas, deliberately: no crescent, no cross, no emblem of any kind. The tent is plain white. Do not ask for a marked tent and do not add one later.',
           'day 5 shock: compose from bg_mud_morning with the Abu Saed tent out of frame + obj_cup_blue on the ground, no characters. No separate background will be made for it - do not ask for one.',
           'obj_jerrycan is dropped, not missing: bg_mud_morning already has a blue plastic jerrycan painted in at right of centre and the tent interior carries one too, so a separate jerrycan sprite would put a second one in the same frame. Do not generate it.',
           'obj_bucket_yellow stays and is not the same object as the bucket in bg_mud_morning: that one is a galvanised metal bucket standing in the puddles, this one is the bright yellow plastic bucket Ahmed carries. Keep them apart in any scene that uses both.',
           'face check before a sheet is cut: every head is looked at at native pixels (build/nativecheck.py). A sheet is rejected if any face carries eyes, lids, a nose or a mouth, in sleeping, kneeling and back-turned poses too. Do not judge heads from a smoothed upscale - it invents lines that are not in the pixels.',
           'nurse_idle.png and nurse_kneel.png are the two sprites that fail the face check: nurse_idle has a drawn mouth, nurse_kneel a drawn nose and mouth. Every other sprite passes, including the whole grandmother and Abusaed sets. The nurse row needs one regeneration.',
           'known-bad, file kept on purpose: nurse_idle.png, nurse_kneel.png and grandma_sleep.png are marked redo. The rejected files stay in place until their replacements are cut, so nothing falls back to a missing file or to a placeholder; do not delete them and do not cut a new row over them until the new sheet has passed the native-pixel face check.',
           'obj_chalkboard is dropped, not missing: bg_school_tent already has a worn chalkboard on a wooden easel painted in, and the board only ever appears in that tent. Do not generate it.',
           'obj_lantern is dropped, not missing: bg_tent already has a lit kerosene lantern hanging from the centre pole and bg_tent_exterior_night carries one at the entrance. The beat where the lantern nearly goes out is the painted lantern plus the code light, not a separate sprite. Do not generate it.',
           'bg_road prompt edited: no hand cart is painted into it. The cart the family loads is obj_cart in front of the background, so a second cart in the painting would double it.',
           'bg_tent_exterior_night prompt edited: two bare wooden stakes and no rope between them. The rope that snaps in the first day is obj_rope_stake in front, so the painting must not show a rope already tied there.',
           'obj_blanket stays even though bg_tent has a blanket on the bed: the blanket is handed to Abu Saed and lifted off Salma in the morning, so it has to exist away from that bed.',
           'obj_aid_box stays even though bg_aid_queue has boxes in the truck bed: those are stacked and distant, while the story box is carried to the tent and opened there.',
           'scale is per background, not one global number with exceptions: every background entry in this manifest carries scale.ppm (pixels per metre at the plane characters stand on), scale.ppm_far (the same deeper in the image, for walking back), scale.ground_y (the y a pair of feet sits on) and scale.ref (the object or figure in that image the number came from). The medical point runs at about 115 px/m against the mid-ground 222. A background that has not arrived has no scale: measure it from something painted into it when it lands.',
           'obj_drawing.png came back as a blank creased sheet with no crayon marks on it, measured at zero pixels above 40 saturation against 48-65 percent on the bread, the aid box and the notebook. It is kept as it is: a blank sheet is the paper Yousef finds before he draws (book line 136). The drawn sheet is NOT a separate file: alb_salma_drawing.jpg is one full-frame square of the creased sheet with the drawing on it, and the same file is used both as the album frame and as the drawn paper in scene (lines 142 and 172). Do not ask for a second drawing.',
           'bg_tent_exterior_night carries a washing line on two of its own posts to the right of the tent, well clear of the canvas, so it is not the tent own guy-rope and the background is not rejected over it. The rope that snaps on the first day is obj_rope_stake placed in front, so a player can tell them apart by position.',
           'bg_road stays as it is, with its painted walkers: no empty version is coming. The walkers occupy x 400-680, y 292-482. A 1.55 m character at 180 px/m with feet on the ground line 640 reaches up to y 361, so anywhere left of about x 700 they are drawn over the walkers and read as part of the crowd. HARD LIMIT for the day 6 beat: every character on this background stays at x 900 or further right, where the crowd is out of frame. Scene data must not place anyone below x 900 on bg_road; if a beat needs a figure further left, the beat changes, not the art.',
           'the pen card was dropped and the album ships five cards. It came back as a realistic still-life with no line work, unlike the other five. I tried the programmatic restyle: posterising to 10 tones with a drawn outline turned it into a brown smear, and a gentler pass at 24 tones with a light outline kept the subject but still reads as a filtered photograph, not as the painted line work of the mug frame. Both comparisons were shown. The delivered file stays on disk in the parent downloads folder and is not in assets; it can be restored in one edit if the user ever paints a matching one.',
           'bg_water_point has a painted queue along the concrete channel on the right, occupying x 500-1066 and y 178-420, with the tank and tap at x 380-560. A character at 180 px/m with feet at the ground line 600 reaches up to y 320, so anywhere at x 640 or further right they are drawn over the queue and read as standing in it; left of x 640 the near mud is clear. The tap itself is clear, so filling a bucket beside the tank works without covering anyone.',
           'album frames arrived at 1024x1024 and alb_old_photo.jpg at 1254x1254, larger than the 768 the prompts asked for; the page and the manifest record the real size and the engine draws them scaled down, never up.',
           'alb_father_pen.jpg was rejected and is not on disk: it came back as a realistic still-life with no line work and does not sit with the other five. Do not cut it and do not build the album from it. A rewritten prompt naming the mug frame as the style target is with the user.',
           'alb_salma_drawing.jpg is both the album frame and the drawn paper used in scene: one file, drawn uncut at its own full frame, per the decision that the album frame and the drawn sheet are the same drawing.',
           'the six-object grey sheet the user generated before the stop reached him is spare and unused. It is not cut and the album is not built from it.',
           'no scene may reference nurse_idle.png, nurse_kneel.png or grandma_sleep.png while they are marked redo. build/guard.py holds a QUARANTINE list and the build runs it over the scene data it is about to publish, refusing to write the manifest if any scene names one of them, so they are unreachable from scene data and not only greyed on this page. The files stay on disk so nothing falls back to a placeholder or a dotted box.'],
    scenes=[dict(day=4, beat='the medical point',
                 background='bg_medical_point',
                 rule='plain white tent, no emblem on the canvas at all. The woman in hijab in this background is a patient, not the nurse. The nurse is the male sprite, placed at the table outside, never in the tent doorway. The sprite used is nurse_write.png; nurse_idle.png and nurse_kneel.png are rejected and quarantined. Beat happens outside at the table, no interior scene.'),
            dict(day=6, beat='the road out',
                 background='bg_road',
                 rule='no character below x 900: the painted walkers occupy x 400-680 and anyone further left is drawn over them and reads as part of the crowd. Family walks out in the right foreground only.'),
            dict(day=5, beat='the empty place',
                 background='bg_mud_morning', props=['obj_cup_blue'],
                 rule='no characters in frame; the tent must be out of frame; the cup is the only thing left'),
            dict(day='title', beat='title screen',
                 background='composed from an existing background, no new image',
                 rule='pick from 2-3 existing backgrounds before building; never generate a new one')],
    count=len(_entries), assets=_entries)

import guard
guard.check(_doc.get('scenes', []), 'manifest.scenes')
json.dump(_doc, open('/downloads/layla/assets/manifest.json', 'w'), indent=1, ensure_ascii=False)
print('manifest.json:', len(_entries), 'entries')
