<?php
/**
 * Checkout form: contact, delivery address, gift, payment (Cash on Delivery). One page.
 *
 * Overrides WooCommerce's checkout/form-checkout.php (template version 9.4.0).
 * Field names are WooCommerce's own; app.js posts the form to /?wc-ajax=checkout.
 *
 * @package GenZ
 *
 * @var WC_Checkout $checkout
 */

defined( 'ABSPATH' ) || exit;

do_action( 'woocommerce_before_checkout_form', $checkout );

$genz_down   = genz_icon( 'down' );
$genz_val    = function ( $key ) use ( $checkout ) {
	return (string) $checkout->get_value( $key );
};
$genz_full   = trim( $genz_val( 'billing_first_name' ) . ' ' . $genz_val( 'billing_last_name' ) );
$genz_refund = get_page_by_path( 'refund-policy' );
$genz_priv   = get_privacy_policy_url();
?>
<div class="wrap pg narrow-top">
	<?php genz_crumbs( array( array( 'Bag', wc_get_cart_url() ), array( 'Checkout', '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php esc_html_e( 'Checkout', 'genz' ); ?></h1>
		<p class="pg-sub"><?php echo genz_icon( 'lock' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Secure checkout · No account needed', 'genz' ); ?></p></header>

	<details class="co-mobile-sum" id="co-mobile-sum">
		<summary><span><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Show order summary', 'genz' ); ?> <?php echo $genz_down; // phpcs:ignore WordPress.Security.EscapeOutput ?></span><b data-sum="total">Rs 0</b></summary>
		<div class="co-lines" data-co-lines></div>
	</details>

	<div class="co-layout">
		<form class="co-form checkout woocommerce-checkout" id="co-form" name="checkout" method="post" action="<?php echo esc_url( wc_get_checkout_url() ); ?>" novalidate>
			<div class="co-error notice" id="co-error" role="alert" hidden></div>
			<?php do_action( 'woocommerce_checkout_before_customer_details' ); ?>
			<section class="co-sec">
				<h2><span class="num">1</span> <?php esc_html_e( 'Contact', 'genz' ); ?></h2>
				<div class="field">
					<label for="billing_phone"><?php esc_html_e( 'Mobile number', 'genz' ); ?> <i>*</i></label>
					<input id="billing_phone" name="billing_phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="03XX XXXXXXX" required value="<?php echo esc_attr( $genz_val( 'billing_phone' ) ); ?>">
					<small class="hint"><?php esc_html_e( "We'll use this to confirm and deliver your order.", 'genz' ); ?></small>
					<small class="err" data-err="phone"><?php esc_html_e( 'Enter a valid Pakistani mobile number, e.g. 0335 3210988.', 'genz' ); ?></small>
				</div>
				<div class="field">
					<label for="billing_email"><?php esc_html_e( 'Email', 'genz' ); ?> <span class="opt"><?php esc_html_e( '(optional, for your receipt)', 'genz' ); ?></span></label>
					<input id="billing_email" name="billing_email" type="email" autocomplete="email" placeholder="you@example.com" value="<?php echo esc_attr( $genz_val( 'billing_email' ) ); ?>">
					<small class="err" data-err="email"><?php esc_html_e( 'Enter a valid email or leave it empty.', 'genz' ); ?></small>
				</div>
			</section>

			<section class="co-sec">
				<h2><span class="num">2</span> <?php esc_html_e( 'Delivery address', 'genz' ); ?></h2>
				<div class="field">
					<label for="billing_first_name"><?php esc_html_e( 'Full name', 'genz' ); ?> <i>*</i></label>
					<input id="billing_first_name" name="billing_first_name" type="text" autocomplete="name" required minlength="3" value="<?php echo esc_attr( $genz_full ); ?>">
					<small class="err" data-err="name"><?php esc_html_e( 'Please enter your full name.', 'genz' ); ?></small>
				</div>
				<div class="field">
					<label for="billing_city"><?php esc_html_e( 'City', 'genz' ); ?> <i>*</i></label>
					<input id="billing_city" name="billing_city" type="text" list="pk-cities" autocomplete="address-level2" required placeholder="<?php esc_attr_e( 'Start typing your city', 'genz' ); ?>" value="<?php echo esc_attr( $genz_val( 'billing_city' ) ); ?>">
					<datalist id="pk-cities">
						<?php foreach ( genz_pk_cities() as $genz_city ) : ?>
							<option value="<?php echo esc_attr( $genz_city ); ?>">
						<?php endforeach; ?>
					</datalist>
					<small class="err" data-err="city"><?php esc_html_e( 'Please enter your city.', 'genz' ); ?></small>
				</div>
				<div class="field">
					<label for="billing_address_1"><?php esc_html_e( 'Full address', 'genz' ); ?> <i>*</i></label>
					<textarea id="billing_address_1" name="billing_address_1" rows="2" autocomplete="street-address" required minlength="8" placeholder="<?php esc_attr_e( 'House no., street, area, nearby landmark', 'genz' ); ?>"><?php echo esc_textarea( $genz_val( 'billing_address_1' ) ); ?></textarea>
					<small class="err" data-err="address"><?php esc_html_e( 'Please enter your complete address.', 'genz' ); ?></small>
				</div>
				<div class="field">
					<label for="order_comments"><?php esc_html_e( 'Order notes', 'genz' ); ?> <span class="opt"><?php esc_html_e( '(optional)', 'genz' ); ?></span></label>
					<input id="order_comments" name="order_comments" type="text" placeholder="<?php esc_attr_e( 'e.g. call before delivery', 'genz' ); ?>">
				</div>
				<?php do_action( 'woocommerce_after_order_notes', $checkout ); ?>
			</section>

			<div class="co-sec"><?php genz_gift_ui( 'kg', 3 ); ?></div>

			<section class="co-sec">
				<h2><span class="num">4</span> <?php esc_html_e( 'Payment', 'genz' ); ?></h2>
				<div class="pay-opts" role="radiogroup" aria-label="<?php esc_attr_e( 'Payment method', 'genz' ); ?>">
					<label class="pay-opt"><input type="radio" name="payment_method" value="cod" checked>
						<span class="po-box"><span class="po-ic po-cod"><?php echo genz_icon( 'cod' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><span><strong><?php esc_html_e( 'Cash on Delivery', 'genz' ); ?></strong><small><?php esc_html_e( 'Pay in cash when your order arrives', 'genz' ); ?></small></span></span></label>
				</div>
			</section>
			<?php do_action( 'woocommerce_checkout_after_customer_details' ); ?>

			<input type="hidden" name="billing_country" value="PK">
			<?php wp_nonce_field( 'woocommerce-process_checkout', 'woocommerce-process-checkout-nonce' ); ?>
			<?php do_action( 'woocommerce_review_order_before_submit' ); ?>
			<?php wc_get_template( 'checkout/terms.php' ); // Shows the terms checkbox only if a terms page is set. ?>
			<button class="btn btn-dark btn-block place" type="submit" id="place-order"><?php esc_html_e( 'Place order', 'genz' ); ?> · <span data-sum="total">Rs 0</span></button>
			<p class="co-legal"><?php esc_html_e( 'By placing your order you agree to our', 'genz' ); ?>
				<?php if ( $genz_refund ) : ?><a href="<?php echo esc_url( get_permalink( $genz_refund ) ); ?>"><?php esc_html_e( 'refund policy', 'genz' ); ?></a><?php endif; ?>
				<?php if ( $genz_priv ) : ?> <?php esc_html_e( 'and', 'genz' ); ?> <a href="<?php echo esc_url( $genz_priv ); ?>"><?php esc_html_e( 'privacy policy', 'genz' ); ?></a><?php endif; ?>.</p>
		</form>

		<aside class="summary co-summary">
			<h2 class="sum-title"><?php esc_html_e( 'Your order', 'genz' ); ?></h2>
			<div class="co-lines" data-co-lines></div>
			<?php genz_summary_rows(); ?>
			<?php genz_trust_list(); ?>
		</aside>
	</div>
	<div class="empty big" id="co-empty" hidden>
		<span class="empty-ic"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
		<h2><?php esc_html_e( 'Your bag is empty', 'genz' ); ?></h2>
		<p><?php esc_html_e( 'Add something to your bag to check out.', 'genz' ); ?></p>
		<a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Shop jewellery', 'genz' ); ?></a>
	</div>
</div>
<?php
do_action( 'woocommerce_after_checkout_form', $checkout );
