<?php
/**
 * Local development setup for the Gen Z Jewellery WordPress site. Safe to run more than once.
 *
 * Usage (from the repo root):
 *   php wp-theme/setup/setup-local.php <path to WordPress> <path to frontend/assets>
 *
 * What it does:
 *  1. Activates WooCommerce and creates its pages (Shop, Cart, Checkout, My account).
 *  2. Store settings: PKR, Pakistan, no decimals, guest checkout, Cash on Delivery only, free delivery.
 *  3. Pretty permalinks and the Gen Z theme.
 *  4. The main product categories and the 21 products (same IDs as the live store) with their photos.
 *
 * Not for the live site: products there are migrated, not re-created.
 */

if ( PHP_SAPI !== 'cli' ) {
	exit( 1 );
}
if ( $argc < 3 ) {
	fwrite( STDERR, "Usage: php setup-local.php <wp root> <frontend/assets dir>\n" );
	exit( 1 );
}
$genz_wp     = rtrim( $argv[1], '/\\' );
$genz_assets = rtrim( $argv[2], '/\\' );

$_SERVER['HTTP_HOST']   = 'localhost';
$_SERVER['REQUEST_URI'] = '/';
require $genz_wp . '/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/image.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/media.php';
wp_set_current_user( 1 ); // Run as the admin so HTML in category descriptions is kept.

function genz_log( $msg ) {
	echo $msg . "\n";
}

// 1. Theme (its functions load from the next run on), then WooCommerce.
if ( 'genz-theme' !== get_option( 'stylesheet' ) ) {
	switch_theme( 'genz-theme' );
	genz_log( 'Theme activated: genz-theme' );
}
if ( ! is_plugin_active( 'woocommerce/woocommerce.php' ) ) {
	$r = activate_plugin( 'woocommerce/woocommerce.php' );
	if ( is_wp_error( $r ) ) {
		genz_log( 'WooCommerce activation failed: ' . $r->get_error_message() );
		exit( 1 );
	}
	genz_log( 'WooCommerce activated. Run this script again to finish the setup.' );
	exit( 0 ); // WooCommerce classes load on the next run.
}
if ( ! class_exists( 'WC_Install' ) || ! function_exists( 'genz_main_categories' ) ) {
	genz_log( 'WooCommerce or the theme is not loaded yet. Run the script again.' );
	exit( 1 );
}
WC_Install::install();
WC_Install::create_pages();

// 2. Store settings.
$genz_options = array(
	'blogname'                               => 'Gen Z Jewellery',
	'blogdescription'                        => 'Trendy jewellery, Cash on Delivery all over Pakistan',
	'timezone_string'                        => 'Asia/Karachi',
	'date_format'                            => 'j M Y',
	'permalink_structure'                    => '/%postname%/',
	'woocommerce_default_country'            => 'PK:SD',
	'woocommerce_store_city'                 => 'Karachi',
	'woocommerce_allowed_countries'          => 'specific',
	'woocommerce_specific_allowed_countries' => array( 'PK' ),
	'woocommerce_ship_to_countries'          => 'specific',
	'woocommerce_specific_ship_to_countries' => array( 'PK' ),
	'woocommerce_currency'                   => 'PKR',
	'woocommerce_currency_pos'               => 'left_space',
	'woocommerce_price_thousand_sep'         => ',',
	'woocommerce_price_decimal_sep'          => '.',
	'woocommerce_price_num_decimals'         => 0,
	'woocommerce_calc_taxes'                 => 'no',
	'woocommerce_enable_guest_checkout'      => 'yes',
	'woocommerce_enable_checkout_login_reminder' => 'no',
	'woocommerce_enable_signup_and_login_from_checkout' => 'no',
	'woocommerce_enable_myaccount_registration' => 'yes',
	'woocommerce_registration_generate_password' => 'no',
	'woocommerce_registration_generate_username' => 'yes',
	'woocommerce_enable_reviews'             => 'yes',
	'woocommerce_review_rating_verification_required' => 'no', // The shop adds reviews itself (Products → Add review).
	'woocommerce_review_rating_required'     => 'yes',
	'comment_moderation'                     => 1, // Reviews from visitors wait for approval.
	'woocommerce_manage_stock'               => 'yes',
	'woocommerce_weight_unit'                => 'g',
	'woocommerce_task_list_hidden'           => 'yes',
	'woocommerce_show_marketplace_suggestions' => 'no',
	'woocommerce_allow_tracking'             => 'no',
	'woocommerce_coming_soon'                => 'no',
	'woocommerce_cod_settings'               => array(
		'enabled'            => 'yes',
		'title'              => 'Cash on Delivery',
		'description'        => 'Pay in cash when your order arrives.',
		'instructions'       => 'Pay in cash when your order arrives.',
		'enable_for_methods' => array(),
		'enable_for_virtual' => 'yes',
	),
	'woocommerce_bacs_settings'              => array( 'enabled' => 'no' ),
	'woocommerce_cheque_settings'            => array( 'enabled' => 'no' ),
	'woocommerce_permalinks'                 => array(
		'product_base'           => 'product',
		'category_base'          => 'product-category',
		'tag_base'               => 'product-tag',
		'attribute_base'         => '',
		'use_verbose_page_rules' => false,
	),
);
foreach ( $genz_options as $k => $v ) {
	update_option( $k, $v );
}
genz_log( 'Store settings saved.' );

