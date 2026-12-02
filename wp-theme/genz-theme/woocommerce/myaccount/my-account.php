<?php
/**
 * My account (logged in): greeting, account menu, then the current section.
 *
 * Overrides WooCommerce's myaccount/my-account.php (template version 3.5.0).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

$genz_user = wp_get_current_user();
$genz_name = $genz_user->first_name ? $genz_user->first_name : $genz_user->display_name;
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( 'My account', '' ) ) ); ?>
	<section class="my-dash">
		<div class="dash-head">
			<div><span class="pg-kicker"><?php esc_html_e( 'My account', 'genz' ); ?></span>
				<h1 class="pg-title"><?php echo esc_html( sprintf( 'Hi, %s!', $genz_name ) ); ?></h1>
				<p class="pg-sub"><?php echo esc_html( get_user_meta( $genz_user->ID, 'billing_phone', true ) ); ?></p></div>
			<a class="btn btn-outline" href="<?php echo esc_url( wc_logout_url() ); ?>"><?php esc_html_e( 'Log out', 'genz' ); ?></a>
		</div>
		<?php wc_print_notices(); ?>
		<nav class="acct-nav" aria-label="<?php esc_attr_e( 'Account', 'genz' ); ?>">
			<?php foreach ( wc_get_account_menu_items() as $genz_ep => $genz_label ) : ?>
				<?php
				if ( 'customer-logout' === $genz_ep ) {
					continue;
				}
				$genz_on = wc_is_current_account_menu_item( $genz_ep );
				?>
				<a class="<?php echo $genz_on ? 'on' : ''; ?>" href="<?php echo esc_url( wc_get_account_endpoint_url( $genz_ep ) ); ?>"<?php echo $genz_on ? ' aria-current="page"' : ''; ?>><?php echo esc_html( $genz_label ); ?></a>
			<?php endforeach; ?>
		</nav>
		<div class="acct-content woocommerce-MyAccount-content">
			<?php do_action( 'woocommerce_account_content' ); ?>
		</div>
	</section>
</div>
