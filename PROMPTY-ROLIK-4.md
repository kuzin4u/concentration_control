# Промпты — ролик 4 «Эпицентр»

К сценарию [ROLIK-4-EPITSENTR.md](ROLIK-4-EPITSENTR.md). Шесть эталонных кадров и тринадцать шотов движения.

**Линия стиля:** тёплая. Весь ролик — тело и практика, холодной линии в выпуске нет.

**Единство героини:** лицо не описывается текстом, передаётся эталоном `KADR-01-geroinya-ref.jpg` через `image_input`. Так сделано во всех кадрах, где видно лицо.

**Общий негатив для всех кадров:**

```
text, watermark, logo, distorted anatomy, extra fingers, deformed face, oversaturated, cartoon, illustration, low quality, blurry, duplicate person
```

**Параметры:** `seedream-5-pro`, 2K, соотношение 9:16, 18 ₽ за кадр. Перед запуском — `lab_quote`, `max_cost_rub` равен котировке.

---

## Эталонные кадры

### KADR-4-01. Боль в органе — сцена 0

Файл: `KADR-4-01-bol-v-organe.jpg` · `image_input`: `KADR-01-geroinya-ref.jpg`

```
Woman in her early forties, dark hair tied back, plain neutral t-shirt, sitting still with eyes closed, head slightly lowered, fingertips resting near her temple. Semi-transparent anatomical rendering of her head in three-quarter profile: a diffuse amber glow spread evenly across the entire skull with no centre, no bright spot, uniformly dispersed like mist inside the head. Dark neutral background. Warm golden amber glow from within, soft enveloping light, intimate close framing, cinematic, photorealistic, anatomical glow
```

---

### KADR-4-02. Внимание на орган целиком — сцена 1

Файл: `KADR-4-02-organ-tselikom.jpg` · `image_input`: `KADR-01-geroinya-ref.jpg`

```
Same woman, same pose, eyes closed, calm relaxed face. Semi-transparent head in three-quarter profile: the amber glow now even and steady, covering the whole head region as one calm continuous field, smooth and unhurried, still without a centre. Soft breathing stillness. Dark neutral background. Warm golden amber glow from within, soft enveloping light, intimate close framing, cinematic, photorealistic, anatomical glow
```

---

### KADR-4-03. Сужение фокуса — сцена 2

Файл: `KADR-4-03-suzhenie.jpg`

```
Semi-transparent human head in three-quarter profile against darkness, no face details visible, anatomical glow only. The amber light contracts inward: concentric rings of glow drawing toward the centre of the temple region, the outer edges of the head fading to deep shadow, the remaining light denser and more compressed toward the middle. Clear inward motion of light. Warm golden amber glow from within, soft enveloping light, cinematic, photorealistic, anatomical glow
```

---

### KADR-4-04. Эпицентр — сцена 3

Файл: `KADR-4-04-epitsentr.jpg`

```
Semi-transparent human head in three-quarter profile, almost entirely in darkness, only a single dense point of concentrated amber light glowing in the temple region, small and sharply defined, the size of a coin, with a faint halo fading quickly into black. Everything around it dark and quiet. Maximum contrast between the single point and the surrounding darkness. Warm golden amber glow from within, cinematic, photorealistic, anatomical glow
```

---

### KADR-4-05. Долгий выдох и задержка — сцены 4 и 5

Файл: `KADR-4-05-vydoh-zaderzhka.jpg` · `image_input`: `KADR-01-geroinya-ref.jpg`

```
Same woman seen from the front, eyes closed, shoulders dropped, chest visibly lowered at the end of a long exhale, body completely still as if holding on empty lungs. Semi-transparent chest and head: a single dense point of amber light in the temple region burning at its brightest, noticeably more intense than anything else in frame. Deep quiet stillness. Dark neutral background. Warm golden amber glow from within, soft enveloping light, intimate close framing, cinematic, photorealistic, anatomical glow
```

---

### KADR-4-06. Расслабление снаружи внутрь — сцены 6 и 7

