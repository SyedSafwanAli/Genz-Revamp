<?php
/**
 * Bag page body (used by cart.php and cart-empty.php). app.js fills the lines and totals.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( 'Bag', '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php esc_html_e( 'Your bag', 'genz' ); ?></h1></header>
	<div class="cart-layout" id="cart-page" hidden>
		<div class="cart-main">
			<div class="cart-items" id="cart-items"></div>
			<?php genz_gift_ui( 'cg' ); ?>
		</div>
		<aside class="summary" id="cart-summary">
			<h2 class="sum-title"><?php esc_html_e( 'Order summary', 'genz' ); ?></h2>
			<?php genz_summary_rows(); ?>
			<a class="btn btn-dark btn-block" href="<?php echo esc_url( wc_get_checkout_url() ); ?>"><?php esc_html_e( 'Checkout', 'genz' ); ?> <?php echo genz_icon( 'arrow' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
			<a class="cont" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'or continue shopping', 'genz' ); ?></a>
			<?php genz_trust_list(); ?>
		</aside>
	</div>
	<div class="empty big" id="cart-empty" hidden>
		<span class="empty-ic"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
		<h2><?php esc_html_e( 'Your bag is empty', 'genz' ); ?></h2>
		<p><?php esc_html_e( "Find something you'll love — new pieces from Rs 400.", 'genz' ); ?></p>
		<a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Start shopping', 'genz' ); ?></a>
	</div>
	<?php
	$genz_trend = wc_get_products(
		array(
			'status'  => 'publish',
			'limit'   => 6,
			'return'  => 'ids',
			'orderby' => 'popularity',
		)
	);
	if ( $genz_trend ) :
		?>
		<section class="rel">
			<h2 class="pg-title sm"><?php esc_html_e( 'Trending now', 'genz' ); ?></h2>
			<div class="rel-scroll">
				<?php foreach ( $genz_trend as $genz_tid ) : ?>
					<div class="rel-item"><?php genz_product_card( $genz_tid ); ?></div>
				<?php endforeach; ?>
			</div>
		</section>
	<?php endif; ?>
</div>
