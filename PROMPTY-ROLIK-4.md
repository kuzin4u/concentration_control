# Промпты — ролик 4 «Эпицентр»

К сценарию [ROLIK-4-EPITSENTR.md](ROLIK-4-EPITSENTR.md). Восемь сцен, тринадцать шотов.

Материал двух родов. Часть кадров берётся из готовых карточек проекта Kling (`kling/upload/`), часть генерируется под сцены, которых в карточках нет. Информация из чата ChatGPT + Kling — референс, а не задание: мастер собирается по принятому сценарию.

---

## Визуальный стандарт

Взят от карточек, чтобы весь материал читался как один фильм.

| Параметр | Значение |
|---|---|
| Фон | глубокий тёмно-синий, deep navy |
| Холодный свет | бирюзовый контровой по профилю |
| Тёплые акценты | янтарные, сдержанные |
| Реализм | лицо фотореалистично, свечение — медицинская CGI, без мистики |
| Героиня | из карточек, передаётся через `image_input` на `K07-dyhanie.jpg` |

**Запрет на текст во всех промптах.** В присланном мастере Kling кириллица, нарисованная моделью, развалилась. Титры накладываются при сборке через `drawtext` по `docs/STYLE-BIBLE.md`.

**Запрет на нарастание свечения.** Тестовый шот показал: модель сама разгоняет яркость к концу, янтарь уходит в кислотный оранжевый. Во все промпты движения добавлено `glow intensity stays constant`.

---

## Откуда берётся каждая сцена

| Сцена сценария | Источник | Шоты |
|---|---|---|
| 0. Боль в органе | N1, новый кадр | 01 |
| 1. Внимание на орган целиком | N1, тот же кадр | 02 |
| 2. Сужаем фокус | N2, новый кадр | 03, 04 |
| 3. Находим эпицентр | N3, новый кадр | 05, 06 |
| 4. Долгий выдох и задержка | карточка K01 | 07, 08 |
| 5. Дыхание восстанавливаем | карточка K01 | 09 — снят тестом |
| 6. Следующий цикл и работа с точкой | N4 и N3 | 10, 11, 12 |
| 7. Финал | карточка K08 | 13 |

---

## Новые кадры

`seedream-5-pro`, 2K, 9:16, 18 ₽ за кадр, `image_input` = `K07-dyhanie.jpg` для единства героини.

**N1 — свечение разлито по всей голове.** Профиль, глаза закрыты, полупрозрачная голова, янтарное свечение ровно по всему объёму, без центра и без яркого пятна, как туман внутри черепа.

**N2 — свечение стянуто.** То же, но свечение собралось в плотную зону у виска, концентрический спад к центру, края головы уходят в тень.

**N3 — эпицентр.** Голова почти целиком в темноте, одна плотная точка янтарного света у виска размером с монету, резкая, с быстро гаснущим ореолом.

**N4 — расслабление снаружи внутрь.** Лицо полностью расслаблено, челюсть отпущена. Тёплый свет входит с краёв области — лоб, висок, затылок, жевательные мышцы — и идёт волнами к точке в центре. Направление движения света читается однозначно: снаружи к центру.

---

## Шоты

`grom-h3-ultra`, вход `first_frame`, 5 секунд, 768p, 9:16, 16 ₽ за шот.

Общий хвост всех промптов:

```
Deep navy background, teal rim light, restrained amber accents, glow intensity stays constant, soft directional light, premium medical documentary cinematography. No text, no letters, no captions, no watermark, no logo, no morphing anatomy, no identity change, no magical rays, no halo, no lotus, no oversaturation.
```

| № | Кадр | Сцена | Движение |
|---|---|---|---|
| 01 | N1 | 0 | `the diffuse glow inside the head pulses faintly and unevenly, her breathing slow, camera static` |
| 02 | N1 | 1 | `the uneven glow settles into one calm even field across the whole head, breathing deepens and slows, camera static` |
| 03 | N2 | 2 | `the glow contracts inward toward the temple, concentric rings drawing in, outer parts of the head fading to darkness, slow continuous inward motion, camera static` |
| 04 | N2 | 2 | `the contraction continues, the lit area becoming smaller and denser, very slow push in toward the remaining light` |
| 05 | N3 | 3 | `a single dense point sharpens out of the fading glow, steady and still, camera slowly pushes in` |
| 06 | N3 | 3 | `the point of light holds absolutely steady in the darkness, breathing almost imperceptible, camera static` |
| 07 | K01 | 4 | `her chest lowers slowly through a long exhale, shoulders dropping, the translucent lungs contracting naturally, camera static` |
| 08 | K01 | 4 | `all movement stops completely on empty lungs, the body perfectly still, nothing in the frame moves, camera static` |
| 09 | K01 | 5 | `breathing resumes gently, chest rising again, calm steady rhythm, camera almost static` — **снят тестом** |
| 10 | N3 | 6 | `the point of light intensifies slightly as concentration returns, surroundings dark, camera slowly pushes in` |
| 11 | N4 | 6 | `warm light enters from the outer edges of the head — forehead, temple, back of skull, jaw — soft waves beginning to move inward, her face releasing, camera static` |
| 12 | N4 | 6 | `the warm waves continue inward through the surrounding areas and reach the central point, the whole region softening, camera static` |
| 13 | K08 | 7 | `she stands still, breathing slowly, eyes open and calm, subtle rim light shifting across her shoulders, very slow push in, clean dark space above her head kept empty` |

---

## Смета

| Позиция | Количество | Цена | Сумма |
|---|---|---|---|
| Новые кадры, seedream-5-pro 2K | 4 | 18 ₽ | 72 ₽ |
| Шоты, grom-h3-ultra 768p 5 с | 13 | 16 ₽ | 208 ₽ |
| Карточки Kling | 3 использованы | — | 0 ₽ |
| **Итого** | | | **280 ₽** |

Из них уже потрачено 16 ₽ на тестовый шот 09 и 72 ₽ на четыре кадра. Остаётся 192 ₽ на двенадцать шотов.

Музыка и шумовой слой — синтезом, бесплатно, скриптами `scripts/make_bed.py` и `scripts/make_music.py`.

---

## Порядок

1. Четыре кадра — запущены.
2. Приёмка кадров: лицо, направление света, отсутствие текста и свечения-переростка.
3. Двенадцать шотов от утверждённых кадров и карточек.
4. Приёмка шотов: направление движения света должно совпадать с шагом протокола. Сужение — внутрь, расслабление — снаружи внутрь.
5. Сборка: склейка, титры через `drawtext`, озвучка, шумовой слой, музыка, мастеринг −14 LUFS.
