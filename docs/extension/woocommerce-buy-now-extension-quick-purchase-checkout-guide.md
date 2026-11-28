---
title: "WooCommerce Buy Now Extension: Quick-Purchase & Checkout Guide"
description: The Buy Now extension adds a direct purchase button to product pages and store archives, bypassing unnecessary steps.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-55.png
source: https://divimise.com/docs/extensions/woocommerce-buy-now-extension-quick-purchase-checkout-guide/
---

## Buy Now Extension

The **Buy Now** extension adds a direct purchase button to product pages and store archives, bypassing unnecessary steps. It immediately redirects buyers to checkout or cart, significantly reducing cart abandonment and speeding up sales.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active on your WordPress store.
- PHP version 7.4 or higher recommended.

### Step-by-Step Setup Guide

1. Go to **Woo Toolbox → Extensions** in your WordPress dashboard, locate **Buy Now** and toggle it to **Active**.
2. Click settings to configure the single product and shop page button display options.
3. Set the preferred button position, label text, and redirect behavior.
4. Test the purchase flow on a product page to confirm the direct redirect to checkout.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Single | Controls whether the Buy Now button appears on single product pages. | On | On, Off |
| Show on Shop | Controls whether Buy Now appears on shop and category grid listing pages (simple products only). | Off | On, Off |
| Single Position | Placement relative to product details and add to cart elements. | After Add to Cart button | Before Add to Cart button, After Add to Cart button, Before quantity input, After quantity input, Replace Add to Cart button |
| Button Label | Sets the custom button text displayed to customers. | Buy Now | Text Input |
| Redirect to | Specifies the target page after clicking the Buy Now button. | Checkout page | Checkout page, Cart page |
| Clear Cart | Clears existing items from the cart before adding the Buy Now product. | On | On, Off |

> **Tip:** For high-converting single-product promotions or landing pages, set **Single Product Button Position** to **Replace Add to Cart button** and **Redirect After Click** to **Checkout page**.

### Shortcode / Block Usage

The Buy Now button hooks into standard WooCommerce layout actions automatically. Ensure simple products are published for shop grid compatibility.

### Troubleshooting / FAQ

- **Issue: The Buy Now button is missing on shop pages.**
  *Solution:* Enable **Show on shop and archive pages** in the settings. Note that shop page display applies to simple products only.
- **Issue: The cart keeps existing items when clicking Buy Now.**
  *Solution:* Enable the **Clear Existing Cart** (`clear_cart`) option to flush previous items upon clicking.
- **Issue: The redirect sends shoppers to the cart instead of checkout.**
  *Solution:* Change **Redirect After Click** (`redirect_to`) to **Checkout page**.
