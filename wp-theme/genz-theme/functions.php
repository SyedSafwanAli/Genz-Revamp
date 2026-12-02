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
) as $genz_file ) {
	require_once GENZ_DIR . '/inc/' . $genz_file . '.php';
}
