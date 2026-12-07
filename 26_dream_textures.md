---
title: "Dream Textures — open-source Stable Diffusion workflow для Blender"
source_url: "https://github.com/carson-katri/dream-textures"
product_url: "https://github.com/carson-katri/dream-textures"
version: "Офіційний GitHub Releases · перевірено 2026-12-01"
modules: "TOOLS"
product_id: "dream_textures"
tool_kind: "ai_blender_addon"
capabilities: "texturing"
checked_at: "2026-12-01"
---

# Призначення
Dream Textures — open-source Blender add-on, що інтегрує Stable Diffusion-процес генерації зображень у робочий простір Blender. Його можна розглядати як допоміжний AI image/texture workflow для створення візуальних матеріалів, concept images та текстурних зображень; це не еквівалент повноцінної автоматичної PBR-розгортки для кожної 3D-моделі.

# Модель роботи
Офіційні релізи описують локальну генерацію з моделями/checkpoints, а також опціональну cloud-інтеграцію DreamStudio. Для локального режиму потрібні сумісні ваги моделі та обчислювальні ресурси GPU. Залежно від платформи та збірки можуть бути потрібні окремі пакети CUDA/DirectML або ручне встановлення.

# Сумісність — важливе застереження
Сторінка релізів показує окремі збірки для Blender 4.1+ та Blender 3.6–4.0. На перевіреній сторінці не знайдено окремої офіційної збірки з прямим підтвердженням підтримки Blender 5.0. Тому не рекомендувати Dream Textures як підтверджено сумісний із Blender 5.0 без окремого тесту; позначати сумісність як непідтверджену.

# Класифікація та обмеження
Тип: Blender add-on, що використовує генеративну модель Stable Diffusion; сам add-on не є окремою foundation model. Доступність, ліцензійні умови checkpoint, вимоги до GPU та сумісність з версією Blender потрібно перевіряти окремо. Генероване зображення/texture map потребує UV-підготовки, перевірки seams, кольорового простору та матеріалу у Blender.
