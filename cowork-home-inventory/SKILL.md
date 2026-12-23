---
name: cowork-home-inventory
name_ar: "جرد المنزل"
description: >-
  Build an insurance-grade home inventory from a folder of photos and receipts
  -- identifies items, pulls values from receipts, estimates replacement costs,
  organizes by room, and outputs the documentation an insurance claim actually
  requires. Update mode keeps it current after new purchases.
author: OneWave-AI
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - cowork
  - home
  - inventory
examples:
  - Use cowork home inventory for this task
  - Help me apply cowork home inventory to my current project
name_zh: "家庭物品保险清单"
description_ar: "ابنِ جرد منزل بمستوى التأمين من مجلد صور وإيصالات — يحدد العناصر، ويستخرج القيم من الإيصالات، ويقدّر تكاليف الاستبدال، وينظم حسب الغرفة، وينتج الوثائق التي تتطلبها مطالبة التأمين فعلاً. يحافظ وضع التحديث على حداثته بعد المشتريات الجديدة."
description_zh: >-
  根据照片和收据建立可用于保险理赔的家庭物品清单：识别物品、读取收据金额、估算重置成本、按房间归类，并支持在新购物品后更新。
examples_zh:
  - "根据这些房间照片和收据，帮我整理一份按房间分类的家庭物品清单和估值"
  - "我家新买了一台电视和一台洗衣机，把收据加进现有清单并更新重置成本"
examples_ar:
  - "استخدم جرد المنزل لهذه المهمة"
  - "ساعدني في تطبيق جرد المنزل على مشروعي الحالي"
---

# Cowork Home Inventory

Build the document everyone wishes they had after the fire, flood, or break-in: a room-by-room inventory with values and proof. Input: a folder of photos (room shots, close-ups, serial-number shots) and receipts (PDF, email exports, images). Output: a structured inventory file plus a gap list of what still needs documenting.

## Workflow

1. **Process the photos.** Identify items in each image: what it is, brand/model when visible, condition, and the room (from filename, folder structure, or visual context). Read serial numbers and model plates from close-ups. Group multiple angles of the same item.
2. **Process the receipts.** Extract item, vendor, date, and price from every receipt. Match receipts to photographed items where possible -- a matched receipt upgrades an item from "estimated" to "documented."
3. **Value the inventory.** For receipt-matched items: purchase price and date. For unmatched items: estimated replacement cost (current retail for an equivalent, via web search for significant items), clearly labeled `ESTIMATE`. Never present an estimate as a documented value.
4. **Build the inventory.** Output `home-inventory.csv` (or .xlsx via the xlsx skill) -- room, item, brand/model, serial, purchase date, purchase price, replacement estimate, documentation status, photo filename(s), receipt filename -- plus `home-inventory-summary.md`: totals by room and category, the high-value items list, and overall documented vs. estimated ratio.
5. **Gap list.** What insurance will ask for that is missing: high-value items with no receipt (jewelry, electronics, instruments -- may need appraisals or serial-number photos), rooms with no coverage, items where only a wide shot exists. Rank by value at risk. Suggest the 20-minute photo walk that closes the worst gaps.

## Rules

- Documented and estimated values never blend: every line is labeled, and the summary reports both totals separately.
- Never inflate. Replacement estimates use realistic current retail for equivalent items, not premium substitutes.
- Serial numbers are gold: capture every legible one, and put items that should have one but don't on the gap list.
- Do not catalog people, documents with financial account numbers, or anything in photos beyond the possessions themselves.
- Note policy-relevant thresholds generically ("many policies sub-limit jewelry; confirm your rider") without interpreting the user's actual policy -- unless the policy document is in the folder, in which case cite its stated limits next to the relevant categories.
- Keep the inventory file local and note in the summary that a copy belongs somewhere that survives the house (cloud drive, safe deposit).

## Update Mode

Re-run on the same folder after adding new photos/receipts: append new items, update matched ones, preserve manual edits to the CSV, and report what changed. As a quarterly Cowork scheduled task, sweep the receipts/email-export folder and deliver the diff.

## Quick Commands

- "Inventory [folder]" -- full workflow
- "What's undocumented?" -- step 5, the gap list
- "Value check [item]" -- one replacement-cost lookup
- "Update from new photos" -- update mode
