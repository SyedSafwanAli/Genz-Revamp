<?php
/**
 * Theme supports, menus, image sizes and front-end cleanup.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

add_action( 'after_setup_theme', 'genz_setup' );
/**
 * Register theme features.
 */
function genz_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
	add_theme_support( 'responsive-embeds' );
	// WooCommerce: we draw our own product gallery, so no zoom / lightbox / slider scripts.
	add_theme_support(
		'woocommerce',
		array(
			'thumbnail_image_width' => 500,
			'single_image_width'    => 900,
		)
	);

	register_nav_menus(
		array(
			'primary'     => __( 'Header menu', 'genz' ),
			'footer_shop' => __( 'Footer: Shop', 'genz' ),
			'footer_help' => __( 'Footer: Help', 'genz' ),
		)
	);

	add_image_size( 'genz-card', 500, 600, true );
	add_image_size( 'genz-thumb', 150, 150, true );
}

// Declare compatibility with WooCommerce's order tables (HPOS).
add_action(
	'before_woocommerce_init',
	function () {
		if ( class_exists( '\Automattic\WooCommerce\Utilities\FeaturesUtil' ) ) {
			\Automattic\WooCommerce\Utilities\FeaturesUtil::declare_compatibility( 'custom_order_tables', __FILE__, true );
		}
	}
);

// WooCommerce's own CSS is replaced by the theme's.
add_filter( 'woocommerce_enqueue_styles', '__return_empty_array' );

// The store has no sidebar.
remove_action( 'woocommerce_sidebar', 'woocommerce_get_sidebar', 10 );

add_action( 'init', 'genz_cleanup_head' );
/**
 * Remove head output the store does not use (emoji script, generator tag, RSD, shortlink...).
 */
function genz_cleanup_head() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'admin_print_scripts', 'print_emoji_detection_script' );
	remove_action( 'admin_print_styles', 'print_emoji_styles' );
	remove_action( 'wp_head', 'wp_generator' );
	remove_action( 'wp_head', 'rsd_link' );
	remove_action( 'wp_head', 'wlwmanifest_link' );
	remove_action( 'wp_head', 'wp_shortlink_wp_head' );
	remove_action( 'wp_head', 'feed_links_extra', 3 );
	add_filter( 'emoji_svg_url', '__return_false' );
}

add_filter( 'body_class', 'genz_body_class' );
/**
 * Page-type classes the stylesheet uses.
 *
 * @param array $classes Body classes.
 * @return array
 */
function genz_body_class( $classes ) {
	if ( is_front_page() ) {
		$classes[] = 'page-home';
	}
	return $classes;
}
