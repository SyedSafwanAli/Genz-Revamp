<?php
/**
 * Create the Gen Z content pages. Safe to run repeatedly.
 *
 * Usage: php setup-pages.php <wp root> <repo root>
 */

if ( PHP_SAPI !== 'cli' || $argc < 3 ) {
	fwrite( STDERR, "Usage: php setup-pages.php <wp root> <repo root>\n" );
	exit( 1 );
}

$genz_wp   = rtrim( $argv[1], '/\\' );
$genz_repo = rtrim( $argv[2], '/\\' );
$_SERVER['HTTP_HOST']   = 'localhost';
$_SERVER['REQUEST_URI'] = '/';
require $genz_wp . '/wp-load.php';
wp_set_current_user( 1 );

$pages = array(
	'about-us'          => array( 'About us', 'about.html' ),
	'contact-us'        => array( 'Contact us', 'contact.html' ),
	'track-your-orders' => array( 'Track your order', 'track-faq.html' ),
	'wishlist'          => array( 'Wishlist', '' ),
	'refund-policy'     => array( 'Returns & refund policy', 'refund.html' ),
	'privacy-policy'    => array( 'Privacy policy', 'privacy.html' ),
);

foreach ( $pages as $slug => $page ) {
	$content = '';
	if ( $page[1] ) {
		$file = $genz_repo . '/tools/content/' . $page[1];
		if ( ! is_readable( $file ) ) {
			fwrite( STDERR, "Missing content file: {$file}\n" );
			exit( 1 );
		}
		$content = file_get_contents( $file );
	}
	$existing = get_page_by_path( $slug, OBJECT, 'page' );
	$args     = array( 'post_title' => $page[0], 'post_name' => $slug, 'post_content' => $content, 'post_status' => 'publish', 'post_type' => 'page' );
	if ( $existing ) {
		$args['ID'] = $existing->ID;
		$id         = wp_update_post( wp_slash( $args ), true );
	} else {
		$id = wp_insert_post( wp_slash( $args ), true );
	}
	if ( is_wp_error( $id ) ) {
		fwrite( STDERR, "Could not save {$slug}: " . $id->get_error_message() . "\n" );
		exit( 1 );
	}
	if ( 'privacy-policy' === $slug ) {
		update_option( 'wp_page_for_privacy_policy', (int) $id );
	}
	echo "Saved {$slug} (#{$id})\n";
}

flush_rewrite_rules();
