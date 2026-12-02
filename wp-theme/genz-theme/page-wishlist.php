<?php
/**
 * Browser-based wishlist page template.
 *
 * @package GenZ
 */

get_header();
$products = wc_get_products( array( 'status' => 'publish', 'limit' => 200, 'orderby' => 'date', 'order' => 'DESC' ) );
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( __( 'Wishlist', 'genz' ), '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php echo esc_html( get_the_title() ); ?></h1><p class="pg-sub"><?php esc_html_e( 'Pieces you saved. Tap the heart on any product to add it here.', 'genz' ); ?></p></header>
	<div class="shop-grid" id="wish-grid"><?php foreach ( $products as $product ) : ?><div class="shop-item" data-wish-item="<?php echo esc_attr( $product->get_id() ); ?>" hidden><?php genz_product_card( $product ); ?></div><?php endforeach; ?></div>
	<div class="empty big" id="wish-empty" hidden><span class="empty-ic"><?php echo genz_icon( 'heart' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><h2><?php esc_html_e( 'No saved pieces yet', 'genz' ); ?></h2><p><?php esc_html_e( 'Tap the heart on anything you like and it will show up here.', 'genz' ); ?></p><a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Browse jewellery', 'genz' ); ?></a></div>
</div>
<?php get_footer(); ?>
