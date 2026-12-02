<?php
/**
 * Account dashboard: latest order, wishlist, bag, saved address, tracking, help.
 *
 * Overrides WooCommerce's myaccount/dashboard.php (template version 4.4.0).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

$genz_orders = wc_get_orders(
	array(
		'customer_id' => get_current_user_id(),
		'limit'       => 1,
		'orderby'     => 'date',
		'order'       => 'DESC',
	)
);
$genz_last   = $genz_orders ? $genz_orders[0] : null;
$genz_cust   = new WC_Customer( get_current_user_id() );
$genz_addr   = trim( implode( ', ', array_filter( array( $genz_cust->get_billing_address_1(), $genz_cust->get_billing_city() ) ) ) );
$genz_track  = get_page_by_path( 'track-your-orders' );
$genz_wish   = get_page_by_path( 'wishlist' );
$genz_arrow  = genz_icon( 'arrow' );
?>
<div class="dash-grid">
	<div class="dash-card dash-orders">
		<h3><?php echo genz_icon( 'box' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Latest order', 'genz' ); ?></h3>
		<?php if ( $genz_last ) : ?>
			<div class="dash-order"><b>#<?php echo esc_html( $genz_last->get_order_number() ); ?></b>
				<span><?php echo esc_html( wc_format_datetime( $genz_last->get_date_created(), 'j M Y' ) ); ?></span>
				<span class="dash-status"><?php echo esc_html( wc_get_order_status_name( $genz_last->get_status() ) ); ?></span>
				<b><?php echo esc_html( genz_rs( $genz_last->get_total() ) ); ?></b></div>
			<a class="dash-receipt" href="<?php echo esc_url( $genz_last->get_view_order_url() ); ?>"><?php esc_html_e( 'View order', 'genz' ); ?></a>
		<?php else : ?>
			<p class="muted"><?php esc_html_e( 'No orders yet.', 'genz' ); ?> <a href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Start shopping', 'genz' ); ?></a></p>
		<?php endif; ?>
	</div>
	<?php if ( $genz_wish ) : ?>
		<a class="dash-card dash-link" href="<?php echo esc_url( get_permalink( $genz_wish ) ); ?>"><h3><?php echo genz_icon( 'heart' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Wishlist', 'genz' ); ?></h3><p><b data-wish-count>0</b> <?php esc_html_e( 'saved pieces', 'genz' ); ?></p><span class="dash-go"><?php esc_html_e( 'View', 'genz' ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></a>
	<?php endif; ?>
	<a class="dash-card dash-link" href="<?php echo esc_url( wc_get_cart_url() ); ?>"><h3><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Bag', 'genz' ); ?></h3><p><b data-bag-count>0</b> <?php esc_html_e( 'items waiting', 'genz' ); ?></p><span class="dash-go"><?php esc_html_e( 'Checkout', 'genz' ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></a>
	<a class="dash-card dash-link" href="<?php echo esc_url( wc_get_account_endpoint_url( 'edit-address' ) ); ?>"><h3><?php echo genz_icon( 'pin' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Saved address', 'genz' ); ?></h3>
		<p class="<?php echo $genz_addr ? '' : 'muted'; ?>"><?php echo $genz_addr ? esc_html( $genz_addr ) : esc_html__( 'Your address will be saved after your first order.', 'genz' ); ?></p></a>
	<a class="dash-card dash-link" href="<?php echo esc_url( wc_get_account_endpoint_url( 'orders' ) ); ?>"><h3><?php echo genz_icon( 'truck' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'All orders', 'genz' ); ?></h3><p><?php esc_html_e( 'See every order and its status.', 'genz' ); ?></p><span class="dash-go"><?php esc_html_e( 'View', 'genz' ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></a>
	<a class="dash-card dash-link" href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><h3><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Help', 'genz' ); ?></h3><p><?php esc_html_e( 'Chat with us on WhatsApp.', 'genz' ); ?></p><span class="dash-go"><?php echo esc_html( genz_opt( 'phone' ) ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></a>
</div>
<?php
do_action( 'woocommerce_account_dashboard' );
