<?php
/**
 * Catalogue: category keys, clean shop URLs (/women/, /new-arrivals/, /sale/...) and the product data
 * the front-end script uses for the bag, live search and stories.
 *
 * Clean URLs: each main product category is served at the site root (/women/) instead of
 * /product-category/women/, and three shop "views" have their own address:
 * /new-arrivals/ (newest first), /under-999/ (price cap) and /sale/ (on-sale items only).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Main product categories (slug => label), in menu order.
 *
 * @return array
 */
function genz_main_categories() {
	return array(
		'women'     => 'Women',
		'men'       => 'Men',
		'islamic'   => 'Islamic',
		'necklaces' => 'Necklaces',
		'chains'    => 'Chains',
		'bracelets' => 'Bracelets',
		'bangles'   => 'Bangles',
		'earrings'  => 'Earrings',
		'gemstone'  => 'Gemstone',
	);
}

/**
 * Shop views that are not categories (URL slug => view key).
 *
 * @return array
 */
function genz_shop_views() {
	return array(
		'new-arrivals' => 'new',
		'under-999'    => 'under999',
		'sale'         => 'sale',
	);
}

add_filter( 'query_vars', 'genz_query_vars' );
/**
 * Register the shop-view query var.
 *
 * @param array $vars Public query vars.
 * @return array
 */
function genz_query_vars( $vars ) {
	$vars[] = 'genz_view';
	return $vars;
}

add_action( 'init', 'genz_rewrite_rules' );
/**
 * Root-level URLs for main categories and shop views.
 */
function genz_rewrite_rules() {
	foreach ( array_keys( genz_main_categories() ) as $slug ) {
		add_rewrite_rule( '^' . $slug . '/page/([0-9]+)/?$', 'index.php?product_cat=' . $slug . '&paged=$matches[1]', 'top' );
		add_rewrite_rule( '^' . $slug . '/?$', 'index.php?product_cat=' . $slug, 'top' );
	}
	foreach ( genz_shop_views() as $slug => $view ) {
		add_rewrite_rule( '^' . $slug . '/page/([0-9]+)/?$', 'index.php?post_type=product&genz_view=' . $view . '&paged=$matches[1]', 'top' );
		add_rewrite_rule( '^' . $slug . '/?$', 'index.php?post_type=product&genz_view=' . $view, 'top' );
	}
}

add_action( 'after_switch_theme', 'genz_flush_rewrites' );
/**
 * Make the new URLs work right after the theme is activated.
 */
function genz_flush_rewrites() {
	genz_rewrite_rules();
	flush_rewrite_rules();
}

add_filter( 'term_link', 'genz_category_link', 10, 3 );
/**
 * Link main categories to their root-level URL.
 *
 * @param string  $url      Term URL.
 * @param WP_Term $term     Term.
 * @param string  $taxonomy Taxonomy.
 * @return string
 */
function genz_category_link( $url, $term, $taxonomy ) {
	if ( 'product_cat' === $taxonomy && isset( genz_main_categories()[ $term->slug ] ) ) {
		return home_url( user_trailingslashit( $term->slug ) );
	}
	return $url;
}

add_action( 'pre_get_posts', 'genz_shop_view_query' );
/**
 * Apply a shop view (new / under Rs 999 / sale) to the main product query.
 *
 * @param WP_Query $q Query.
 */
function genz_shop_view_query( $q ) {
	if ( is_admin() || ! $q->is_main_query() ) {
		return;
	}
	$view = $q->get( 'genz_view' );
	if ( ! $view ) {
		return;
	}
	if ( 'new' === $view ) {
		$q->set( 'orderby', 'date' );
		$q->set( 'order', 'DESC' );
	} elseif ( 'under999' === $view ) {
		$meta   = (array) $q->get( 'meta_query' );
		$meta[] = array(
			'key'     => '_price',
			'value'   => 999,
			'compare' => '<=',
			'type'    => 'NUMERIC',
		);
		$q->set( 'meta_query', $meta );
	} elseif ( 'sale' === $view && function_exists( 'wc_get_product_ids_on_sale' ) ) {
		$ids = wc_get_product_ids_on_sale();
		$q->set( 'post__in', $ids ? $ids : array( 0 ) );
	}
}

/**
 * URL for a category key or shop view key (as used in menus and the prototype).
 *
 * @param string $key Category slug, or new / under999 / sale / all.
 * @return string
 */
