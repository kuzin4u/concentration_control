# Image-to-Video: 18 промптов для рилса «Тело как единая система»

Формат: **9:16, вертикаль**. Общий хронометраж монтажа: **~66 сек**.
Модель-ориентир: **Kling 2.5 / 2.1 Master (Image-to-Video)**, альтернатива — **Google Veo 3**.

---

## 0. Универсальные настройки (одинаковые для всех 18 шотов)

| Параметр | Значение |
|---|---|
| Режим | Image-to-Video (Start Frame) |
| Соотношение сторон | 9:16 |
| Длительность генерации | 5 сек |
| Creativity / CFG | 0.3–0.4 (низкая — чтобы не ломалась анатомия) |
| Motion Strength | Low–Medium |
| Camera Control | Manual (не Auto) |
| Seed | фиксировать и записывать для каждого утверждённого шота |

### Style Suffix — дописывать в конец КАЖДОГО промпта

```
Visual style: premium cinematic science documentary, deep navy-black background,
cold cyan and teal key light, restrained warm golden accents, photorealistic medical CGI,
volumetric light, shallow depth of field, 4K detail, steady professional camera work.
Motion is slow, smooth and continuous. Anatomy stays scientifically correct and stable
throughout the shot.
```

### Negative Prompt — одинаковый для всех 18 шотов

```
text, letters, captions, watermark, logo, UI elements, morphing anatomy, distorted organs,
extra limbs, extra fingers, deformed face, changing face, identity shift, warping body,
flickering, strobing, lightning bolts, magical energy beams, healing rays, chakras,
glowing auras, fantasy particles, cartoon, anime, plastic skin, oversaturated colors,
fast camera movement, shaky camera, zoom punch, jump cut, duplicated subject
```

> **GPTunnel / Grom H3 Ultra:** отдельного поля negative prompt у модели нет — проверено через `lab_get_model`. Негатив сворачивается в конец самого промпта строкой `Avoid: ...` через точку с запятой.

> **Правило проекта:** золотое свечение — художественный приём, а не изображение «энергии, идущей по органам». Никаких лучей, исцеляющих потоков и обещаний восстановления.

---

## 1. СЦЕНА 01 — Человек и внутренний мир (референс: кадр 01)

### Шот 01A — Вход в кадр
**Монтаж:** 0:00 → 0:04 · **In/Out генерации:** 0.5–4.5 сек

```
The woman sits perfectly still with closed eyes. Her chest rises and falls once in a slow,
natural breath. Her eyelids remain closed; micro-movements of facial muscles only.
Inside her semi-transparent chest the heart contracts twice in a calm, realistic rhythm,
and fine vascular networks pulse faintly with cyan light.

Camera: extremely slow push-in toward the face and upper chest, moving about 10 percent closer
over the shot. No rotation, no tilt. Locked, tripod-smooth.
```

### Шот 01B — Переход к сердцу
**Монтаж:** 0:04 → 0:07.5 · **In/Out:** 0.8–4.3 сек

```
The camera descends from the woman's face to her chest. As it moves, the skin layer becomes
more transparent and the realistic human heart and lungs emerge into clear focus.
The heart beats in a steady calm rhythm. The lungs expand and contract once with the breath.
Golden rim highlights on the heart surface shift gently as the camera moves.

Camera: slow vertical descent (tilt down combined with slight dolly down), 
ending in a centered medium shot of the chest. Smooth, continuous, no acceleration.
```

### Шот 01C — Облёт торса
**Монтаж:** 0:07.5 → 0:11 · **In/Out:** 0.5–4.0 сек

```
A slow cinematic orbit around the woman's transparent upper body. The heart, lungs and
vascular tree reveal their three-dimensional depth as the viewing angle changes.
The heart continues its steady beat. Specks of light drift slowly through the dark background.
Her body and head remain motionless.

Camera: horizontal orbit around the subject, approximately 20 degrees total, left to right,
constant speed, constant distance. Subject stays centered in frame.
```

---

