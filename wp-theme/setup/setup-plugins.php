<?php
/**
 * Activate the store's plugins (local development). The plugin folders must already be in wp-content/plugins
 * (download the latest versions from wordpress.org). Safe to run more than once.
 *
 * Usage: php wp-theme/setup/setup-plugins.php <path to WordPress>
 *
 * Not activated here on purpose:
 *  - A cache plugin: pick it on the live host (LiteSpeed Cache on LiteSpeed servers, otherwise WP Super Cache).
 *  - The courier plugin: depends on the courier company the store uses.
 *  - LiteSpeed Cache: the live host is Hostinger (LiteSpeed), install it there; it does nothing on local Apache.
 *  - Wordfence: installed but left off. Measured locally it made every page about 4x slower
 *    (0.25 s → 1.2 s of server time). Prefer the host's firewall + Cloudflare; turn Wordfence on
 *    only if the live host has no firewall.
 */

if ( PHP_SAPI !== 'cli' || $argc < 2 ) {
	exit( 1 );
}
$_SERVER['HTTP_HOST']   = 'localhost';
$_SERVER['REQUEST_URI'] = '/';
require rtrim( $argv[1], '/\\' ) . '/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/plugin.php';
require_once ABSPATH . 'wp-admin/includes/file.php';
wp_set_current_user( 1 );

$genz_plugins = array(
	'wordpress-seo/wp-seo.php'                                        => 'Yoast SEO: titles, meta, sitemap, schema',
	'facebook-for-woocommerce/facebook-for-woocommerce.php'           => 'Meta for WooCommerce: Pixel + Conversions API + catalog',
	'woo-cart-abandonment-recovery/woo-cart-abandonment-recovery.php' => 'Cart Abandonment Recovery: unfinished checkouts',
	'google-site-kit/google-site-kit.php'                             => 'Site Kit: Google Analytics + Search Console',
	'wp-mail-smtp/wp_mail_smtp.php'                                   => 'WP Mail SMTP: order emails reach the inbox (the owner adds the mail settings)',
	'updraftplus/updraftplus.php'                                     => 'UpdraftPlus: daily backups',
	'redirection/redirection.php'                                     => 'Redirection: old URLs → new URLs (301)',
	'webp-converter-for-media/webp-converter-for-media.php'           => 'Converter for Media: uploads served as WebP',
);
foreach ( $genz_plugins as $file => $why ) {
	if ( ! file_exists( WP_PLUGIN_DIR . '/' . $file ) ) {
		echo "missing: $file\n";
		continue;
	}
	if ( is_plugin_active( $file ) ) {
		echo "active:  $why\n";
		continue;
	}
	$r = activate_plugin( $file ); // Not silent: each plugin's own setup (tables, defaults) must run.
	echo is_wp_error( $r ) ? "FAILED:  $file " . $r->get_error_message() . "\n" : "on:      $why\n";
}

// Not used: WordPress's sample plugins, and FluentSMTP (replaced by WP Mail SMTP).
$genz_unused = array_filter( array( 'hello.php', 'akismet/akismet.php', 'fluent-smtp/fluent-smtp.php' ), fn( $f ) => file_exists( WP_PLUGIN_DIR . '/' . $f ) );
if ( $genz_unused ) {
	deactivate_plugins( $genz_unused, true );
	$r = delete_plugins( array_values( $genz_unused ) );
	echo is_wp_error( $r ) ? 'Could not remove sample plugins: ' . $r->get_error_message() . "\n" : 'Removed: ' . implode( ', ', $genz_unused ) . "\n";
}

// Yoast: the theme prints breadcrumbs itself; Yoast handles titles, meta, sitemap and schema.
// Category SEO titles/descriptions prepared by the setup script go into Yoast's term fields.
if ( class_exists( 'WPSEO_Taxonomy_Meta' ) ) {
	$tax = get_option( 'wpseo_taxonomy_meta', array() );
	foreach ( get_terms( array( 'taxonomy' => 'product_cat', 'hide_empty' => false ) ) as $t ) {
		$title = get_term_meta( $t->term_id, 'genz_seo_title', true );
		$desc  = get_term_meta( $t->term_id, 'genz_seo_desc', true );
		if ( $title || $desc ) {
			$tax['product_cat'][ $t->term_id ] = array_merge(
				isset( $tax['product_cat'][ $t->term_id ] ) ? $tax['product_cat'][ $t->term_id ] : array(),
				array_filter( array( 'wpseo_title' => $title, 'wpseo_desc' => $desc ) )
			);
		}
	}
	update_option( 'wpseo_taxonomy_meta', $tax );
	echo "Yoast: category titles and descriptions set\n";
}
echo "Done.\n";
