---
title: Product Carousel
description: The Product Carousel module shows your WooCommerce products in a slider that visitors can swipe or click through. Built for Divi 5.
category: module
source: https://divimise.com/docs/modules/product-carousel/
---

The Product Carousel module shows your WooCommerce products in a slider that visitors can swipe or click through. It is built for Divi 5. You choose which products to show, what to show on each card, how the slider moves, and how everything looks.

All settings are found in the module's settings panel in the Visual Builder. They are split into three tabs: **Content**, **Design**, and **Advanced**.

## Content Tab

### General Settings

- **Card Layout**: Pick the card style you like. You can choose from Card 1 to Card 7.
- **Background**: Set a background color for the whole module.
- **Admin Label**: Give the module a name to help you find it in the Builder. Visitors will not see this name.

### Product Query

These settings decide which products appear in your carousel.

- **Product Per Page**: The number of products to show in the carousel.
- **Product Type**: Choose which kind of products to show: Default, Latest, Featured, Sale, Best Selling, Top Rated, or Product Category.
- **Include Categories**: Tick the categories you want to show. This appears only when Product Type is set to *Product Category*.
- **Exclude Categories**: Tick the categories you want to hide. This appears only when Product Type is set to *Product Category*.
- **Search & Select Products**: Search for products by name and pick the exact ones you want to show.
- **Exclude Product**: Pick the products you do not want to show.
- **Offset**: The number of products to skip from the start. For example, if you enter 3, the carousel begins from the 4th product.
- **Sort By**: Choose how to sort the products: Date, Modified, Title, ID, Slug, Random, or None.
- **Product Order**: Show products in Ascending or Descending order.
- **Hide Out of Stock**: Turn this on to hide products that are out of stock.
- **Thumbnail Size**: Choose the size of the product image: Full, Large, Medium, Small, Thumbnail, WooCommerce Thumbnail, or WooCommerce Single.

### Display Settings

Use these settings to choose what appears on each product card.

**Buttons**

- **Add to cart?**: Show or hide the Add to Cart button.
- **Quick view?**: Show or hide the Quick View button.
- **Wishlist?**: Show or hide the Wishlist button.
- **Add to Compare?**: Show or hide the Add to Compare button.

**Product details**

- **Show Title?**: Show or hide the product name.
- **Show Category?**: Show or hide the product category.
- **Show Price?**: Show or hide the product price.
- **Show Rating?**: Show or hide the star rating.
- **Show Badge?**: Show or hide the product badges.

**Badge text**

- **Sale Badge Text**: The text on the sale badge. Type `{discountLabel}` to show the discount percentage automatically.
- **Percentage Badge Text**: The text on the percentage badge. Type `{discountLabel}` to show the discount percentage automatically.
- **Out of Stock Badge Text**: The text on the out of stock badge.
- **New Badge Text**: The text on the new product badge.
- **Low Stock Badge Text**: The text on the low stock badge.

**Images**

- **Show Gallery Images?**: Show or hide the product gallery images.
- **Show Variation Swatches?**: Show or hide the variation swatches (for example, color or size options).

### Gallery Swatch Carousel

Turn the product images on each card into a small swipeable slider. This is separate from the main product carousel.

- **Show Gallery Carousel?**: Show or hide the gallery slider.
- **Arrow Navigation?**: Show or hide the next and previous arrows on the gallery slider. This appears only when Gallery Carousel is on.
- **Navigation?**: Turn the small dots under the gallery slider on or off. This appears only when Gallery Carousel is on.

### Carousel Settings

These settings control how the main product carousel works. They are split into two tabs: **General** and **Effects**.

#### General tab

- **Autoplay?**: Make the carousel move on its own.
- **Autoplay Delay**: How long the carousel waits before moving to the next slide, in milliseconds (1000 ms = 1 second). This appears only when Autoplay is on.
- **Speed**: How fast the slide change happens, in milliseconds. This appears only when Autoplay is on.
- **Auto Height?**: Let the carousel change its height to match the current slide.
- **Centered Slide?**: Keep the active slide in the center of the carousel.
- **Loop?**: Let the carousel go round and round without an end.
- **Grab Cursor?**: Show a hand cursor when the visitor moves the mouse over the carousel.
- **Slides Per View**: How many slides are visible at the same time.
- **Space Between**: The space between slides, in pixels.

