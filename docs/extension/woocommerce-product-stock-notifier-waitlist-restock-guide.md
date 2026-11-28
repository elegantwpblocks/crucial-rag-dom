---
title: "WooCommerce Product Stock Notifier: Waitlist & Restock Guide"
description: The Product Stock Notifier extension displays out-of-stock waitlist forms to capture demand and automatically emails shoppers when inventory is replenished.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-28.png
source: https://divimise.com/docs/extensions/woocommerce-product-stock-notifier-waitlist-restock-guide/
---

## Product Stock Notifier Extension

The **Product Stock Notifier** extension displays out-of-stock waitlist subscription forms to capture demand. When inventory is replenished, back-in-stock email alerts automatically notify waiting shoppers.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active with stock management enabled.
- Working store email delivery (an SMTP plugin is recommended).

### Step-by-Step Setup Guide

1. Enable **Product Stock Notifier** under **Woo Toolbox → Extensions**.
2. Open the configuration tabs (**General**, **Form**, **Messages**, **Design**, **Waitlist**).
3. Set the layout options (**Inline form** or **Popup modal**) for the single product and archive loop contexts.
4. Mark a product as out of stock in WooCommerce to verify that the waitlist button appears.
5. Manage subscriber entries under the **Waitlist** admin tab or in the WooCommerce email logs.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Product | Displays the waitlist form on out-of-stock single product pages. | On | On, Off |
| Show on Shop | Displays the waitlist trigger on out-of-stock shop grid items. | Off | On, Off |
| Product Layout | Format on single product detail pages. | Inline form | Inline form, Popup modal |
| Product Position | Placement hook on single product pages. | After stock status | After stock status, Before product summary, After price, After product summary, Custom hook, Shortcode only |
| Shop Layout | Format on shop and archive listing loops. | Popup modal | Inline form, Popup modal |
| Shop Position | Placement hook on shop loop product cards. | After product card | After product title, After price, After product card, Custom hook, Shortcode only |
| Enable Restock Popup | Displays a welcome modal to waitlisted buyers returning after a restock. | On | On, Off |
| Show Bell Icon | Displays a bell icon beside the form heading. | On | On, Off |
| Show Privacy Checkbox | Requires a consent checkbox before the waitlist form can be submitted. | Off | On, Off |

### Shortcode / Block Usage

Add the waitlist form manually to custom page layouts:

```
[woo_toolbox_stock_notifier]
```

### Troubleshooting / FAQ

- **Issue: A subscriber remains marked as Pending in the Waitlist tab.**
  *Solution:* Guest subscribers must click the email verification link sent when they sign up.
- **Issue: The waitlist form is missing on an out-of-stock item.**
  *Solution:* Make sure the product's inventory status in WooCommerce is set to **Out of stock**.
- **Issue: Back-in-stock alert emails are not sending.**
  *Solution:* Verify that Waitlist - Product back in stock is enabled under **WooCommerce → Settings → Emails**.
