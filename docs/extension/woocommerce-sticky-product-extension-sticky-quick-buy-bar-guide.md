---
title: "WooCommerce Sticky Product Extension: Sticky Quick-Buy Bar Guide"
description: The Sticky Product extension displays a persistent bar fixed at the bottom of single product screens as shoppers scroll, keeping the thumbnail, price, and purchase buttons in view.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-8.png
source: https://divimise.com/docs/extensions/woocommerce-sticky-product-extension-sticky-quick-buy-bar-guide/
---

## Sticky Product Extension

The **Sticky Product** extension displays a persistent bar fixed at the bottom of single product screens as users scroll down. It keeps the product thumbnail, pricing, and purchase buttons in view at all times.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active on your store.
- Buy Now extension enabled (if you use the Buy Now button feature).

### Step-by-Step Setup Guide

1. Enable **Sticky Product** in **Woo Toolbox → Extensions**.
2. Choose the device availability toggles (desktop / mobile).
3. Select the trigger condition (**Percentage scrolled**, **Add to cart leaves view**, or **Always visible**).
4. Customize the button labels, thumbnail size, and colors in the Content and Design tabs.
5. Scroll the product page on the frontend to verify the smooth bottom bar transition.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Desktop | Displays the sticky bar on desktop screens (768px+). | On | On, Off |
| Show on Mobile | Displays the sticky bar on mobile screens (<768px). | On | On, Off |
| When to show | Scroll trigger condition for displaying the bar. | After scrolling past percentage | After scrolling past percentage, After add to cart leaves view, Always visible |
| Scroll Trigger | Percentage of page scroll required before the bar appears. | 16 | Range: 0–100 |
| Hide at Bottom | Hides the sticky bar when the shopper reaches the page footer. | On | On, Off |
| Show out of stock | Displays the sticky bar even on out-of-stock items. | Off | On, Off |
| Show Image | Displays the product thumbnail in the bar. | On | On, Off |
| Show Title | Displays the product title link in the bar. | On | On, Off |
| Show Price | Displays the live product price in the bar. | On | On, Off |
| Show add to cart | Displays the Add to Cart button in the bar. | On | On, Off |
| Show Buy Now | Displays the Buy Now direct checkout button in the bar. | On | On, Off |
| z-index | Stacking order depth so the bar stays above other fixed site headers. | 999 | Range: 1–99999 |

### Shortcode / Block Usage

The sticky bar displays automatically based on the scroll triggers on product pages.

### Troubleshooting / FAQ

- **Issue: The sticky bar appears behind the store navigation header or a chat widget.**
  *Solution:* Increase the **Z-index** value in the Design settings tab.
- **Issue: The Buy Now button is missing inside the sticky bar.**
  *Solution:* Make sure the separate **Buy Now** extension is enabled in Woo Toolbox.