function genz_cat_url( $key ) {
	$views = array_flip( genz_shop_views() );
	if ( isset( $views[ $key ] ) ) {
		return home_url( user_trailingslashit( $views[ $key ] ) );
	}
	if ( isset( genz_main_categories()[ $key ] ) ) {
		return home_url( user_trailingslashit( $key ) );
	}
	return function_exists( 'wc_get_page_permalink' ) ? wc_get_page_permalink( 'shop' ) : home_url( '/' );
}

/**
 * Image URL for an attachment at a given size ('' if none).
 *
 * @param int    $id   Attachment ID.
 * @param string $size Image size.
 * @return string
 */
function genz_img_url( $id, $size = 'genz-card' ) {
	$src = $id ? wp_get_attachment_image_url( $id, $size ) : '';
	return $src ? $src : '';
}

/**
 * Product data for the front-end script: window.GENZ_PRODUCTS and window.GENZ_GIFT.
 * Cached; the cache is cleared whenever a product changes.
 *
 * @return string JavaScript.
 */
function genz_products_js() {
	$data = get_transient( 'genz_products_js' );
	if ( false === $data ) {
		$data = array();
		if ( function_exists( 'wc_get_products' ) ) {
			$main = genz_main_categories();
			foreach ( wc_get_products(
				array(
					'status' => 'publish',
					'limit'  => -1,
				)
			) as $p ) {
				$gallery = array_values( array_filter( array_map( 'genz_img_url', $p->get_gallery_image_ids() ) ) );
				$cats    = array_values( array_intersect( wp_get_post_terms( $p->get_id(), 'product_cat', array( 'fields' => 'slugs' ) ), array_keys( $main ) ) );
				$data[ $p->get_id() ] = array(
					'name'    => $p->get_name(),
					'slug'    => $p->get_slug(),
					'price'   => (float) $p->get_price(),
					'regular' => (float) ( $p->get_regular_price() ? $p->get_regular_price() : $p->get_price() ),
					'img'     => genz_img_url( $p->get_image_id() ),
					'filters' => $cats,
					'worn'    => $gallery,
					'out'     => ! $p->is_in_stock(),
				);
			}
		}
		set_transient( 'genz_products_js', $data, DAY_IN_SECONDS );
	}
	$flags = JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT; // Safe inside <script>.
	return 'window.GENZ_PRODUCTS=' . wp_json_encode( (object) $data, $flags ) . ';window.GENZ_GIFT=' . wp_json_encode( genz_gift_options(), $flags ) . ';';
}

/**
 * Gift packaging options. Prices are placeholders until the owner confirms them.
 *
 * @return array
 */
function genz_gift_options( $all = false ) {
	$img      = GENZ_URI . '/assets/img/gift/';
	$defaults = array(
		'pouch'   => array( 'label' => 'Velvet pouch', 'desc' => 'Soft pink drawstring pouch', 'price' => 100, 'on' => true ),
		'box'     => array( 'label' => 'Gift box', 'desc' => 'Ivory box with a gold ribbon', 'price' => 200, 'on' => true ),
		'premium' => array( 'label' => 'Premium box', 'desc' => 'Black hinged box, ribbon & dried flowers', 'price' => 400, 'on' => true ),
	);
	$saved = get_option( 'genz_settings', array() );
	$saved = isset( $saved['gift'] ) && is_array( $saved['gift'] ) ? $saved['gift'] : array();
	$out   = array( array( 'key' => 'none', 'label' => 'No gift packaging', 'desc' => 'Our standard safe packaging', 'price' => 0, 'img' => null, 'on' => true ) );
	foreach ( $defaults as $key => $d ) {
		$g = wp_parse_args( isset( $saved[ $key ] ) ? $saved[ $key ] : array(), $d );
		if ( ! $all && empty( $g['on'] ) ) {
			continue;
		}
		$out[] = array(
			'key'   => $key,
			'label' => $g['label'] ? $g['label'] : $d['label'],
			'desc'  => $g['desc'],
			'price' => (int) $g['price'],
			'img'   => ! empty( $g['img'] ) && wp_get_attachment_image_url( (int) $g['img'], 'thumbnail' ) ? wp_get_attachment_image_url( (int) $g['img'], 'thumbnail' ) : $img . $key . '.webp',
			'img_id' => ! empty( $g['img'] ) ? (int) $g['img'] : 0,
			'on'    => ! empty( $g['on'] ),
		);
	}
	return $out;
}

foreach ( array( 'save_post_product', 'woocommerce_update_product', 'deleted_post', 'edited_product_cat' ) as $genz_hook ) {
	add_action(
		$genz_hook,
		function () {
			delete_transient( 'genz_products_js' );
		}
	);
}
