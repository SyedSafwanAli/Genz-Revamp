<?php
/**
 * Customer accounts: register with name + mobile + email + password, log in with mobile or email.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Digits of a Pakistani mobile number in one form (03XXXXXXXXX), or '' if it is not one.
 *
 * @param string $raw Input.
 * @return string
 */
function genz_norm_phone( $raw ) {
	$d = preg_replace( '/\D+/', '', (string) $raw );
	if ( preg_match( '/^(?:92|0092)?0?(3\d{9})$/', $d, $m ) ) {
		return '0' . $m[1];
	}
	return '';
}

add_filter( 'authenticate', 'genz_login_with_phone', 25, 3 );
/**
 * Let customers log in with the mobile number saved on their account.
 *
 * @param WP_User|WP_Error|null $user     Result so far.
 * @param string                $username What was typed.
 * @param string                $password Password.
 * @return WP_User|WP_Error|null
 */
function genz_login_with_phone( $user, $username, $password ) {
	if ( $user instanceof WP_User || '' === $password ) {
		return $user;
	}
	$phone = genz_norm_phone( $username );
	if ( ! $phone ) {
		return $user;
	}
	$found = get_users(
		array(
			'meta_key'   => 'genz_phone', // phpcs:ignore WordPress.DB.SlowDBQuery -- one indexed lookup at login.
			'meta_value' => $phone, // phpcs:ignore WordPress.DB.SlowDBQuery
			'number'     => 1,
			'fields'     => 'all',
		)
	);
	if ( ! $found ) {
		return $user;
	}
	return wp_authenticate_username_password( null, $found[0]->user_login, $password );
}

add_action( 'woocommerce_register_post', 'genz_validate_registration', 10, 3 );
/**
 * Check the extra registration fields.
 *
 * @param string   $username Username.
 * @param string   $email    Email.
 * @param WP_Error $errors   Errors.
 */
function genz_validate_registration( $username, $email, $errors ) {
	// phpcs:disable WordPress.Security.NonceVerification.Missing -- WooCommerce checked its registration nonce.
	$name  = isset( $_POST['genz_name'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_name'] ) ) : '';
	$phone = genz_norm_phone( isset( $_POST['genz_phone'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_phone'] ) ) : '' );
	// phpcs:enable
	if ( strlen( $name ) < 3 ) {
		$errors->add( 'genz_name', 'Please enter your full name.' );
	}
	if ( ! $phone ) {
		$errors->add( 'genz_phone', 'Enter a valid mobile number, e.g. 0335 3210988.' );
	} elseif ( get_users( array( 'meta_key' => 'genz_phone', 'meta_value' => $phone, 'number' => 1, 'fields' => 'ID' ) ) ) { // phpcs:ignore WordPress.DB.SlowDBQuery
		$errors->add( 'genz_phone', 'An account with this mobile number already exists. Please log in.' );
	}
}

add_action( 'woocommerce_created_customer', 'genz_save_registration' );
/**
 * Save name and mobile on the new account (and as the billing details for checkout).
 *
 * @param int $customer_id User ID.
 */
function genz_save_registration( $customer_id ) {
	// phpcs:disable WordPress.Security.NonceVerification.Missing
	$name  = isset( $_POST['genz_name'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_name'] ) ) : '';
	$phone = genz_norm_phone( isset( $_POST['genz_phone'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_phone'] ) ) : '' );
	// phpcs:enable
	$parts = explode( ' ', trim( $name ), 2 );
	update_user_meta( $customer_id, 'first_name', $parts[0] );
	update_user_meta( $customer_id, 'billing_first_name', $parts[0] );
	if ( isset( $parts[1] ) ) {
		update_user_meta( $customer_id, 'last_name', $parts[1] );
		update_user_meta( $customer_id, 'billing_last_name', $parts[1] );
	}
	if ( $phone ) {
		update_user_meta( $customer_id, 'genz_phone', $phone );
		update_user_meta( $customer_id, 'billing_phone', $phone );
	}
}

add_action( 'woocommerce_checkout_update_user_meta', 'genz_sync_phone_after_checkout' );
/**
 * Keep the login phone in step with the phone used at checkout.
 *
 * @param int $customer_id User ID.
 */
function genz_sync_phone_after_checkout( $customer_id ) {
	$phone = genz_norm_phone( get_user_meta( $customer_id, 'billing_phone', true ) );
	if ( ! $phone || get_user_meta( $customer_id, 'genz_phone', true ) === $phone ) {
		return;
	}
	$taken = get_users( array( 'meta_key' => 'genz_phone', 'meta_value' => $phone, 'number' => 1, 'fields' => 'ID', 'exclude' => array( $customer_id ) ) ); // phpcs:ignore WordPress.DB.SlowDBQuery
	if ( ! $taken ) {
		update_user_meta( $customer_id, 'genz_phone', $phone );
	}
}

add_filter( 'woocommerce_account_menu_items', 'genz_account_menu' );
/**
 * Account menu: orders, addresses, account details, log out.
 *
 * @param array $items Menu items.
 * @return array
 */
function genz_account_menu( $items ) {
	unset( $items['downloads'], $items['payment-methods'] );
	if ( isset( $items['edit-address'] ) ) {
		$items['edit-address'] = 'Address';
	}
	return $items;
}
