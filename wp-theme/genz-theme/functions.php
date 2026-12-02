<?php
/**
 * Gen Z Jewellery theme bootstrap. Only loads the files in inc/; each file does one job.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

define( 'GENZ_VERSION', '0.1.0' );
define( 'GENZ_DIR', get_template_directory() );
define( 'GENZ_URI', get_template_directory_uri() );

foreach ( array(
	'options',        // Store settings with defaults (phone, WhatsApp, delivery text...).
	'icons',          // SVG icon set.
	'setup',          // Theme supports, menus, image sizes, cleanup.
	'assets',         // CSS / JS loading.
	'catalog',        // Category keys, shop URLs, product data for the browser.
	'template-tags',  // Small HTML helpers: logo, search form, product card.
	'home',           // Home page sections (hero slider, stories, look builder).
	'shop',           // Shop, category and search pages + filter drawer.
	'pages',          // Content pages: track order lookup, contact, wishlist.
	'product',        // Product page helpers (gallery, care tips, trust list).
	'cart',           // Bag: browser bag <-> WooCommerce cart, gift packaging fees.
	'checkout',       // One-page Cash on Delivery checkout.
	'account',        // Customer accounts: register with mobile, log in with mobile or email.
	'admin-settings', // "Gen Z Settings" admin page.
	'admin-reviews',  // Products → Add review (reviews customers sent on WhatsApp etc.).
) as $genz_file ) {
	require_once GENZ_DIR . '/inc/' . $genz_file . '.php';
}
