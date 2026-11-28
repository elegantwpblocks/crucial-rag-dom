---
title: "WooCommerce Variation Swatches: Visual Product Options Guide"
description: The Variation Swatches extension replaces standard product option dropdowns with visual swatches, including colors, images, label pills, and text buttons.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image.png
source: https://divimise.com/docs/extensions/woocommerce-variation-swatches-visual-product-options-guide/
---

## Variation Swatches Extension

The **Variation Swatches** extension replaces standard product option dropdown menus with visual swatches, including colors, images, label pills, and text buttons.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active with variable products configured.

### Step-by-Step Setup Guide

1. Activate **Variation Swatches** under **Woo Toolbox → Extensions**.
2. Navigate to **Products → Attributes** in the WordPress admin.
3. Edit or create an attribute (Color, Size, Pattern) and select a Swatch Type (**Color**, **Image**, **Label**, or **Text**).
4. Configure the term values under **Configure terms** to assign colors or upload image thumbnails.
5. Assign the attributes to variable products and generate the product variations.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Enable for Product Page | Displays visual swatches on single product pages. | On | On, Off |
| Enable for Shop Page | Displays swatches on shop and archive listing grids. | Off | On, Off |
| Auto convert dropdown to label | Automatically converts standard dropdown attributes into label swatches. | Off | On, Off |
| Disabled attribute effect | Visual style for unavailable attribute options. | Blur with cross | Blur, Blur with cross, Hide |
| Disable out of stock product | Grays out options that are out of stock. | On | On, Off |
| Enable tooltip | Displays the text title (and an optional image preview) on hover. | On | On, Off |
| Catalog Mode | Limits the shop grid to one primary attribute swatch. | Off | On, Off |

### Shortcode / Block Usage

Swatches automatically replace the standard WooCommerce variation dropdowns on single product pages and shop loops.

### Troubleshooting / FAQ

- **Issue: Dropdown menus still appear on the product page.**
  *Solution:* Make sure the attribute Swatch Type under **Products → Attributes** is changed from Default to Color, Image, Label, or Text.
- **Issue: The shop page shows too many swatch buttons.**
  *Solution:* Enable **Catalog mode** or configure **Attribute limit** in the Shop Styling settings.
