---
title: "WooCommerce Price Drop Notifier: Automated Price Alerts Guide"
description: The Price Drop Notifier extension lets shoppers subscribe to products and receive automated email alerts when prices drop.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-34.png
source: https://divimise.com/docs/extensions/woocommerce-price-drop-notifier-automated-price-alerts-guide/
---

## Price Drop Notifier Extension

The **Price Drop Notifier** extension lets shoppers subscribe to products and receive automated email alerts when prices drop. It helps re-engage interested shoppers and convert price-sensitive visitors into customers.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active with working email notifications.
- PHP version 7.4 or higher recommended.

### Step-by-Step Setup Guide

1. Navigate to **Woo Toolbox → Extensions** and activate **Price Drop Notifier**.
2. Click the settings icon to open the **General**, **Messages**, **Design**, and **Customer list** tabs.
3. Configure audience permissions (guest users vs. logged-in users).
4. Select the display position and enable the optional form fields (Target Price, Wait Until Date, Note).
5. Test the subscription form on a simple product and verify the price drop alert emails in the WooCommerce email settings.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Product | Automatically displays the subscription form on product pages. | On | On, Off |
| Show for Guests | Allows guest visitors to subscribe to price alerts. | On | On, Off |
| Show for logged in | Allows logged-in users to subscribe to price alerts. | On | On, Off |
| Display Position | Placement of the form on product detail pages. | Before add to cart form | Before add to cart form, After add to cart form, Before add to cart button, After add to cart button, After price, Before product summary, After product summary, Custom hook |
| Show Tag Icon | Displays a tag icon next to the form header title. | On | On, Off |
| Show Current Price | Displays the read-only current product price inside the form box. | On | On, Off |
| Show Expected Price | Adds an optional expected target price input field. | On | On, Off |
| Show Wait Until | Adds an optional deadline date picker field. | On | On, Off |
| Show Note | Adds an optional message field for subscriber notes. | On | On, Off |

> **Tip:** Automatic form placement applies to simple products. Use the shortcode if you need manual positioning in variable product templates.

### Shortcode / Block Usage

Insert the price drop subscription box anywhere in builder layouts:

```
[woo_toolbox_price_drop_notifier]
```

Target a specific product explicitly:

```
[woo_toolbox_price_drop_notifier product_id="123"]
```

### Troubleshooting / FAQ

- **Issue: The form appears twice on the product page.**
  *Solution:* Disable **Show on product page** if you are placing the shortcode manually inside template builders.
- **Issue: Customers are not receiving subscription confirmation emails.**
  *Solution:* Check **WooCommerce → Settings → Emails** and verify that Price Drop - Subscription confirmed is enabled.
- **Issue: The price drop alert email did not send after changing the product price.**
  *Solution:* Alerts are sent when the product price drops to or below a subscriber's expected target price. Make sure the wait-until deadline has not passed.
