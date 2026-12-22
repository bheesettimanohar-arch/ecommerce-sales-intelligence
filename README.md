# E-Commerce Sales & Profit Optimization (Business Intelligence Audit)

## Executive Summary
An audit of **5,009 e-commerce orders (2014–2017)** totaling **$2.3M in sales** to diagnose why a growing retail business suffers major profit leaks.

- **Total Sales:** $2,297,200.86 | **Total Profit:** $286,397.02 | **Overall Margin:** 12.47%
- **Primary Leak:** Discounts of **30% or more** put **$362,770 in sales** into a loss-making zone (**-$135,376 profit**).
- **Concentration:** Just **5 states drive 74%** of all discount losses, while the **Consumer** segment absorbs **53%** of the hit.

---

## 1. The Problem: High Sales ≠ High Profit
While total sales grew +29.5% in 2016 and +20.4% in 2017, overall profit margin slipped from **13.4%** (2016) back down to **12.7%** (2017).

- **Furniture** generates **32.3%** of total revenue but only **6.4%** of total profit (**2.5% margin** vs. **17.4%** for Technology and **17.0%** for Office Supplies).
- **Top Loss-Making Sub-Categories:**
  - **Tables:** $206,966 sales → **-$17,725 loss** (-8.6% margin)
  - **Bookcases:** $114,880 sales → **-$3,473 loss** (-3.0% margin)
  - **Supplies:** $46,674 sales → **-$1,189 loss** (-2.6% margin)

![YoY Growth](https://github.com/bheesettimanohar-arch/ecommerce-sales-intelligence/blob/1a60d7d666951344e50780938ef6a18e8732e22e/01_yoy_growth.png/Screenshot%202026-12-21%20114514.png)

![Furniture Share](https://github.com/bheesettimanohar-arch/ecommerce-sales-intelligence/blob/1a60d7d666951344e50780938ef6a18e8732e22e/02_furniture_category_share.png/Screenshot%202026-12-21%20115452.png)

---

## 2. Root Cause: The 30% Discount Trap
Discounts are directly eroding margins. The **30% discount level** is the exact breaking point where orders turn unprofitable overall:

- **0% Discount (Full Price):** 34.0% avg margin | **$320,988 profit** | 0% unprofitable lines
- **20% Discount:** 17.7% avg margin | **$90,337 profit**
- **30% Discount (Breaking Point):** **-11.5% avg margin** | **92% of orders lose money** | **-$10,369 profit**
- **50%–70% Discounts:** 100% of orders lose money (-$20,506 at 50%; -$40,075 at 70%)

![Discount Threshold](https://github.com/bheesettimanohar-arch/ecommerce-sales-intelligence/blob/1a60d7d666951344e50780938ef6a18e8732e22e/03_discount_erodes_profit.png/Screenshot%202026-12-21%20121003.png)


---

## 3. Geographic & Segment Concentration
The 30%+ discount losses are heavily concentrated rather than spread across the business:

- **Top Loss-Making States (5 states carry 74% of discount losses):**
  - **Texas:** $91,590 sales at 30%+ → **-$33,955 loss** (25.1% of zone loss)
  - **Ohio:** $49,481 sales at 30%+ → **-$20,227 loss** (14.9% of zone loss)
  - **Illinois:** $37,544 sales at 30%+ → **-$18,437 loss** (13.6% of zone loss)
  - **Pennsylvania:** $73,189 sales at 30%+ → **-$16,140 loss** (11.9% of zone loss)
- **Segment Impact:** The **Consumer** segment absorbs **53%** of total discount losses.

![State Losses](https://github.com/bheesettimanohar-arch/ecommerce-sales-intelligence/blob/1a60d7d666951344e50780938ef6a18e8732e22e/04_five_states_discount_losses.png/Screenshot%202026-12-21%20121938.png)

---

## 4. Recommended Actions
1. **Enforce a 20%–29% Discount Ceiling:** Set approval gates on any discount above 20%, especially for Furniture (Tables & Bookcases).
2. **Audit Top Loss-Making States:** Review regional pricing and promotional rules in Texas, Ohio, Illinois, and Pennsylvania.
3. **Protect Consumer Margins:** Replace heavy discounting in the Consumer segment with bundled offers or higher-margin Technology/Office Supplies promotions.

---

## Dataset & Tools
- **Dataset:** `SampleSuperstore.csv` (Kaggle Sample Superstore)
- **Tools:** Julius AI (Python-backed analysis & visualization), GitHub (Documentation)