// Free delivery all over Pakistan.
$genz_zones = WC_Shipping_Zones::get_zones();
if ( ! array_filter( $genz_zones, fn( $z ) => 'Pakistan' === $z['zone_name'] ) ) {
	$zone = new WC_Shipping_Zone();
	$zone->set_zone_name( 'Pakistan' );
	$zone->add_location( 'PK', 'country' );
	$zone->save();
	$zone->add_shipping_method( 'free_shipping' );
	genz_log( 'Shipping zone: Pakistan, free delivery.' );
}

// Remove the sample content of a fresh install.
foreach ( array( 'hello-world' => 'post', 'sample-page' => 'page' ) as $slug => $type ) {
	$p = get_page_by_path( $slug, OBJECT, $type );
	if ( $p ) {
		wp_delete_post( $p->ID, true );
	}
}

// 4. Categories.
$genz_cat_ids = array();
foreach ( genz_main_categories() as $slug => $label ) {
	$t = get_term_by( 'slug', $slug, 'product_cat' );
	if ( ! $t ) {
		$r = wp_insert_term( $label, 'product_cat', array( 'slug' => $slug ) );
		if ( is_wp_error( $r ) ) {
			genz_log( "Could not create category $slug: " . $r->get_error_message() );
			exit( 1 );
		}
		$t = (object) $r;
	}
	$genz_cat_ids[ $slug ] = (int) $t->term_id;
}
genz_log( 'Categories: ' . implode( ', ', array_keys( $genz_cat_ids ) ) );

// Colour (metal tone) attribute: Gold / Silver / Leather. Used by the shop filter.
$genz_attr_id = wc_attribute_taxonomy_id_by_name( 'colour' );
if ( ! $genz_attr_id ) {
	$genz_attr_id = wc_create_attribute( array( 'name' => 'Colour', 'slug' => 'colour', 'type' => 'select', 'order_by' => 'menu_order', 'has_archives' => false ) );
	register_taxonomy( 'pa_colour', array( 'product' ) ); // Available in this run too.
}
foreach ( array( 'gold' => 'Gold', 'silver' => 'Silver', 'leather' => 'Leather' ) as $slug => $name ) {
	if ( ! term_exists( $slug, 'pa_colour' ) ) {
		wp_insert_term( $name, 'pa_colour', array( 'slug' => $slug ) );
	}
}

/**
 * Import one image file into the media library (reuses it if already imported).
 */
