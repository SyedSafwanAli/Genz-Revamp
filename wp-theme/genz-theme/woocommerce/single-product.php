<?php
/**
 * Product page.
 *
 * Overrides WooCommerce's single-product.php (template version 1.6.4).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

get_header();

while ( have_posts() ) :
	the_post();
	global $product;
	$genz_p = wc_get_product( get_the_ID() );
	if ( ! $genz_p ) {
		continue;
	}
	$product = $genz_p; // phpcs:ignore WordPress.WP.GlobalVariablesOverride -- WooCommerce's own global.

	do_action( 'woocommerce_before_single_product' );

	$genz_id      = $genz_p->get_id();
	$genz_name    = $genz_p->get_name();
	$genz_price   = (float) $genz_p->get_price();
	$genz_regular = (float) $genz_p->get_regular_price();
	$genz_off     = ( $genz_regular > $genz_price && $genz_regular > 0 ) ? (int) round( ( $genz_regular - $genz_price ) * 100 / $genz_regular ) : 0;
	$genz_gallery = genz_product_gallery( $genz_p );
	$genz_n       = count( $genz_gallery );
	$genz_cat     = genz_product_main_cat( $genz_p );
	$genz_stock   = $genz_p->is_in_stock();
	$genz_care    = genz_product_care( $genz_p );
	$genz_main    = genz_main_categories();
	$genz_wa      = genz_wa_url() . '?text=' . rawurlencode( sprintf( 'Hi Gen Z! I want to order: %s (%s)', $genz_name, genz_rs( $genz_price ) ) );
	$genz_down    = genz_icon( 'down' );
	$genz_refund  = get_page_by_path( 'refund-policy' );
	?>
	<div class="wrap pg">
		<?php genz_crumbs( $genz_cat ? array( array( $genz_cat->name, get_term_link( $genz_cat ) ), array( $genz_name, '' ) ) : array( array( $genz_name, '' ) ) ); ?>
		<div class="pdp" data-product="<?php echo esc_attr( $genz_id ); ?>">
			<div class="gallery<?php echo $genz_n > 1 ? '' : ' single'; ?>">
				<div class="gallery-main">
					<div class="g-track" id="g-track" tabindex="0" aria-label="<?php esc_attr_e( 'Product images, swipe for more', 'genz' ); ?>">
						<?php foreach ( $genz_gallery as $genz_i => $genz_img ) : ?>
							<div class="g-slide">
								<?php
								echo wp_get_attachment_image(
									$genz_img[0],
									'large',
									false,
									0 === $genz_i
										? array( 'alt' => $genz_img[1], 'fetchpriority' => 'high', 'loading' => false, 'sizes' => '(min-width: 900px) 50vw, 100vw' )
										: array( 'alt' => $genz_img[1], 'loading' => 'lazy', 'sizes' => '(min-width: 900px) 50vw, 100vw' )
								);
								?>
							</div>
						<?php endforeach; ?>
					</div>
					<?php if ( $genz_n > 1 ) : ?>
						<div class="g-dots" aria-hidden="true"><?php echo str_repeat( '<i></i>', $genz_n ); // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
						<span class="g-count" id="g-count">1 / <?php echo esc_html( $genz_n ); ?></span>
					<?php endif; ?>
					<?php if ( $genz_off ) : ?>
						<span class="pdp-off">-<?php echo esc_html( $genz_off ); ?>%</span>
					<?php endif; ?>
					<button class="pdp-wish" type="button" data-wish="<?php echo esc_attr( $genz_id ); ?>" aria-pressed="false" aria-label="<?php esc_attr_e( 'Save to wishlist', 'genz' ); ?>"><?php echo genz_icon( 'heart' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
				</div>
				<?php if ( $genz_n > 1 ) : ?>
					<div class="thumbs">
						<?php foreach ( $genz_gallery as $genz_i => $genz_img ) : ?>
							<button class="thumb<?php echo 0 === $genz_i ? ' on' : ''; ?>" type="button" data-thumb="<?php echo esc_attr( $genz_i ); ?>" aria-label="<?php echo esc_attr( sprintf( 'Show image %d of %d', $genz_i + 1, $genz_n ) ); ?>"><?php echo wp_get_attachment_image( $genz_img[0], 'genz-thumb', false, array( 'alt' => '', 'loading' => 'lazy' ) ); ?></button>
						<?php endforeach; ?>
					</div>
				<?php endif; ?>
			</div>

			<div class="pdp-info">
				<div class="tags">
					<?php foreach ( wp_get_post_terms( $genz_id, 'product_cat' ) as $genz_t ) : ?>
						<?php if ( isset( $genz_main[ $genz_t->slug ] ) ) : ?>
							<a class="tag" href="<?php echo esc_url( get_term_link( $genz_t ) ); ?>"><?php echo esc_html( $genz_t->name ); ?></a>
						<?php endif; ?>
					<?php endforeach; ?>
				</div>
				<h1 class="pdp-title"><?php echo esc_html( $genz_name ); ?></h1>
				<p class="pdp-price"><ins><?php echo esc_html( genz_rs( $genz_price ) ); ?></ins><?php if ( $genz_off ) : ?><del><?php echo esc_html( genz_rs( $genz_regular ) ); ?></del><span class="save"><?php echo esc_html( sprintf( 'Save %s (%d%%)', genz_rs( $genz_regular - $genz_price ), $genz_off ) ); ?></span><?php endif; ?></p>
				<div class="pdp-short"><?php echo wp_kses_post( wpautop( $genz_p->get_short_description() ) ); ?></div>
				<p class="stock<?php echo $genz_stock ? '' : ' out'; ?>"><i></i><?php echo $genz_stock ? esc_html__( 'In stock — ready to ship', 'genz' ) : esc_html__( 'Out of stock', 'genz' ); ?></p>

				<?php if ( $genz_stock ) : ?>
					<div class="buy-row">
						<div class="qty-lg" role="group" aria-label="<?php esc_attr_e( 'Quantity', 'genz' ); ?>">
							<button type="button" data-pqty="-1" aria-label="<?php esc_attr_e( 'Decrease quantity', 'genz' ); ?>"><?php echo genz_icon( 'minus' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
							<input id="pdp-qty" type="number" inputmode="numeric" min="1" max="9" value="1" aria-label="<?php esc_attr_e( 'Quantity', 'genz' ); ?>">
							<button type="button" data-pqty="1" aria-label="<?php esc_attr_e( 'Increase quantity', 'genz' ); ?>"><?php echo genz_icon( 'plus' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
						</div>
						<button class="btn btn-dark grow" type="button" data-add-pdp="<?php echo esc_attr( $genz_id ); ?>"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Add to bag', 'genz' ); ?></button>
					</div>
					<button class="btn btn-outline btn-block" type="button" data-buy-now="<?php echo esc_attr( $genz_id ); ?>"><?php esc_html_e( 'Buy now — Cash on Delivery', 'genz' ); ?></button>
				<?php endif; ?>
				<a class="wa-order" href="<?php echo esc_url( $genz_wa ); ?>" rel="noopener"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Order on WhatsApp', 'genz' ); ?></a>
				<?php genz_trust_list(); ?>

				<div class="acc">
					<?php if ( $genz_p->get_description() ) : ?>
						<details open><summary><?php esc_html_e( 'Description', 'genz' ); ?> <?php echo $genz_down; // phpcs:ignore WordPress.Security.EscapeOutput ?></summary><div class="acc-body"><?php echo wp_kses_post( wpautop( $genz_p->get_description() ) ); ?></div></details>
					<?php endif; ?>
					<details><summary><?php esc_html_e( 'Delivery & payment', 'genz' ); ?> <?php echo $genz_down; // phpcs:ignore WordPress.Security.EscapeOutput ?></summary><div class="acc-body">
						<p><?php echo esc_html( sprintf( 'Free delivery all over Pakistan. Orders reach you in %s.', genz_opt( 'delivery_days' ) ) ); ?></p>
						<p><?php esc_html_e( 'Pay with Cash on Delivery when your order arrives.', 'genz' ); ?></p></div></details>
					<?php if ( $genz_care ) : ?>
						<details><summary><?php esc_html_e( 'Care tips', 'genz' ); ?> <?php echo $genz_down; // phpcs:ignore WordPress.Security.EscapeOutput ?></summary><div class="acc-body"><p><?php echo esc_html( $genz_care ); ?></p></div></details>
					<?php endif; ?>
					<details><summary><?php esc_html_e( 'Returns & exchange', 'genz' ); ?> <?php echo $genz_down; // phpcs:ignore WordPress.Security.EscapeOutput ?></summary><div class="acc-body">
						<p><?php echo esc_html( sprintf( 'Not happy? Request a return within %d days of delivery. The item must be unused, unworn and in its original packaging.', genz_opt( 'return_days' ) ) ); ?></p>
						<p><?php esc_html_e( "Received a damaged or wrong item? Tell us within 48 hours with photos and we'll replace or refund it.", 'genz' ); ?>
							<?php if ( $genz_refund ) : ?><a href="<?php echo esc_url( get_permalink( $genz_refund ) ); ?>"><?php esc_html_e( 'Read the full policy', 'genz' ); ?></a>.<?php endif; ?></p></div></details>
				</div>
				<p class="sku"><?php echo esc_html( 'SKU: ' . ( $genz_p->get_sku() ? $genz_p->get_sku() : $genz_id ) ); ?> · <?php echo wp_kses_post( wc_get_product_category_list( $genz_id, ', ' ) ); ?></p>
			</div>
		</div>

		<?php
		$genz_rel = wc_get_related_products( $genz_id, 8 );
		if ( $genz_rel ) :
			?>
			<section class="rel">
				<h2 class="pg-title sm"><?php esc_html_e( 'You may also like', 'genz' ); ?></h2>
				<div class="rel-scroll">
					<?php foreach ( $genz_rel as $genz_rid ) : ?>
						<div class="rel-item"><?php genz_product_card( $genz_rid ); ?></div>
					<?php endforeach; ?>
				</div>
			</section>
		<?php endif; ?>

		<?php if ( comments_open() || $genz_p->get_review_count() ) : ?>
			<section class="pdp-reviews" id="reviews">
				<?php comments_template(); ?>
			</section>
		<?php endif; ?>
	</div>

	<?php if ( $genz_stock ) : ?>
		<div class="sticky-buy" id="sticky-buy" aria-hidden="true">
			<?php echo wp_get_attachment_image( $genz_p->get_image_id(), 'genz-thumb', false, array( 'alt' => '', 'width' => 44, 'height' => 44 ) ); ?>
			<span><small><?php echo esc_html( $genz_name ); ?></small><b><?php echo esc_html( genz_rs( $genz_price ) ); ?></b></span>
			<button class="btn btn-dark" type="button" data-add-pdp="<?php echo esc_attr( $genz_id ); ?>" tabindex="-1"><?php esc_html_e( 'Add to bag', 'genz' ); ?></button>
		</div>
	<?php endif; ?>
	<?php
	// Product schema (JSON-LD) from WooCommerce; it is printed in the footer.
	if ( isset( WC()->structured_data ) ) {
		WC()->structured_data->generate_product_data( $genz_p );
	}
	do_action( 'woocommerce_after_single_product' );
endwhile;

get_footer();
