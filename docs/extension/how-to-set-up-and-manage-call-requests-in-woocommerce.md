---
title: How to Set Up and Manage Call Requests in WooCommerce
description: The Call Request extension adds a contact form to WooCommerce product pages, allowing shoppers to request callbacks, SMS, or WhatsApp messages.
category: extension
image: https://divimise.com/wp-content/uploads/2026/10/image-59.png
source: https://divimise.com/docs/extensions/how-to-set-up-and-manage-call-requests-in-woocommerce/
---

## Call Request Extension

The **Call Request** extension adds a contact form to WooCommerce product pages, allowing shoppers to request callbacks, SMS, or WhatsApp messages. It helps store owners turn hesitant shoppers into sales by capturing and managing leads directly within the WordPress dashboard.

### Prerequisites / Requirements

- WordPress version 5.0 or higher.
- WooCommerce active on your WordPress store.
- PHP version 7.4 or higher recommended.

### Step-by-Step Setup Guide

1. Navigate to **Woo Toolbox → Extensions** in your WordPress admin dashboard. Locate **Call Request** and toggle the extension to **Active**.
2. Click the settings icon on the **Call Request** card to open the configuration options.
3. Configure display locations (Single Product page, Shop/Archive pages) and form fields (Name, Phone, Email, Message).
4. Select the allowed contact methods (Call, SMS, WhatsApp).
5. Save your settings and verify the form appearance on the frontend product pages.

### Configuration Settings Reference

#### Display Settings

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show on Single | Shows the form on individual product pages. | On | On, Off |
| Show on Shop | Shows the form on shop and category listing pages (simple products only). | Off | On, Off |
| Single Layout | Single product display format. | form | form, popup |
| Shop Layout | Shop/archive display format. | popup | form, popup |
| Single Popup Button Text | Label on the popup trigger button for single product pages. | Request a Call | Text Input |
| Single Position | Placement of the form on the product page. | After Add to Cart form | Before Add to Cart form, After Add to Cart form, After price |

#### Form Fields Settings

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Show Country | Shows the country dropdown in the form. | On | On, Off |
| Show Name | Shows a required name field in the form. | Off | On, Off |
| Show Email | Shows a required email field in the form. | On | On, Off |
| Show Phone | Shows a required phone number field in the form. | On | On, Off |
| Show Message | Shows an optional message textarea field. | Off | On, Off |
| Contact Call | Allows customers to choose Call as their preferred contact method. | On | On, Off |
| Contact SMS | Allows customers to choose SMS as their preferred contact method. | On | On, Off |
| Contact WhatsApp | Allows customers to choose WhatsApp as their preferred contact method. | On | On, Off |

#### Labels and Messages

| Setting Name | Description | Default Value | Options |
| --- | --- | --- | --- |
| Button Text | Text on the form submit button. | Send | Text Input |
| Form Title | Heading above the form. | Request a Call | Text Input |
| Success Message | Message shown after a successful request submission. | Call request submitted successfully. We will contact you soon. | Text Input |

> **Note:** At least one contact method must remain enabled. If all contact methods are toggled off, the system defaults to enabling Call.

### Shortcode / Block Usage

Use the shortcode to place the form on custom pages, posts, or page builders:

```
[wtb_call_request_form]
```

Link to a specific product and customize the title:

```
[wtb_call_request_form product_id="42" title="Ask about this item"]
```

Display as a popup button modal:

```
[wtb_call_request_form product_id="123" layout="popup"]
```

### Troubleshooting / FAQ

- **Issue: The form does not appear on single product pages.**
  *Solution:* Ensure **Show on single product page** (`show_on_single`) is set to On in the Display settings.
- **Issue: Submission fails due to required fields.**
  *Solution:* Verify whether the Email or Phone fields are enabled. Turn off the field toggle if you do not want to require those inputs.
- **Issue: Where do I view submitted customer requests?**
  *Solution:* Open **Woo Toolbox → Extensions → Call Request → Call Request Lists**, or go to **Products → Call Requests** in the WordPress admin menu.