## 2. СЦЕНА 02 — Мозг, центр управления (референс: кадр 02)

### Шот 02A — Облёт мозга
**Монтаж:** 0:11 → 0:15 · **In/Out:** 0.5–4.5 сек

```
The anatomically accurate human brain floats motionless in dark space. Across its surface,
thousands of fine neural connections flicker with brief cyan and golden pulses, firing in
irregular natural patterns — never all at once. Synaptic points glow and fade softly.

Camera: slow orbit around the brain, roughly 25 degrees from left to right, revealing the
depth of the cortical folds. Constant speed. Brain itself does not rotate or deform.
```

### Шот 02B — Приближение к коре
**Монтаж:** 0:15 → 0:18 · **In/Out:** 1.0–4.0 сек

```
The camera glides forward toward the prefrontal and insular regions of the brain.
As it approaches, individual neural pathways resolve into visible detail and a sequence of
small golden impulses travels along them, one after another, like information being processed.
The surrounding cortex stays stable and anatomically unchanged.

Camera: slow forward dolly (push-in) toward the frontal lobe, about 30 percent closer
over the shot. No rotation. Focus pulls from the brain surface to the deeper pathways.
```

### Шот 02C — Отъезд в нейросеть
**Монтаж:** 0:18 → 0:21.5 · **In/Out:** 0.5–4.0 сек

```
The camera pulls back from the brain, revealing an immense surrounding field of glowing
neural nodes and connecting filaments extending deep into the dark background.
Tiny points of light blink across the network in slow irregular waves. Particles drift.

Camera: slow backward dolly (pull-out), the brain shrinking to roughly two-thirds of its
initial frame size. Steady, continuous, no stop.
```

---

## 3. СЦЕНА 03 — Блуждающий нерв (референс: кадр 03)

### Шот 03A — Спуск по нерву
**Монтаж:** 0:21.5 → 0:25.5 · **In/Out:** 0.5–4.5 сек

```
A semi-transparent human head and neck in three-quarter view. The brainstem glows softly.
The vagus nerve is visible as a luminous cyan pathway descending through the neck toward
the chest. A single bright impulse travels slowly down the nerve from the brainstem to the
base of the neck. The body remains completely still.

Camera: slow downward glide following the nerve, moving from the brainstem to the
clavicle level. Smooth vertical dolly, subject stays in the right third of the frame.
```

### Шот 03B — Импульс к сердцу и лёгким
**Монтаж:** 0:25.5 → 0:29 · **In/Out:** 0.8–4.3 сек

```
The vagus nerve continues into the thoracic cavity. Two luminous impulses travel along its
branches and reach the heart and the lungs. As each impulse arrives, the organ's contour
brightens softly for a moment, then returns to its base luminance. The heart beats calmly,
the lungs expand once. Anatomy stays realistic and connected.

Camera: slow push-in toward the chest cavity while descending slightly. 
Continuous motion, no rotation.
```

### Шот 03C — Ветвление к органам ЖКТ
**Монтаж:** 0:29 → 0:32.5 · **In/Out:** 0.5–4.0 сек

```
The nerve pathways branch downward toward the stomach and intestines. Fine luminous
filaments spread through the abdominal cavity in a natural anatomical pattern.
Soft cyan light travels along the branches; the digestive organs remain realistically
textured with warm golden rim light. Gentle peristaltic motion of the intestines.

Camera: slow pull-back and tilt down, revealing the full connection between the brain,
the chest and the abdomen in one continuous visual line.
```

---

## 4. СЦЕНА 04 — Органы как единая система (референс: кадр 04)

### Шот 04A — Фронтальный вход
**Монтаж:** 0:32.5 → 0:36 · **In/Out:** 0.5–4.0 сек

```
A transparent human torso seen from the front, with heart, lungs, liver, stomach, kidneys
and intestines in correct anatomical positions. The heart beats steadily at the visual center.
Blood flows visibly through the vascular tree — fine bright streams moving through arteries
and veins at realistic speed. Lungs expand and contract once.

Camera: slow push-in toward the torso, centered on the heart, about 15 percent closer.
Locked horizon, no rotation.
```

