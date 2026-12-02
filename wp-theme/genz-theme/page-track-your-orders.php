<?php
/**
 * Track-order page template.
 *
 * @package GenZ
 */

get_header();
$result = genz_track_order_request();
$phone  = genz_opt( 'phone' );
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( __( 'Track order', 'genz' ), '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php echo esc_html( get_the_title() ); ?></h1><p class="pg-sub"><?php esc_html_e( 'Enter the order number from your confirmation and the phone number you ordered with.', 'genz' ); ?></p></header>
	<div class="track">
		<form class="track-form" id="genz-track" method="post">
			<?php wp_nonce_field( 'genz_track_order', 'genz_track_nonce' ); ?>
			<div class="field"><label for="t-order"><?php esc_html_e( 'Order number', 'genz' ); ?></label><input id="t-order" name="genz_order_number" type="text" placeholder="<?php esc_attr_e( 'e.g. 1042', 'genz' ); ?>" required></div>
			<div class="field"><label for="t-phone"><?php esc_html_e( 'Phone or email', 'genz' ); ?></label><input id="t-phone" name="genz_contact" type="text" placeholder="<?php esc_attr_e( '03XX XXXXXXX', 'genz' ); ?>" required></div>
			<button class="btn btn-dark btn-block" type="submit"><?php esc_html_e( 'Track order', 'genz' ); ?></button>
			<?php genz_track_order_result( $result ); ?>
		</form>
		<div class="track-help"><h2 class="pg-title sm"><?php esc_html_e( 'Need help with an order?', 'genz' ); ?></h2><p><?php esc_html_e( "Message us on WhatsApp with your order number and we'll update you.", 'genz' ); ?></p><a class="wa-order" href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php echo esc_html( sprintf( __( 'WhatsApp %s', 'genz' ), $phone ) ); ?></a></div>
	</div>
	<section class="faq"><h2 class="pg-title sm"><?php esc_html_e( 'Questions', 'genz' ); ?></h2><?php the_content(); ?></section>
</div>
<?php get_footer(); ?>
