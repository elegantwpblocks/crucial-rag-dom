---
title: "WooCommerce Sales Activity Counter: Recent Sales Proof Guide"
description: The Sales Activity Counter extension highlights recent product demand by showing unit sales totals over configurable time windows.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-18.png
source: https://divimise.com/docs/extensions/woocommerce-sales-activity-counter-recent-sales-proof-guide/
---

## Sales Activity Counter Extension

The **Sales Activity Counter** extension highlights recent product demand by showing unit sales totals over configurable time windows. It reassures shoppers that products are popular and currently selling.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active with completed or processing order history.

### Step-by-Step Setup Guide

1. Turn on **Sales Activity Counter** under **Woo Toolbox → Extensions**.
2. Define the display positions for in-stock and out-of-stock items.
3. Set the calculation time window (for example, 24 hours or 7 days) and the minimum sales threshold.
4. Select the order statuses to include (Processing, Completed, On-hold).
5. Save your settings and review the sales counts on active product pages.

### Configuration Settings Reference

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show in Stock | Displays the sales counter on available in-stock items. | On | On, Off |
| Show out of Stock | Displays the sales counter on sold-out products. | On | On, Off |
| Display Position | Placement relative to the Add to Cart button on product pages. | After add to cart button | Before add to cart button, After add to cart button, Custom hook, Shortcode only |
| Time Window | Time period used to aggregate recent sales numbers. | 10 hours | Custom number + minutes, hours, days |
| Min Quantity | Minimum items sold required before the counter displays. | 1 | Numeric Input |
| Show Fire Icon | Displays a fire icon beside the counter text. | Off | On, Off |
| Include Processing | Counts units from orders in Processing status. | On | On, Off |
| Include Completed | Counts units from orders in Completed status. | On | On, Off |
| Include on Hold | Counts units from orders in On-hold status. | Off | On, Off |
| Cache Duration | Time the sales calculation is cached before refreshing (in seconds). | 300 | Range: 60–86400 |

### Shortcode / Block Usage

Place the sales counter in builder elements:

```
[woo_toolbox_sales_activity_counter]
```

Target a specific product explicitly:

```
[woo_toolbox_sales_activity_counter product_id="123"]
```

### Troubleshooting / FAQ

- **Issue: The sales counter is hidden on the product page.**
  *Solution:* The counter hides automatically if sales within the window are below **Minimum quantity to display**.
- **Issue: Recent orders are not reflected in the counter.**
  *Solution:* Verify that the order statuses match your included settings (**Processing**, **Completed**). Clear the cache or lower **Cache duration**.
