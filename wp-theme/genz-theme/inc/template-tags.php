<?php
/**
 * Small HTML helpers used by the templates.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Format a price as "Rs 1,250".
 *
 * @param float $amount Amount.
 * @return string
 */
function genz_rs( $amount ) {
	return 'Rs ' . number_format_i18n( (float) $amount );
}

/**
 * Print the text logo.
 */
function genz_logo() {
	printf(
		'<a class="logo" href="%s" aria-label="%s"><span class="logo-top">GEN<span>Z</span></span><span class="logo-bottom">JEWELLERY</span></a>',
		esc_url( home_url( '/' ) ),
		esc_attr__( 'Gen Z Jewellery home', 'genz' )
	);
}

/**
 * Print a product search form.
 *
 * @param string $id          Input ID.
 * @param string $placeholder Placeholder text.
 */
function genz_search_form( $id, $placeholder ) {
	?>
	<form action="<?php echo esc_url( home_url( '/' ) ); ?>" method="get" role="search">
		<label class="sr-only" for="<?php echo esc_attr( $id ); ?>"><?php esc_html_e( 'Search jewellery', 'genz' ); ?></label>
		<?php echo genz_icon( 'search' ); // phpcs:ignore WordPress.Security.EscapeOutput -- static SVG. ?>
		<input id="<?php echo esc_attr( $id ); ?>" name="s" type="search" placeholder="<?php echo esc_attr( $placeholder ); ?>" autocomplete="off" value="<?php echo esc_attr( get_search_query() ); ?>">
		<input type="hidden" name="post_type" value="product">
	</form>
	<?php
}

/**
 * Print a product card (grid / rail item).
 *
 * @param WC_Product|int $product Product or ID.
 */
function genz_product_card( $product ) {
	$product = is_numeric( $product ) ? wc_get_product( $product ) : $product;
	if ( ! $product || ! $product->is_visible() ) {
		return;
	}
	$id      = $product->get_id();
	$name    = $product->get_name();
	$url     = $product->get_permalink();
	$price   = (float) $product->get_price();
	$regular = (float) $product->get_regular_price();
	$off     = ( $regular > $price && $regular > 0 ) ? (int) round( ( $regular - $price ) * 100 / $regular ) : 0;
	$gallery = $product->get_gallery_image_ids();
	$hover   = $gallery ? (int) $gallery[0] : 0;
	?>
	<article class="card">
		<div class="card-media">
			<a class="card-img" href="<?php echo esc_url( $url ); ?>">
				<?php
				echo wp_get_attachment_image(
					$product->get_image_id(),
					'genz-card',
					false,
					array(
						'alt'      => $name,
						'loading'  => 'lazy',
						'decoding' => 'async',
					)
				);
				if ( $hover ) {
					echo wp_get_attachment_image(
						$hover,
						'genz-card',
						false,
						array(
							'class'    => 'img-2',
							'alt'      => '',
							'loading'  => 'lazy',
							'decoding' => 'async',
						)
					);
				}
				?>
			</a>
			<?php if ( $off ) : ?>
				<span class="badge"><?php esc_html_e( 'Sale', 'genz' ); ?></span><span class="badge off">-<?php echo esc_html( $off ); ?>%</span>
			<?php endif; ?>
			<button class="wish" type="button" data-wish="<?php echo esc_attr( $id ); ?>" aria-pressed="false" aria-label="<?php echo esc_attr( sprintf( /* translators: %s: product name */ __( 'Save %s to wishlist', 'genz' ), $name ) ); ?>"><?php echo genz_icon( 'heart' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
		</div>
		<div class="card-body">
			<h3 class="card-title"><a href="<?php echo esc_url( $url ); ?>"><?php echo esc_html( $name ); ?></a></h3>
			<p class="price"><?php if ( $off ) : ?><del><?php echo esc_html( genz_rs( $regular ) ); ?></del><?php endif; ?><ins><?php echo esc_html( genz_rs( $price ) ); ?></ins></p>
			<?php if ( $product->is_in_stock() ) : ?>
				<button class="add" type="button" data-add="<?php echo esc_attr( $id ); ?>"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Add to bag', 'genz' ); ?></button>
			<?php else : ?>
				<button class="add" type="button" disabled><?php esc_html_e( 'Out of stock', 'genz' ); ?></button>
			<?php endif; ?>
		</div>
	</article>
	<?php
}

/**
 * Header / menu links: the "primary" menu if one is set, otherwise the default store links.
 *
 * @return array List of array( label, url, css class ).
 */
function genz_nav_links() {
	$locations = get_nav_menu_locations();
	if ( ! empty( $locations['primary'] ) ) {
		$items = wp_get_nav_menu_items( $locations['primary'] );
		if ( $items ) {
			return array_map(
				function ( $i ) {
					return array( $i->title, $i->url, implode( ' ', array_filter( (array) $i->classes ) ) );
				},
				$items
			);
		}
	}
	return array(
		array( 'New Arrivals', genz_cat_url( 'new' ), '' ),
		array( 'Women', genz_cat_url( 'women' ), '' ),
		array( 'Men', genz_cat_url( 'men' ), '' ),
		array( 'Islamic', genz_cat_url( 'islamic' ), '' ),
		array( 'Under Rs 999', genz_cat_url( 'under999' ), '' ),
		array( 'Sale', genz_cat_url( 'sale' ), 'hot' ),
	);
}