#### Effects tab

- **Effect**: Choose how slides change: Slide, Fade, Cube, Coverflow, Flip, Creative, or Cards.

Some settings below appear only for certain effects. The effect name is shown in brackets.

**Fade**

- **Fade Mode**: Choose how the fade effect works.

**Shadow settings**

- **Shadow?** (Cube): Turn the main slider shadow on or off.
- **Shadow Offset** (Cube): How far the main shadow sits from the slider, in pixels.
- **Shadow Scale** (Cube): The size of the main shadow.
- **Slide Shadows?** (Cube, Coverflow, Flip, Cards): Turn the shadow on each slide on or off.

**Coverflow**

- **Rotate**: How much each side slide is turned, in degrees.
- **Scale**: How big or small the side slides look.
- **Stretch**: The space between slides, in pixels.
- **Depth**: How far back the side slides sit, in pixels.

**Flip**

- **Limit Rotation?**: Limit the turning of the slides at the edges.

**Creative**

The Creative effect lets you design your own slide movement.

- **Perspective?**: Turn on 3D movement.
- **Limit Progress**: Limit the effect to a set number of side slides.
- **Progress Multiplier**: Make the slide movement and fading stronger or weaker.
- **Shadow Per Progress?**: Change the shadow strength on each slide based on its distance from the center.

*Previous slide settings*

- **Prev Translate X**: Move the previous slide left or right.
- **Prev Translate Y**: Move the previous slide up or down.
- **Prev Translate Z**: Move the previous slide closer or farther, in pixels.
- **Prev Rotate X**: Tilt the previous slide forward or backward, in degrees.
- **Prev Rotate Y**: Turn the previous slide left or right, in degrees.
- **Prev Rotate Z**: Spin the previous slide like a wheel, in degrees.
- **Prev Shadow?**: Show a shadow on the previous slide.
- **Prev Origin**: Set the point the previous slide turns around.

*Next slide settings*

- **Next Translate X**: Move the next slide left or right.
- **Next Translate Y**: Move the next slide up or down.
- **Next Translate Z**: Move the next slide closer or farther, in pixels.
- **Next Rotate X**: Tilt the next slide forward or backward, in degrees.
- **Next Rotate Y**: Turn the next slide left or right, in degrees.
- **Next Rotate Z**: Spin the next slide like a wheel, in degrees.
- **Next Shadow?**: Show a shadow on the next slide.
- **Next Origin**: Set the point the next slide turns around.

**Cards**

- **Per Slide Offset**: The distance between each stacked card, in pixels.
- **Per Slide Rotate**: How much each stacked card is turned, in degrees.
- **Rotate?**: Turn the card rotation on or off.

### Navigation Settings

These settings control how visitors move through the carousel.

**Ways to move**

- **Keyboard Navigation?**: Let visitors use the keyboard arrow keys.
- **Mousewheel Navigation?**: Let visitors use the mouse wheel.
- **Arrow Navigation?**: Show next and previous arrows.

**Arrow settings** (appear only when Arrow Navigation is on)

- **Previous Arrow Icon**: Choose the icon for the previous arrow.
- **Next Arrow Icon**: Choose the icon for the next arrow.
- **Arrow Position**: Choose where the arrows are placed.

**Pagination**

- **Pagination Type**: Choose how the carousel shows progress:
  - **None**: No pagination.
  - **Bullets**: Small dots, one for each slide.
  - **Fraction**: Numbers like 2 / 8.
  - **Progressbar**: A bar that fills as the visitor moves forward.
  - **Scrollbar**: A bar that the visitor can drag.
