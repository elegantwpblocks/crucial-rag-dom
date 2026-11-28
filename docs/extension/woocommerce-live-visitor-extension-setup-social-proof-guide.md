---
title: "WooCommerce Live Visitor Extension: Setup & Social Proof Guide"
description: The Live Visitor extension displays real-time viewing activity to shoppers on your product and store pages, creating subtle social proof and urgency.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-42.png
source: https://divimise.com/docs/extensions/woocommerce-live-visitor-extension-setup-social-proof-guide/
---

## Live Visitor Extension

The **Live Visitor** extension displays real-time viewing activity to shoppers on your product and store pages. It creates subtle social proof and urgency to increase purchase confidence across your store.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active on your WordPress site.
- PHP version 7.4 or higher recommended.

### Step-by-Step Setup Guide

1. Navigate to **Woo Toolbox → Extensions** in your WordPress admin menu, locate **Live Visitor** and toggle the extension to **Active**.
2. Click the settings icon on the extension card to open the configuration tabs (**General**, **Messages**, **Behavior**, **Design**).
3. Enable the display locations for product pages and/or shop listing pages.
4. Select your preferred element positions or choose a custom hook integration.
5. Save your settings and review the live counter on your storefront.

### Configuration Settings Reference

#### General Settings

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Product | Displays the live visitor counter on individual product detail pages. | On | On, Off |
| Show on Shop | Displays the counter on shop, category, and tag archive listings. | Off | On, Off |
| Single Position | Display placement on single product detail pages. | Before add to cart button | Before add to cart button, After add to cart button, Before product summary, After price, After product summary, After product thumbnail, Custom hook, Shortcode only |
| Custom Hook Name | Custom WordPress/WooCommerce action hook name. | Empty | Text Input |
| Hook Priority | Execution priority for the custom action hook. | 10 | Numeric Input |
| Shop Position | Display placement on archive product grid items. | After product card (before add to cart) | After product title, After price, After product card (before add to cart) |

#### Behavior & Messages Settings

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Singular Label | Text format displayed when the count equals 1. | {{visitor}} person is viewing this | Text Input (supports {{visitor}}) |
| Plural Label | Text format displayed when the count is 2 or higher. | {{visitor}} people are viewing this | Text Input (supports {{visitor}}) |
| Hide When One | Hides the counter when 1 or fewer visitors are active. | Off | On, Off |
| Show Eye Icon | Shows a small eye icon beside the message. | On | On, Off |
| Enable Live Refresh | Periodically refreshes the visitor count without a page reload. | On | On, Off |
| Refresh Interval | Interval between live background count updates (in seconds). | 20 | Range: 5–120 |
| Use Fake Counter | Simulates randomized view counts within set boundaries. | Off | On, Off |
| Min Count | Lower boundary for fake counter mode. | 1 | Numeric Input |
| Max Count | Upper boundary for fake counter mode. | 10 | Numeric Input |

> **Note:** Real visitor calculations measure unique activity over 5-minute windows and always count the current active user as at least 1 person.

### Shortcode / Block Usage

Place the counter manually on custom landing pages or page builder modules:

```
[woo_toolbox_live_visitor]
```

To display live visitor activity for a specific product:

```
[woo_toolbox_live_visitor product_id="123"]
```

### Troubleshooting / FAQ

- **Issue: Live refresh does not update viewer numbers.**
  *Solution:* Verify that **Enable live refresh** is turned On. Live updates only run on active single product pages.
- **Issue: The counter is hidden when testing on the site.**
  *Solution:* Check whether **Hide when only one visitor** is toggled On. Disable this setting to show the counter during low-traffic testing.
- **Issue: The shortcode does not display on a custom page.**
  *Solution:* Ensure the extension is enabled in Woo Toolbox and that a valid `product_id` is supplied if the shortcode is placed outside standard WooCommerce contexts.
