<?php
/**
 * Front-end CSS and JS. One stylesheet pair and one script for the whole site.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

add_action( 'wp_enqueue_scripts', 'genz_enqueue_assets' );
/**
 * Load the theme's styles and script.
 */
function genz_enqueue_assets() {
	$ver = GENZ_VERSION;

	wp_enqueue_style( 'genz-fonts', 'https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&display=swap', array(), null ); // phpcs:ignore WordPress.WP.EnqueuedResourceParameters.MissingVersion
	wp_enqueue_style( 'genz-base', GENZ_URI . '/assets/css/style-v3.css', array(), $ver );
	wp_enqueue_style( 'genz-pages', GENZ_URI . '/assets/css/pages.css', array( 'genz-base' ), $ver );

	wp_enqueue_script(
		'genz-app',
		GENZ_URI . '/assets/js/app.js',
		array(),
		$ver,
		array(
			'in_footer' => true,
			'strategy'  => 'defer',
		)
	);
	// Product + gift data the script needs (bag, search, stories). Printed before app.js.
	wp_add_inline_script( 'genz-app', genz_products_js(), 'before' );

	// Block-editor CSS is not used on the store front.
	if ( ! is_singular( 'post' ) ) {
		wp_dequeue_style( 'wp-block-library' );
		wp_dequeue_style( 'wp-block-library-theme' );
		wp_dequeue_style( 'classic-theme-styles' );
		wp_dequeue_style( 'global-styles' );
		wp_dequeue_style( 'wc-blocks-style' );
	}
}

add_action( 'wp_head', 'genz_preconnect_fonts', 1 );
/**
 * Preconnect to the font host so text renders sooner.
 */
function genz_preconnect_fonts() {
	echo '<link rel="preconnect" href="https://fonts.googleapis.com">' . "\n";
	echo '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>' . "\n";
}