- **Bullets Pagination Style**: Choose the style of the bullets. This appears only when Pagination Type is Bullets.
- **Dynamic Bullets?**: Make the bullets smaller when they are far from the active one. This works for Bullets only.
- **Pagination Clickable?**: Let visitors click a bullet to jump to that slide. This works for Bullets only.
- **Pagination Position**: Choose where the pagination is placed. This works for Bullets, Fraction, Progressbar, and Scrollbar.

## Design Tab

Most design groups have the same basic controls. To keep this guide short, they are explained here once:

- **Font / Text**: Change the font, size, color, and style of the text.
- **Background**: Set a background color.
- **Spacing**: Set the space inside (padding) and outside (margin) the element.
- **Border**: Add a border, set its width and color, and round the corners.
- **Box Shadow**: Add a shadow around the element.

### Product Card Style

- **Background**: Background color of the product card.
- **Spacing**: Space inside and outside the card.
- **Content Spacing**: Space around the content inside the card.
- **Adjust Content**: Move the card content up or down.
- **Border**: Border of the product card.
- **Box Shadow**: Shadow of the product card.

### Product Title

- **Title**: Font style of the product name.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the title.

### Product Category

- **Category**: Font style of the category name.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the category.

### Gallery Images

This group has three tabs.

**Product Swatch tab** (small images shown under the card image)

- **Image Width**: Width of each swatch image.
- **Image Height**: Height of each swatch image.
- **Object Fit**: How the image fills its box. *Cover* fills the whole box and may crop the image. *Contain* shows the full image and may leave empty space.
- **Border**: Border of the swatch images.
- **Box Shadow**: Shadow of the swatch images.
- **Filters**: Add image effects like blur, brightness, or contrast.
- **Alignment**: Place the swatches on the left, center, or right.
- **Background**: Background color of the swatch area.
- **Spacing**: Space around the swatch area.

**Carousel Gallery tab** (swipeable product images)

- **Image Width**: Width of each gallery image.
- **Image Height**: Height of each gallery image.
- **Object Fit**: How the image fills its box (Cover or Contain).
- **Border**: Border of the gallery images.
- **Box Shadow**: Shadow of the gallery images.
- **Filters**: Add image effects to the gallery images.
- **Background**: Background color of the gallery area.
- **Spacing**: Space around the gallery area.

**Pagination tab** (dots under the gallery slider)

- **Normal Bullet**: Color of the dots that are not active.
- **Active Bullet**: Color of the active dot.

### Price

**Regular tab**

- **Alignment**: Place the regular price on the left, center, or right.
- **Regular Price**: Font style of the regular price.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the regular price.

**Sale tab**

- **Sale Price**: Font style of the sale price.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the sale price.

### Rating

- **Alignment**: Place the star rating on the left, center, or right.
- **Active Star Color**: Color of the filled stars.
- **Review Count Color**: Color of the review count text.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the rating.

### Add to Cart

- **Button Text**: Font style of the button text.
- **Background**: Background color of the button.
- **Spacing**: Space inside and outside the button.
- **Border**: Border of the button.
- **Box Shadow**: Shadow of the button.

### View Cart

The View Cart button appears after a visitor adds a product to the cart.

- **View Cart Button**: Font style of the button text.
- **Background**: Background color of the button.
- **Spacing**: Space inside and outside the button.
- **Border**: Border of the button.
- **Box Shadow**: Shadow of the button.

### Out of Stock

- **Out of Stock Text**: Font style of the out of stock text.
- **Background**, **Spacing**, **Border**, **Box Shadow**: Style the area around the text.

### Compare

**Button tab**

- **Compare Button**: Font style of the button text.
- **Background**: Background color of the button.
- **Spacing**: Space inside and outside the button.
- **Border**: Border of the button.
- **Box Shadow**: Shadow of the button.

**Icon tab**

- **Background**: Background color behind the icon.
- **Icon Color**: Color of the icon.
- **Icon Size**: Size of the icon.
- **Border**: Border around the icon.
- **Box Shadow**: Shadow around the icon.

### Wishlist

