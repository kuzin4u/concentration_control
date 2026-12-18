# Восемнадцать шотов из карточек Kling

Материал: восемь эталонных карточек из чата ChatGPT + Kling. Задача по чату — около 18 видеосцен, вертикаль 9:16, примерно 70 секунд, экспорт 1080 × 1920, 24 fps.

---

## Что сделано с карточками

Карточки пришли размером 3072 × 5440 с водяным знаком KlingAI в правом нижнем углу и значком AI в левом верхнем. Оба знака **обрезаны**, а не замазаны: кадр урезан на 137 пикселей сверху и 229 снизу, затем вырезан центр в пропорции 9:16 и масштабирован в 1080 × 1920. Так не осталось следов интерполяции, которые при анимации расползаются.

Потеря по ширине около восьми процентов, композиция сохранена.

Оригиналы лежат в `kling/kadry/`, подготовленные к анимации — в `kling/upload/`.

---

## Визуальный стандарт, зафиксированный в чате

| Параметр | Значение |
|---|---|
| Фон | глубокий тёмно-синий, deep navy |
| Холодный свет | бирюзовый, teal |
| Тёплые акценты | янтарные, amber |
| Свет | мягкий направленный, умеренный контраст, без ярких свечений |
| Реализм | лицо — фотореализм, органы и мозг — медицинская CGI, клетки — научная микровизуализация |
| Героиня | одна и та же женщина во всех сценах |
| Запрещено | мистика, магические лучи, ореолы, лотос, йога-символика, текст, логотипы |

Общий негатив для всех шотов:

```
text, letters, captions, subtitles, watermark, logo, morphing anatomy, extra limbs, deformed face, identity change, oversaturation, magical rays, halo, lotus, yoga symbols
```

---

## Шоты

`grom-h3-ultra`, image-to-video от карточки через вход `first_frame`, 5 секунд, 9:16.

| № | Карточка | Длит. | Промпт движения |
|---|---|---|---|
| 01 | K01 сердце и лёгкие | 5 с | `the woman breathes slowly and calmly, chest rising and falling, the translucent heart and lung overlay pulsing gently in sync, camera almost static with a very slow push in` |
| 02 | K01 сердце и лёгкие | 5 с | `the heart overlay beats steadily with a soft amber pulse travelling through the vessels, her face remains perfectly still and calm, camera static` |
| 03 | K01 сердце и лёгкие | 5 с | `slow camera drift upward from the chest overlay to her calm closed-eyed face, breathing continuous, lighting unchanged` |
| 04 | K02 мозг | 5 с | `slow orbital camera movement around the brain, cortical surface catching soft teal light, subtle amber highlights breathing slowly, no electrical effects` |
| 05 | K02 мозг | 5 с | `gentle waves of amber light travelling across selected cortical regions, slow and restrained, the brain itself still, camera slowly pushing in` |
| 06 | K02 мозг | 5 с | `slow push in toward the brainstem at the base of the brain, depth of field shifting, quiet and scientific, camera movement smooth` |
| 07 | K03 блуждающий нерв | 5 с | `a soft amber impulse travels down the vagus nerve from the brainstem through the neck toward the chest, the body still, camera static` |
| 08 | K03 блуждающий нерв | 5 с | `the impulse spreads along the fine nerve branches reaching the heart, lungs and digestive tract one after another, slow and ordered, camera static` |
| 09 | K03 блуждающий нерв | 5 с | `slow camera descent along the nerve path from head to chest, the organs lighting faintly as the camera passes, smooth continuous motion` |
| 10 | K04 органы | 5 с | `the whole torso breathes slowly, diaphragm moving, organs shifting minimally and naturally with the breath, camera static` |
| 11 | K04 органы | 5 с | `slow push in toward the centre of the torso, soft amber light settling across the organs as the breathing deepens, camera smooth` |
| 12 | K05 клетка | 5 с | `slow drift toward the cutaway cell, mitochondria glowing with a steady warm pulse, fine particles floating in the cytoplasm, shallow depth of field` |
| 13 | K05 клетка | 5 с | `the DNA helix in the background rotates very slowly while the mitochondria pulse in the foreground, scientific and restrained, camera static` |
| 14 | K06 практика | 5 с | `she sits upright and breathes slowly, one hand on her chest and one on her abdomen rising with the breath, shoulders relaxed, camera static` |
| 15 | K06 практика | 5 с | `very slow push in toward her calm face and hands, the breathing steady and unhurried, light unchanged, camera smooth` |
| 16 | K07 дыхание | 5 с | `a long slow exhale in profile, the chest lowering, the translucent lungs and diaphragm contracting naturally, camera static` |
| 17 | K07 дыхание | 5 с | `the breath settles into a quiet steady rhythm, lungs expanding and contracting gently, soft teal light along her profile, camera almost static` |
| 18 | K08 финал | 5 с | `she stands still, breathing slowly, eyes open and calm, subtle rim light shifting across her shoulders, camera very slowly pushing in, clean dark space above her head kept empty` |

Итого 90 секунд материала на 70 секунд монтажа — запас на подрезку и переходы.

---

## Стоимость

Котировки взяты в GPTunnel на 18.12.2026, скидка ключа 60 %.

| Вариант | Цена шота | 18 шотов |
|---|---|---|
| 768p | 16 ₽ | **288 ₽** |
| 1080p | 28 ₽ | **504 ₽** |

Итоговый экспорт по плану чата — 1080 × 1920. 768p придётся апскейлить при сборке, как делалось в третьем выпуске проекта.

---

## Главное замечание по готовому мастеру

В присланном тридцатисекундном мастере **надписи сгенерированы моделью и нечитаемы**. Кириллица развалилась:

| На экране | Должно быть |
|---|---|
| «начинается не с лвкарств, а с утралания вниманиеи?» | «не с лекарств, а с управления вниманием?» |
| «Мозг — центр уэвллания.» | «Мозг — центр управления.» |
| «иммунитет —диния система регуляции» | «единая система регуляции» |
| «Когда оррним выходит из режима поквииного созздаотоо уюгдний для востаноіению» | фраза не восстанавливается |
| «Регупирность.» | «Регулярность.» |

Правильно прочитались только три строки финала. Плюс в каждом кадре стоит водяной знак KlingAI.

В таком виде ролик публиковать нельзя. Правило простое и в проекте уже действует: **модель не рисует текст**. Титры накладываются при сборке через `drawtext`, шрифтом Segoe UI Bold, по параметрам из `docs/STYLE-BIBLE.md`. Поэтому во всех восемнадцати промптах стоит запрет на текст, а титры лягут поверх при монтаже.