function genz_import_image( $file, $alt, $parent ) {
	$found = get_posts( array( 'post_type' => 'attachment', 'meta_key' => '_genz_src', 'meta_value' => basename( $file ), 'fields' => 'ids', 'numberposts' => 1 ) );
	if ( $found ) {
		return (int) $found[0];
	}
	$up = wp_upload_bits( basename( $file ), null, file_get_contents( $file ) );
	if ( ! empty( $up['error'] ) ) {
		genz_log( '  image failed: ' . basename( $file ) . ' ' . $up['error'] );
		return 0;
	}
	$id = wp_insert_attachment(
		array(
			'post_mime_type' => wp_check_filetype( $up['file'] )['type'],
			'post_title'     => $alt,
			'post_status'    => 'inherit',
		),
		$up['file'],
		$parent
	);
	wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $up['file'] ) );
	update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	update_post_meta( $id, '_genz_src', basename( $file ) );
	return (int) $id;
}

// 5. Products (same IDs as the live store, so look-builder sets and later order migration line up).
$genz_items = json_decode( file_get_contents( __DIR__ . '/products-import.json' ), true );
// Pass 1: reserve every live ID before any photo is imported (photos take new IDs too).
foreach ( $genz_items as $item ) {
	if ( ! get_post( $item['id'] ) ) {
		wp_insert_post(
			array(
				'import_id'   => $item['id'],
				'post_type'   => 'product',
				'post_status' => 'publish',
				'post_title'  => $item['name'],
				'post_name'   => $item['slug'],
			)
		);
	}
}
// Pass 2: fill in each product and its photos.
foreach ( $genz_items as $item ) {
	$existing = get_post( $item['id'] );
	if ( ! $existing || 'product' !== $existing->post_type ) {
		genz_log( "  ID {$item['id']} is taken by something else; skipping {$item['name']}" );
		continue;
	}
	wp_set_object_terms( $item['id'], 'simple', 'product_type' );
	$product = new WC_Product_Simple( $item['id'] );
	$product->set_name( $item['name'] );
	$product->set_slug( $item['slug'] );
	$product->set_status( 'publish' );
	$product->set_sku( $item['sku'] );
	$product->set_regular_price( (string) $item['regular'] );
	$product->set_sale_price( $item['price'] < $item['regular'] ? (string) $item['price'] : '' );
	$product->set_short_description( $item['short'] );
	$product->set_description( $item['desc'] );
	$product->set_category_ids( array_values( array_intersect_key( $genz_cat_ids, array_flip( $item['cats'] ) ) ) );
	$product->set_manage_stock( false );
	if ( ! empty( $item['tone'] ) ) {
		$genz_tone = get_term_by( 'slug', $item['tone'], 'pa_colour' );
		$attr      = new WC_Product_Attribute();
		$attr->set_id( $genz_attr_id );
		$attr->set_name( 'pa_colour' );
		$attr->set_options( $genz_tone ? array( (int) $genz_tone->term_id ) : array() );
		$attr->set_visible( true );
		$product->set_attributes( array( $attr ) );
	}
	$product->set_stock_status( $item['in_stock'] ? 'instock' : 'outofstock' );
	// Newest first = highest live ID first (the live store added them in ID order).
	$product->set_date_created( strtotime( '2026-03-01' ) + $item['id'] * HOUR_IN_SECONDS );
	$product->save();

	$imgs = array();
	foreach ( $item['images'] as $i => $rel ) {
		$imgs[] = genz_import_image( $genz_assets . '/' . $rel, 0 === $i ? $item['alt'] : $item['name'] . ' worn', $product->get_id() );
	}
	$imgs = array_values( array_filter( $imgs ) );
	if ( $imgs ) {
		$product->set_image_id( $imgs[0] );
		$product->set_gallery_image_ids( array_slice( $imgs, 1 ) );
		$product->save();
	}
	genz_log( sprintf( '  #%d %s (%d photos)', $product->get_id(), $item['name'], count( $imgs ) ) );
}