### Шот 04B — Панорама по органам
**Монтаж:** 0:36 → 0:39.5 · **In/Out:** 0.8–4.3 сек

```
The camera travels slowly downward across the transparent torso, moving from the heart and
lungs past the liver and stomach to the intestines. Each organ passes through the focal plane
with realistic texture, vascularity and subtle internal motion. Golden contour highlights
travel across the organ surfaces as the light angle changes.

Camera: smooth vertical tilt down with a slight dolly back, keeping the torso centered.
Constant speed.
```

---

## 5. СЦЕНА 05 — Клеточный уровень (референс: кадр 05)

### Шот 05A — Пролёт сквозь клетки
**Монтаж:** 0:39.5 → 0:43 · **In/Out:** 0.5–4.0 сек

```
A microscopic environment of living human cells. Translucent cell membranes drift slowly
past the camera. Inside them, mitochondria glow with warm golden light and shift gently
within the cytoplasm. Molecular structures float in the surrounding fluid with realistic
Brownian motion.

Camera: slow forward flight through the cellular environment, cells passing on both sides
of the frame. Continuous travel, shallow depth of field, no rotation.
```

### Шот 05B — ДНК
**Монтаж:** 0:43 → 0:46 · **In/Out:** 1.0–4.0 сек

```
A DNA double helix rotates slowly on its vertical axis in the background, its base pairs
catching cyan light. In the foreground a mitochondrion drifts out of focus while the focal
plane shifts smoothly back to the helix. Fine molecular particles drift through the frame.

Camera: static position with a slow focus pull from the foreground cell to the DNA helix.
Minimal camera travel. The helix rotates about 40 degrees over the shot.
```

---

## 6. СЦЕНА 06 — Практика внутреннего внимания (референс: кадр 06)

### Шот 06A — Общий план практики
**Монтаж:** 0:46 → 0:50 · **In/Out:** 0.5–4.5 сек

```
The same woman sits cross-legged with closed eyes, one hand on her chest and the other on
her abdomen. She breathes slowly and naturally — the chest and abdomen rise and fall once
over the shot. Beneath her hands a semi-transparent anatomical overlay shows the heart,
lungs and upper abdominal organs moving with the breath. Her face stays calm and unchanged.
Candle light flickers softly in the background.

Camera: very slow push-in toward the torso, about 10 percent closer. Locked, no rotation.
```

### Шот 06B — Крупный план рук
**Монтаж:** 0:50 → 0:53 · **In/Out:** 0.8–3.8 сек

```
Close shot of the woman's hands resting on her chest and abdomen. The skin beneath them is
semi-transparent, revealing the heartbeat and the slow rise of the diaphragm. Soft golden
light under the palms brightens slightly with each breath, then settles.
Fingers remain still; only breathing motion.

Camera: slow lateral drift to the right with a slight push-in. Shallow depth of field,
hands in sharp focus, background softly blurred.
```

---

## 7. СЦЕНА 07 — Дыхание и восстановление (референс: кадр 07)

### Шот 07A — Вдох
**Монтаж:** 0:53 → 0:57 · **In/Out:** 0.5–4.5 сек

```
The woman in calm side profile with closed eyes takes one slow deep breath.
A transparent anatomical overlay reveals the lungs filling with air — the alveolar structures
brighten gradually from the base upward — and the diaphragm descending. The ribcage expands
slightly. Her head and shoulders stay relaxed and still.

Camera: slow push-in toward the chest in profile, about 15 percent closer.
Steady, no rotation, locked horizon.
```

### Шот 07B — Выдох
**Монтаж:** 0:57 → 1:00 · **In/Out:** 0.8–3.8 сек

```
The woman exhales slowly. The lungs contract, the diaphragm rises, the glow inside the chest
dims gently and evenly. Fine luminous particles drift away from her in slow trailing
streams, dispersing into the dark background. Her expression softens.

Camera: slow pull-back revealing more of the shoulders and the surrounding dark space.
Continuous, no acceleration.
```

