<?php
/**
 * Product page helpers.
 *
 * Care tips come from the product's Colour term description (Products → Attributes → Colour),
 * so one text covers every gold-tone, silver-tone or leather piece.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * The product's first main category (for breadcrumbs).
 *
 * @param WC_Product $p Product.
 * @return WP_Term|null
 */
function genz_product_main_cat( $p ) {
	$order = array( 'women', 'men', 'islamic', 'necklaces', 'bracelets', 'earrings', 'chains', 'bangles', 'gemstone' );
	$slugs = wp_get_post_terms( $p->get_id(), 'product_cat', array( 'fields' => 'slugs' ) );
	foreach ( $order as $slug ) {
		if ( in_array( $slug, $slugs, true ) ) {
			return get_term_by( 'slug', $slug, 'product_cat' );
		}
	}
	$terms = get_the_terms( $p->get_id(), 'product_cat' );
	return $terms && ! is_wp_error( $terms ) ? $terms[0] : null;
}

/**
 * Gallery images: main photo first, then the gallery (worn / second view).
 *
 * @param WC_Product $p Product.
 * @return array List of array( attachment id, alt text ).
 */
function genz_product_gallery( $p ) {
	$name = $p->get_name();
	$out  = array();
	if ( $p->get_image_id() ) {
		$out[] = array( (int) $p->get_image_id(), $name );
	}
	foreach ( $p->get_gallery_image_ids() as $id ) {
		$alt   = get_post_meta( $id, '_wp_attachment_image_alt', true );
		$out[] = array( (int) $id, $alt ? $alt : $name );
	}
	return $out;
}

/**
 * Care text for the product (Colour term description), or ''.
 *
 * @param WC_Product $p Product.
 * @return string
 */
function genz_product_care( $p ) {
	$terms = wc_get_product_terms( $p->get_id(), 'pa_colour' );
	return $terms ? trim( wp_strip_all_tags( term_description( $terms[0]->term_id, 'pa_colour' ) ) ) : '';
}

/**
 * Compact trust list used on the product, cart and checkout pages.
 */
function genz_trust_list() {
	$items = array(
		array( 'cash', 'Cash on Delivery', 'Pay when your order arrives' ),
		array( 'truck', 'Free delivery', 'All over Pakistan in ' . genz_opt( 'delivery_days' ) ),
		array( 'return', genz_opt( 'return_days' ) . '-day returns', 'Unused items in original packaging' ),
		array( 'wa', 'WhatsApp support', genz_opt( 'phone' ) ),
	);
	echo '<ul class="trust-list compact">';
	foreach ( $items as $it ) {
		printf(
			'<li><span class="tl-ic" aria-hidden="true">%s</span><span><strong>%s</strong><small>%s</small></span></li>',
			genz_icon( $it[0] ), // phpcs:ignore WordPress.Security.EscapeOutput -- static SVG.
			esc_html( $it[1] ),
			esc_html( $it[2] )
		);
	}
	echo '</ul>';
}