// Listing page text (from the prototype's SEO copy): categories keep it in their own fields,
// the shop and the three views in the genz_listing_seo option.
$genz_seo  = json_decode( file_get_contents( __DIR__ . '/listing-seo.json' ), true );
$genz_opts = array();
foreach ( $genz_seo as $key => $data ) {
	if ( isset( $genz_cat_ids[ $key ] ) ) {
		$tid = $genz_cat_ids[ $key ];
		wp_update_term( $tid, 'product_cat', array( 'description' => isset( $data['body_html'] ) ? $data['body_html'] : '' ) );
		update_term_meta( $tid, 'genz_h1', isset( $data['h1'] ) ? $data['h1'] : '' );
		update_term_meta( $tid, 'genz_intro', isset( $data['intro'] ) ? $data['intro'] : '' );
		update_term_meta( $tid, 'genz_faq', wp_json_encode( isset( $data['faq'] ) ? $data['faq'] : array() ) );
		update_term_meta( $tid, 'genz_seo_title', isset( $data['title'] ) ? $data['title'] : '' );
		update_term_meta( $tid, 'genz_seo_desc', isset( $data['meta'] ) ? $data['meta'] : '' );
	} else {
		$genz_opts[ $key ] = $data;
	}
}
update_option( 'genz_listing_seo', $genz_opts );
update_option( 'woocommerce_default_catalog_orderby', 'date' );
genz_log( 'Listing text saved for ' . count( $genz_seo ) . ' pages.' );

// Cart / checkout / account pages use WooCommerce's shortcodes (the theme styles those templates; the block versions are not used).
foreach ( array( 'cart' => '[woocommerce_cart]', 'checkout' => '[woocommerce_checkout]', 'myaccount' => '[woocommerce_my_account]' ) as $page => $code ) {
	$pid = wc_get_page_id( $page );
	if ( $pid > 0 ) {
		wp_update_post( array( 'ID' => $pid, 'post_content' => $code ) );
	}
}

// Care tips per colour (shown on the product page; editable under Products → Attributes → Colour).
$genz_care = array(
	'gold'    => 'Keep gold-tone jewellery away from water, perfume and sweat. Wipe it with a soft dry cloth after use and store it separately in a pouch.',
	'silver'  => 'Keep silver-tone jewellery away from water, perfume and sweat. Wipe it with a soft dry cloth after use and store it separately in a pouch.',
	'leather' => 'Keep leather jewellery away from water, perfume and sweat. Wipe it gently with a soft dry cloth and store it separately in a pouch.',
);
foreach ( $genz_care as $slug => $text ) {
	$t = get_term_by( 'slug', $slug, 'pa_colour' );
	if ( $t ) {
		wp_update_term( $t->term_id, 'pa_colour', array( 'description' => $text ) );
	}
}

// Banner slides: put the theme's banner photos in the media library and save them as editable slides
// (Gen Z Settings → Home banner). Only when no slides are saved yet.
$genz_settings = get_option( 'genz_settings', array() );
$genz_settings = is_array( $genz_settings ) ? $genz_settings : array();
if ( empty( $genz_settings['slides'] ) ) {
	$genz_dir = get_template_directory() . '/assets/img/generated/';
	$genz_settings['slides'] = array();
	foreach ( genz_default_slides() as $i => $sl ) {
		$stem = 0 === $i ? 'hero-v3' : 'hero-v3-' . ( $i + 1 );
		$sl['desktop'] = genz_import_image( $genz_dir . $stem . '-desktop.webp', $sl['alt'], 0 );
		$sl['mobile']  = genz_import_image( $genz_dir . $stem . '-mobile.webp', $sl['alt'], 0 );
		unset( $sl['desktop_url'], $sl['mobile_url'] );
		$genz_settings['slides'][] = $sl;
	}
	update_option( 'genz_settings', $genz_settings );
	genz_log( 'Banner slides saved: ' . count( $genz_settings['slides'] ) );
}

delete_transient( 'genz_products_js' );
genz_rewrite_rules();
flush_rewrite_rules();
genz_log( 'Done.' );