---

## 8. СЦЕНА 08 — Финал: осознанное долголетие (референс: кадр 08)

### Шот 08A — Финальный отъезд
**Монтаж:** 1:00 → 1:06 · **In/Out:** 0.3–6.3 сек (генерировать **10 сек**)

```
The same woman stands calmly in a vast dark space, full body visible, posture confident and
relaxed. A semi-transparent anatomical overlay shows her internal organs working together as
one unified biological system — the heart beating, the lungs breathing, fine luminous
pathways connecting brain, chest and abdomen. Slow luminous rings of light rotate around her
body in a wide horizontal orbit. Light rises softly from the floor.

Camera: slow continuous pull-back, the figure reducing to about half of its initial frame
height, leaving generous clean empty space at the top and bottom of the frame for titles.
Absolutely steady, ending on a near-static hold.
```

> **Важно:** именно в этом шоте держим чистый верх и низ кадра под финальную типографику.

---

## 9. Монтажная таблица

| # | Шот | Тайм-код | Длит. | Склейка |
|---|---|---|---|---|
| 1 | 01A | 0:00–0:04 | 4.0 | — |
| 2 | 01B | 0:04–0:07.5 | 3.5 | match-cut по движению вниз |
| 3 | 01C | 0:07.5–0:11 | 3.5 | прямая |
| 4 | 02A | 0:11–0:15 | 4.0 | через засветку |
| 5 | 02B | 0:15–0:18 | 3.0 | прямая |
| 6 | 02C | 0:18–0:21.5 | 3.5 | прямая |
| 7 | 03A | 0:21.5–0:25.5 | 4.0 | match-cut по импульсу |
| 8 | 03B | 0:25.5–0:29 | 3.5 | прямая |
| 9 | 03C | 0:29–0:32.5 | 3.5 | прямая |
| 10 | 04A | 0:32.5–0:36 | 3.5 | через удар сердца |
| 11 | 04B | 0:36–0:39.5 | 3.5 | прямая |
| 12 | 05A | 0:39.5–0:43 | 3.5 | через микро-зум |
| 13 | 05B | 0:43–0:46 | 3.0 | прямая |
| 14 | 06A | 0:46–0:50 | 4.0 | через затемнение |
| 15 | 06B | 0:50–0:53 | 3.0 | прямая |
| 16 | 07A | 0:53–0:57 | 4.0 | прямая |
| 17 | 07B | 0:57–1:00 | 3.0 | на выдохе |
| 18 | 08A | 1:00–1:06 | 6.0 | финал + титры |

**Итого: 1:06**

---

## 10. Звук и тайминг

- **Музыка:** медленный ambient / neo-classical, 60–70 BPM, без вокала. Точки акцента — 0:11, 0:21.5, 0:46, 1:00.
- **Диктор:** спокойный, неторопливый темп, ~2.2 слова/сек → примерно **140–150 слов** на весь ролик.
- **Паузы:** 0:00–0:02 и 1:00–1:06 — без речи, только музыка.
- **Sound design:** удар сердца (приглушённый, с 0:04), дыхание (0:53–1:00), лёгкий «цифровой» шум в сценах 02 и 05.

---

## 11. Порядок производства

1. Утвердить **кадры 01, 02, 03** (эти три задают планку всему ролику).
2. Прогнать шоты **01A, 02A, 03A** → проверить, не плывёт ли анатомия и лицо.
3. Зафиксировать **seed** удачных генераций и доснять остальные шоты сцены с ним же.
4. Для сцен 06, 07, 08 обязательно использовать кадр 01 как **Character Reference** — иначе героиня будет меняться от сцены к сцене.
5. При «морфинге» анатомии — снизить Creativity до 0.2 и сократить описание движения до одного действия.

## 12. Веб-сервисы

- Kling AI — https://app.klingai.com
- Google Veo (Flow) — https://labs.google/fx/tools/flow
- CapCut — https://www.capcut.com