- **Background**: Background color behind the icon.
- **Icon Color**: Color of the icon.
- **Icon Size**: Size of the icon.
- **Spacing**: Space around the icon.
- **Border**: Border around the icon.
- **Box Shadow**: Shadow around the icon.

### Quick View

- **Background**: Background color behind the icon.
- **Icon Color**: Color of the icon.
- **Icon Size**: Size of the icon.
- **Spacing**: Space around the icon.
- **Border**: Border around the icon.
- **Box Shadow**: Shadow around the icon.

### Navigation Style

Style the arrows and pagination of the main carousel. Each group below appears only when that feature is turned on in the Content tab.

**Arrow Settings** (appear only when Arrow Navigation is on)

- **Arrow Icon Color**: Color of the arrows.
- **Arrow Size**: Size of the arrows.
- **Background**: Background color behind the arrows.
- **Spacing**: Space around the arrows.
- **Border**: Border around the arrows.
- **Box Shadow**: Shadow around the arrows.

**Bullets Pagination** (appear only when Pagination Type is Bullets)

- **Bullet Color**: Color of the bullets that are not active.
- **Active Bullet Color**: Color of the active bullet.
- **Background**: Background color behind the bullets.
- **Spacing**: Space around the bullets.
- **Border**: Border around the bullets.
- **Box Shadow**: Shadow around the bullets. This works only with the filled bullet style.

**Fraction Pagination** (appear only when Pagination Type is Fraction)

- **Current Color**: Color of the current slide number.
- **Separator Color**: Color of the line between the two numbers.
- **Total Color**: Color of the total number of slides.
- **Separator Width**: Width of the separator.
- **Separator Height**: Height of the separator.
- **Fraction Numbers**: Font style of the numbers.
- **Spacing**: Space around the fraction pagination.

**Progressbar Pagination** (appear only when Pagination Type is Progressbar)

- **Background Color**: Color of the bar track.
- **Fill Color**: Color of the filled part of the bar.
- **Width**: Width of the progress bar.
- **Height**: Height of the progress bar.

**Scrollbar Pagination** (appear only when Pagination Type is Scrollbar)

- **Background Color**: Color of the scrollbar track.
- **Drag Color**: Color of the drag handle.
- **Width**: Width of the scrollbar.
- **Height**: Height of the scrollbar.

### Badge

There is one group for each badge type: Sale, New, Low Stock, and Out of Stock. Each group styles its own badge.

- **Sale Badge Text / New Badge Text / Low Stock Badge Text / Out of Stock Badge Text**: Font style of the text on that badge.
- **Background**: Background color of the badge.
- **Spacing**: Space inside and outside the badge.
- **Border**: Border of the badge.
- **Box Shadow**: Shadow of the badge.

### Module Level

These settings change the whole module.

- **Spacing**: Space inside and outside the module.
- **Border**: Border of the module.
- **Box Shadow**: Shadow of the module.
- **Sizing**: Set the width and height of the module.
- **Filters**: Add visual effects to the whole module.
- **Transform**: Scale, rotate, or move the module.
- **Animation**: Add an animation that plays when the module appears on screen.

## Advanced Tab

These are the standard Divi settings.

- **CSS ID & Classes**: Add your own CSS ID and class names to the module.
- **Custom CSS**: Add your own CSS to style individual parts of the module. You can style these parts: Product Title, Rating, Category, Regular Price, Sale Price, Image Swatch Wrapper, Image Swatch, Content Section, Single Card, Add To Cart, View Cart, Quick Action Wrapper, Quick Action Button, Badge Wrapper, Badge, Gallery Wrapper, Gallery Image, Gallery Image Wrapper, and Gallery Swiper Image.
- **Conditions**: Show or hide the module based on rules you set.
- **HTML Attributes**: Add custom HTML attributes to the module.
- **Visibility**: Show or hide the module on desktop, tablet, or mobile.
- **Transition**: Set how smoothly changes happen, such as on hover.
- **Position**: Set the position type and offsets of the module.
- **Scroll**: Add effects that react when the visitor scrolls the page.
