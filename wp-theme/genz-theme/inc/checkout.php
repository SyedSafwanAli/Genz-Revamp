<?php
/**
 * Checkout: one short form (mobile, email optional, full name, city, address, notes), Cash on Delivery only.
 *
 * The form keeps WooCommerce's field names and posts to WooCommerce's own checkout handler
 * (/?wc-ajax=checkout), so every WooCommerce hook and plugin (Meta Pixel, cart recovery, emails) still runs.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Pakistani cities for the city suggestions.
 *
 * @return string[]
 */
function genz_pk_cities() {
	return array( 'Karachi', 'Lahore', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Multan', 'Peshawar', 'Quetta', 'Hyderabad', 'Gujranwala', 'Sialkot', 'Sargodha', 'Bahawalpur', 'Sukkur', 'Larkana', 'Abbottabad', 'Mardan', 'Sahiwal', 'Okara', 'Rahim Yar Khan', 'Gujrat', 'Jhelum', 'Sheikhupura', 'Kasur', 'Dera Ghazi Khan', 'Nawabshah', 'Mirpur Khas', 'Mirpur (AJK)', 'Muzaffarabad', 'Gilgit', 'Skardu', 'Chitral', 'Swat', 'Wah Cantt', 'Attock', 'Chiniot', 'Jhang', 'Khanewal', 'Vehari', 'Toba Tek Singh' );
}

add_filter( 'woocommerce_checkout_fields', 'genz_checkout_fields', 20 );
/**
 * Only the fields a Cash on Delivery order in Pakistan needs.
 *
 * @param array $fields Checkout fields.
 * @return array
 */
function genz_checkout_fields( $fields ) {
	foreach ( array( 'billing_last_name', 'billing_company', 'billing_address_2', 'billing_state', 'billing_postcode' ) as $k ) {
		unset( $fields['billing'][ $k ] );
	}
	$fields['billing']['billing_first_name']['label']    = 'Full name';
	$fields['billing']['billing_first_name']['required'] = true;
	$fields['billing']['billing_phone']['required']      = true;
	$fields['billing']['billing_email']['required']      = false;
	$fields['billing']['billing_city']['required']       = true;
	$fields['billing']['billing_address_1']['required']  = true;
	$fields['billing']['billing_address_1']['label']     = 'Full address';
	return $fields;
}

add_filter( 'woocommerce_checkout_posted_data', 'genz_checkout_posted_data' );
/**
 * Split "Full name" into first / last name, fix the country, ship to the same address.
 *
 * @param array $data Posted data.
 * @return array
 */
function genz_checkout_posted_data( $data ) {
	$full = trim( preg_replace( '/\s+/', ' ', isset( $data['billing_first_name'] ) ? $data['billing_first_name'] : '' ) );
	$pos  = strpos( $full, ' ' );
	$data['billing_first_name'] = false === $pos ? $full : substr( $full, 0, $pos );
	$data['billing_last_name']  = false === $pos ? '' : substr( $full, $pos + 1 );
	$data['billing_country']    = 'PK';
	$data['ship_to_different_address'] = false;
	$data['payment_method']     = 'cod';
	return $data;
}

add_action( 'woocommerce_after_checkout_validation', 'genz_validate_pk_phone', 10, 2 );
/**
 * Pakistani mobile number check (03XX XXXXXXX, +92…, 0092…).
 *
 * @param array    $data   Posted data.
 * @param WP_Error $errors Errors.
 */
function genz_validate_pk_phone( $data, $errors ) {
	$phone = preg_replace( '/[\s-]+/', '', isset( $data['billing_phone'] ) ? $data['billing_phone'] : '' );
	if ( $phone && ! preg_match( '/^(\+92|0092|0)?3\d{9}$/', $phone ) ) {
		$errors->add( 'validation', 'Enter a valid Pakistani mobile number, e.g. 0335 3210988.' );
	}
}

add_action( 'init', 'genz_checkout_unhook' );
/**
 * No coupon or login box above the form (the store has guest checkout).
 */
function genz_checkout_unhook() {
	remove_action( 'woocommerce_before_checkout_form', 'woocommerce_checkout_coupon_form', 10 );
	remove_action( 'woocommerce_before_checkout_form', 'woocommerce_checkout_login_form', 10 );
}

add_filter( 'woocommerce_available_payment_gateways', 'genz_cod_only' );
/**
 * Cash on Delivery is the only payment method.
 *
 * @param array $gateways Gateways.
 * @return array
 */
function genz_cod_only( $gateways ) {
	return isset( $gateways['cod'] ) ? array( 'cod' => $gateways['cod'] ) : $gateways;
}

/**
 * Is this the checkout form (not the thank-you page)? Used for the small header.
 *
 * @return bool
 */
function genz_is_checkout_form() {
	return function_exists( 'is_checkout' ) && is_checkout() && ! is_order_received_page() && ! is_checkout_pay_page();
}

add_filter( 'body_class', 'genz_checkout_body_class' );
/**
 * Page classes for the bag, checkout and thank-you pages.
 *
 * @param array $classes Classes.
 * @return array
 */
function genz_checkout_body_class( $classes ) {
	if ( function_exists( 'is_cart' ) && is_cart() ) {
		$classes[] = 'page-cart';
	} elseif ( genz_is_checkout_form() ) {
		$classes[] = 'page-checkout';
	} elseif ( function_exists( 'is_order_received_page' ) && is_order_received_page() ) {
		$classes[] = 'page-thanks';
	}
	return $classes;
}

/**
 * Print the gift packaging + note card box (cart and checkout; app.js keeps all copies in sync).
 *
 * @param string   $uid      Unique id prefix.
 * @param int|null $numbered Step number on the checkout.
 */
function genz_gift_ui( $uid, $numbered = null ) {
	?>
	<section class="gift" id="gift" data-gift-ui>
		<h2 class="gift-title"><?php echo $numbered ? '<span class="num">' . esc_html( $numbered ) . '</span> ' : ''; ?><?php echo genz_icon( 'gift' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Sending a gift?', 'genz' ); ?> <span class="opt"><?php esc_html_e( '(optional)', 'genz' ); ?></span></h2>
		<p class="gift-sub"><?php esc_html_e( 'Pick gift packaging and add a free note card to go with the parcel.', 'genz' ); ?></p>
		<div class="gift-opts" role="radiogroup" aria-label="<?php esc_attr_e( 'Gift packaging', 'genz' ); ?>">
			<?php foreach ( genz_gift_options() as $g ) : ?>
				<label class="gift-opt"><input type="radio" name="<?php echo esc_attr( $uid ); ?>-pack" value="<?php echo esc_attr( $g['key'] ); ?>"<?php checked( 'none', $g['key'] ); ?> data-gift-pack>
					<span class="go-box">
						<?php if ( $g['img'] ) : ?>
							<img src="<?php echo esc_url( $g['img'] ); ?>" alt="" width="64" height="64" loading="lazy">
						<?php else : ?>
							<span class="go-none"><?php echo genz_icon( 'box' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
						<?php endif; ?>
						<span class="go-text"><strong><?php echo esc_html( $g['label'] ); ?></strong><small><?php echo esc_html( $g['desc'] ); ?></small></span>
						<b class="go-price"><?php echo $g['price'] ? esc_html( '+ ' . genz_rs( $g['price'] ) ) : esc_html__( 'Free', 'genz' ); ?></b>
					</span></label>
			<?php endforeach; ?>
		</div>
		<label class="gift-toggle"><input type="checkbox" data-gift-note-on> <img src="<?php echo esc_url( GENZ_URI . '/assets/img/gift/card.webp' ); ?>" alt="" width="44" height="44" loading="lazy"> <span><?php esc_html_e( 'Add a free note card', 'genz' ); ?> <small><?php esc_html_e( 'Your message goes in the parcel', 'genz' ); ?></small></span></label>
		<div class="gift-note" data-gift-note-fields hidden>
			<div class="gn-form">
				<div class="field"><label for="<?php echo esc_attr( $uid ); ?>-to"><?php esc_html_e( 'To', 'genz' ); ?></label><input id="<?php echo esc_attr( $uid ); ?>-to" type="text" maxlength="40" placeholder="e.g. Ayesha" data-gift-field="to"></div>
				<div class="field"><label for="<?php echo esc_attr( $uid ); ?>-msg"><?php esc_html_e( 'Your message', 'genz' ); ?></label>
					<textarea id="<?php echo esc_attr( $uid ); ?>-msg" rows="3" maxlength="200" placeholder="Happy birthday! Hope you love it ✨" data-gift-field="note"></textarea>
					<small class="hint"><span data-gift-count>0</span>/200</small></div>
				<div class="field"><label for="<?php echo esc_attr( $uid ); ?>-from"><?php esc_html_e( 'From', 'genz' ); ?></label><input id="<?php echo esc_attr( $uid ); ?>-from" type="text" maxlength="40" placeholder="e.g. Sara" data-gift-field="from"></div>
			</div>
			<div class="gn-card" aria-hidden="true">
				<span class="gn-to">To <b data-gift-show="to">…</b></span>
				<p data-gift-show="note"><?php esc_html_e( 'Your message will appear here.', 'genz' ); ?></p>
				<span class="gn-from">— <b data-gift-show="from">…</b></span>
			</div>
		</div>
	</section>
	<?php
}

/**
 * Order summary rows shared by the bag and checkout pages (filled by app.js).
 */
function genz_summary_rows() {
	?>
	<div class="sum-row"><span><?php esc_html_e( 'Subtotal', 'genz' ); ?></span><b data-sum="subtotal">Rs 0</b></div>
	<div class="sum-row"><span><?php esc_html_e( 'Delivery', 'genz' ); ?></span><b data-sum="delivery"><?php esc_html_e( 'Free', 'genz' ); ?></b></div>
	<div class="sum-row" data-sum-row="gift" hidden><span data-gift-label><?php esc_html_e( 'Gift packaging', 'genz' ); ?></span><b data-sum="gift"><?php esc_html_e( 'Free', 'genz' ); ?></b></div>
	<div class="sum-row save-row" data-sum-row="saved" hidden><span><?php esc_html_e( 'You save', 'genz' ); ?></span><b data-sum="saved"></b></div>
	<div class="sum-total"><span><?php esc_html_e( 'Total', 'genz' ); ?></span><b data-sum="total">Rs 0</b></div>
	<?php
}
