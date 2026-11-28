---
title: "WooCommerce Free Shipping Threshold Bar: Setup & Customization Guide"
description: The Free Shipping Threshold extension displays an interactive progress bar showing shoppers how much more they need to spend to qualify for free shipping.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-49.png
source: https://divimise.com/docs/extensions/woocommerce-free-shipping-threshold-bar-setup-customization-guide/
---

## Free Shipping Threshold Extension

The **Free Shipping Threshold** extension displays an interactive progress bar showing shoppers how much more they need to spend to qualify for free shipping. It helps increase average order value (AOV) by giving shoppers a clear monetary goal across product, cart, and checkout pages.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active on your WordPress store.
- At least one WooCommerce Free Shipping method configured in **WooCommerce → Settings → Shipping** (when using Auto mode).

### Step-by-Step Setup Guide

1. Configure WooCommerce Free Shipping under **WooCommerce → Settings → Shipping** with a Minimum Order Amount.
2. Navigate to **Woo Toolbox → Extensions** and activate **Free Shipping Threshold**.
3. Click the settings icon on the extension card to access the **General**, **Messages**, and **Design** tabs.
4. Choose the **Threshold source** (**Auto from WooCommerce zones** or **Manual amount**).
5. Select the display locations (product page, cart page, checkout page) and save your changes.

### Configuration Settings Reference

#### General Settings Tab

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Threshold Source | Determines how the free shipping target amount is calculated. | Auto from WooCommerce zones | Auto from WooCommerce zones, Manual amount |
| Manual Amount | Manual target threshold amount (used when the source is Manual amount). | 0 | Numeric Input |
| Show on Product | Displays the progress bar on single product pages. | On | On, Off |
| Show on Cart | Displays the progress bar in the cart totals area. | On | On, Off |
| Show on Checkout | Displays the progress bar above the checkout form. | On | On, Off |
| Hide When Empty | Hides the bar when the customer's cart has no items. | On | On, Off |
| Show on Mobile | Enables display on mobile and tablet screens. | On | On, Off |

#### Messages Settings Tab

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Progress Message | Message text while the threshold is not yet met. Supports dynamic tags: `{remaining}`, `{threshold}`, `{percent}`, `{subtotal}`. | Only {remaining} away from free shipping | Text Input |
| Success Message | Message text shown once the threshold is met or exceeded. | You qualify for free shipping! | Text Input |
| Show Goal Amount | Displays the minimum goal beside the message (for example, "Goal $50.00"). | On | On, Off |
| Show Percentage | Appends the progress percentage in parentheses. | Off | On, Off |
| Show Progress Bar | Toggles the visual progress bar. | On | On, Off |

> **Warning:** Make sure dynamic message tags like `{remaining}` and `{threshold}` are spelled correctly and wrapped in curly braces. Otherwise, the raw text will be displayed.

### Shortcode / Block Usage

The Free Shipping Threshold bar displays automatically at the configured hooks on product, cart, and checkout pages.

Message template example using dynamic tags:

```
Only {remaining} away from free shipping! Add more items to reach {threshold}.
```

### Troubleshooting / FAQ

- **Issue: The progress bar is not showing anywhere.**
  *Solution:* Check that the extension is active, that the threshold value is greater than zero, and that **Hide when cart is empty** is not suppressing the display for empty carts.
- **Issue: An incorrect threshold amount is shown in Auto mode.**
  *Solution:* Check **WooCommerce → Settings → Shipping** to make sure the free shipping minimum order amount is set for the customer's zone.
- **Issue: The bar is hidden on mobile devices.**
  *Solution:* Toggle **Show on mobile** to On in the General settings.
