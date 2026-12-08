# ChatGPT Image Prompts — Face Drawing Journey

Generate each sheet in ChatGPT (DALL-E). Download, name as shown, then run `process_faces.py`.

## Rules for every prompt
- Ask for **3×3 grid** (9 drawings per sheet)
- Black outlines only, no color, no shading, pure white background
- If ChatGPT adds color → reply: *"Regenerate with black outlines only, no color fill, pure white background"*
- Download at highest quality (right-click → Save image)
- Save to: `templates-server/faces/sheets/<filename>`

---

## Sheet 1 — Face Shapes  `sheets/fj-shapes.png`
```
Coloring book page: 3x3 grid of 9 human face shape guides. Black outlines only, no color, no shading, pure white background. Face shapes: oval/egg, round/circle, square, heart, diamond, oblong/rectangle, pear/inverted-triangle, triangle, hexagon. Each shape shown as a simple face outline with proportional guidelines (eye level line, nose line, mouth line). Children's tracing practice style. Flat 2D line art, equal size cells.
```

---

## Sheet 2 — Baby Faces  `sheets/fj-baby.png`
```
Coloring book page: 3x3 grid of 9 cute baby face drawings. Black outlines only, no color, no shading, pure white background. Babies: newborn sleeping, 3-month alert baby, 6-month smiling baby, 1-year baby with one tooth, 2-year toddler, happy baby laughing, baby crying with tears, curious baby with wide eyes, baby yawning. Big round heads, chubby cheeks, tiny features. Children's tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 3 — Kids Faces  `sheets/fj-kids.png`
```
Coloring book page: 3x3 grid of 9 kids face drawings. Black outlines only, no color, no shading, pure white background. Kids: young boy smiling, young girl with pigtails, boy with freckles, girl with braids, laughing boy, shy girl, cheeky boy winking, girl with glasses, boy with cap/hat. Ages 5-12 years, simple cartoon style. Children's tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 4 — Teen Faces  `sheets/fj-teen.png`
```
Coloring book page: 3x3 grid of 9 teenage face drawings. Black outlines only, no color, no shading, pure white background. Teens: teen boy front view, teen girl front view, teen boy 3/4 angle, teen girl 3/4 angle, teen boy side profile, teen girl side profile, teen boy with glasses, teen girl with long straight hair, teen girl with curly hair. Ages 13-18 years, simple line art. Tracing practice. Flat 2D style, equal size cells.
```

---

## Sheet 5 — Male Adults  `sheets/fj-male.png`
```
Coloring book page: 3x3 grid of 9 adult male face drawings. Black outlines only, no color, no shading, pure white background. Men: short neat hair, curly hair, bald head, with glasses, athletic broad face, professional slim face, man with strong jawline, man with high cheekbones, man with round face. Ages 20-35 years, different face shapes and hair styles. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 6 — Female Adults  `sheets/fj-female.png`
```
Coloring book page: 3x3 grid of 9 adult female face drawings. Black outlines only, no color, no shading, pure white background. Women: short bob hair, long straight hair, curly hair, woman with glasses, woman with high bun, woman with ponytail, woman with bangs, woman with wavy hair, woman with side part. Ages 20-35 years, different face shapes. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 7 — Bearded Men  `sheets/fj-beard.png`
```
Coloring book page: 3x3 grid of 9 male face drawings showing different beard styles. Black outlines only, no color, no shading, pure white background. Beards: clean shaved smooth face, 5 o'clock shadow stubble, short stubble beard, neat short beard, medium full beard, long full beard, goatee, circle beard/Van Dyke, mutton chops sideburns. Same simple face base, different facial hair. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 8 — Facial Expressions  `sheets/fj-expressions.png`
```
Coloring book page: 3x3 grid of 9 facial expression drawings. Black outlines only, no color, no shading, pure white background. Expressions on the same simple round face: happy/smiling broadly, laughing with eyes closed, sad with downturned mouth, crying with tears, angry/frowning, surprised with open mouth and wide eyes, disgusted with wrinkled nose, scared/fearful with wide eyes, confused/puzzled tilted head. Children's tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 9 — Middle Aged  `sheets/fj-middle.png`
```
Coloring book page: 3x3 grid of 9 middle-aged face drawings. Black outlines only, no color, no shading, pure white background. Middle-aged (40s-50s): man with slight wrinkles and salt-pepper hair, woman with laughter lines, man with receding hairline, woman with shoulder-length hair, man with crow's feet wrinkles, woman with reading glasses, distinguished man with grey temples, mature woman with graceful lines, man with strong defined features. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 10 — Elderly Faces  `sheets/fj-elderly.png`
```
Coloring book page: 3x3 grid of 9 elderly face drawings. Black outlines only, no color, no shading, pure white background. Elderly (60s-80s): kind grandfather with deep wrinkles, strong grandmother with white hair, wise elderly man with long white beard, elderly woman with bun hair, elderly man with thick eyebrows, elderly woman with gentle smile, very old man with many wrinkles, elderly couple (man and woman side by side small), sprightly elderly person with big smile. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 11 — Side Profiles  `sheets/fj-profile.png`
```
Coloring book page: 3x3 grid of 9 face side profile drawings. Black outlines only, no color, no shading, pure white background. Side profiles: young man left profile, young woman left profile, child profile, elderly man profile with wrinkles, man with straight nose profile, man with upturned nose profile, woman with long neck profile, teen boy profile, woman with prominent cheekbones profile. All facing left. Tracing practice. Flat 2D line art, equal size cells.
```

---

## Sheet 12 — Diverse Faces  `sheets/fj-diverse.png`
```
Coloring book page: 3x3 grid of 9 diverse face drawings from different ethnicities. Black outlines only, no color, no shading, pure white background. Faces: East Asian man with straight hair, South Asian woman with bindi, African man with short curly hair, Middle Eastern man with beard, Latin woman with wavy hair, European woman with straight features, Indigenous person with strong features, Southeast Asian woman, mixed-heritage young person. Respectful and dignified cartoon style. Tracing practice. Flat 2D line art, equal size cells.
```

---

## After generating all 12 sheets → run:
```
cd templates-server
python tools/process_faces.py .
```