Файл: `KADR-4-06-rasslablenie.jpg` · `image_input`: `KADR-01-geroinya-ref.jpg`

```
Same woman, eyes closed, face completely relaxed, jaw loose, forehead smooth. Semi-transparent head in three-quarter profile: warm amber light entering from the outer edges of the head region — forehead, temple, back of the skull, jaw muscles — flowing inward as soft waves toward a single point of light at the centre, the surrounding muscles visibly releasing as the warmth passes through them. Motion of light directed from outside toward the centre. Warm golden amber glow from within, soft enveloping light, intimate close framing, cinematic, photorealistic, anatomical glow
```

---

## Шоты движения

`grom-h3-ultra`, image-to-video от соответствующего эталонного кадра, 5 секунд, 16 ₽ за шот. Тринадцать шотов — 208 ₽.

| Шот | Источник | Сцена | Промпт движения |
|---|---|---|---|
| S0A | KADR-4-01 | 0 | `the diffuse glow inside the head pulses faintly and unevenly, her chest rises and falls slowly, camera holds still, very slow push in` |
| S1A | KADR-4-02 | 1 | `the uneven glow settles into one calm even field across the whole head, breathing slows and deepens, camera static` |
| S2A | KADR-4-03 | 2 | `the amber glow contracts inward, concentric rings drawing toward the temple, outer edges fading into darkness, slow continuous inward motion, camera static` |
| S2B | KADR-4-03 | 2 | `the contraction continues, the light becoming denser and smaller, the surrounding head almost completely dark, slow push in toward the remaining light` |
| S3A | KADR-4-04 | 3 | `a single dense point of light emerges and sharpens out of the fading glow, steady and still, faint halo settling around it, camera slowly pushes in` |
| S3B | KADR-4-04 | 3 | `the point of light holds absolutely steady in the darkness, breathing almost imperceptible, camera static` |
| S4A | KADR-4-05 | 4 | `her chest lowers slowly through a long exhale, shoulders dropping, the point of light in the temple growing brighter as the exhale continues, camera static` |
| S4B | KADR-4-05 | 4 | `all movement stops completely on empty lungs, the body perfectly still, the point of light at its most intense, nothing in the frame moves, camera static` |
| S5A | KADR-4-05 | 5 | `breathing resumes gently, chest rising again, the point of light remaining in place and slightly dimming to a steady level, camera static` |
| S6A | KADR-4-04 | 6 | `the point of light intensifies again to maximum as concentration returns, surroundings dark, camera slowly pushes in` |
| S6B | KADR-4-06 | 6 | `warm light enters from the outer edges of the head — forehead, temple, back of skull, jaw — soft waves beginning to move inward, her face releasing, camera static` |
| S6C | KADR-4-06 | 6 | `the warm waves continue inward through the surrounding muscles and reach the central point, the whole region softening, camera static` |
| S6D | KADR-4-06 | 6 | `the light contracts inward once more, beginning the next cycle, slow continuous inward motion, camera static` |

**Финал, сцена 7.** Отдельного кадра под неё в смете нет: в сценарии шесть кадров. Финал собирается из `KADR-4-04` — точка в темноте, шот `S3B`, — но в сценарии написано «точка под ладонью». Ладонь в кадре требует седьмого эталона, это ещё 18 ₽ и один шот 16 ₽. Скажете — добавлю; иначе финал идёт без ладони.

---

## Порядок запуска

1. `lab_quote` на каждый кадр, `max_cost_rub` равен котировке.
2. Шесть кадров `seedream-5-pro`, 2K, 9:16. Проверить лицо на кадрах с `image_input`.
3. `lab_quote` и генерация тринадцати шотов `grom-h3-ultra` от утверждённых кадров.
4. Проверить каждый шот: направление движения света должно совпадать с шагом протокола. Сужение — внутрь, расслабление — снаружи внутрь.

**Итого:** 108 ₽ кадры, 208 ₽ шоты. 316 ₽.
