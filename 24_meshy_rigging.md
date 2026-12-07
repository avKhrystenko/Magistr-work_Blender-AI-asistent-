---
title: "Meshy Rigging — автоматичне створення скелета та прив'язка mesh"
source_url: "https://docs.meshy.ai/en/webapp/guides/3d-model/rigging"
product_url: "https://www.meshy.ai/"
version: "Meshy Web App Docs · перевірено 2026-12-01"
modules: "TOOLS"
product_id: "meshy"
tool_kind: "ai_service"
capabilities: "rigging"
checked_at: "2026-12-01"
---

# Призначення
Meshy Rigging додає скелет до humanoid або чотириногого персонажа та прив'язує mesh, щоб підготувати модель до анімації. До сервісу можна завантажити моделі з інших інструментів у підтримуваних форматах, а не лише власні генерації Meshy.

# Вимоги до вхідної моделі
Для стабільнішого автоматичного ригінгу документація рекомендує A-pose або T-pose з достатнім проміжком між кінцівками й корпусом. Для згенерованих моделей понад 300 000 faces Meshy вимагає спочатку зменшити полігональність через Remesh. Smart Rig (Beta) охоплює інші форми, наприклад creature, robot або prop, але має інші обмеження щодо бібліотеки анімації та експорту.

# Обмеження і Blender pipeline
Ріг необхідно перевірити у Blender: bone hierarchy, vertex weights, деформацію суглобів, rest pose, масштаб та орієнтацію. Для нестандартного скелета (наприклад, facial bones або tail physics) документація радить експортувати модель і виконати ручний rig у DCC-застосунку, зокрема Blender. Це хмарний AI-сервіс, а не Blender add-on.
