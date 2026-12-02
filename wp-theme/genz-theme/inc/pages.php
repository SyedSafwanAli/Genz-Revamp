<?php
/**
 * Content pages: track-order lookup and helpers for page templates.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/** Add noindex for private browser/lookup pages. */
function genz_pages_robots( $robots ) {
	if ( is_page( array( 'wishlist', 'track-your-orders' ) ) ) {
		$robots['noindex'] = true;
	}
	return $robots;
}
add_filter( 'wp_robots', 'genz_pages_robots' );

/** Handle and validate a track-order form submission. */
function genz_track_order_request() {
	if ( 'POST' !== $_SERVER['REQUEST_METHOD'] || ! isset( $_POST['genz_track_nonce'] ) ) {
		return null;
	}
	$nonce = sanitize_text_field( wp_unslash( $_POST['genz_track_nonce'] ) );
	if ( ! wp_verify_nonce( $nonce, 'genz_track_order' ) ) {
		return array( 'error' => true );
	}
	$order_number = isset( $_POST['genz_order_number'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_order_number'] ) ) : '';
	$contact      = isset( $_POST['genz_contact'] ) ? sanitize_text_field( wp_unslash( $_POST['genz_contact'] ) ) : '';
	$order_number = ltrim( preg_replace( '/[^0-9]/', '', $order_number ), '0' );
	if ( '' === $order_number || '' === $contact || ! function_exists( 'wc_get_order' ) ) {
		return array( 'error' => true );
	}
	$order = wc_get_order( absint( $order_number ) );
	if ( ! $order ) {
		return array( 'error' => true );
	}
	$input_digits = preg_replace( '/\D+/', '', $contact );
	$phone_digits = preg_replace( '/\D+/', '', $order->get_billing_phone() );
	$phone_match  = strlen( $input_digits ) >= 10 && substr( $input_digits, -10 ) === substr( $phone_digits, -10 );
	$email_match  = is_email( $contact ) && 0 === strcasecmp( sanitize_email( $contact ), $order->get_billing_email() );
	return ( $phone_match || $email_match ) ? array( 'order' => $order ) : array( 'error' => true );
}

/** Print the lookup result without exposing order existence on failure. */
function genz_track_order_result( $result ) {
	if ( null === $result ) {
		return;
	}
	if ( ! empty( $result['error'] ) ) {
		echo '<p class="notice">' . esc_html__( "We couldn't find an order with those details", 'genz' ) . '</p>';
		return;
	}
	$order  = $result['order'];
	$status = $order->get_status();
	$lines  = array( 'processing' => "We're packing your order", 'completed' => 'Delivered', 'on-hold' => 'Waiting for confirmation', 'pending' => 'Waiting for confirmation', 'cancelled' => 'This order was cancelled', 'failed' => 'This order failed', 'refunded' => 'This order was refunded' );
	$line   = isset( $lines[ $status ] ) ? $lines[ $status ] : '';
	echo '<div class="notice">';
	echo '<strong>' . esc_html( sprintf( __( 'Order #%s', 'genz' ), $order->get_order_number() ) ) . '</strong>';
	echo '<br>' . esc_html( $order->get_date_created() ? wc_format_datetime( $order->get_date_created() ) : '' );
	echo '<br>' . esc_html( wc_get_order_status_name( $status ) );
	echo '<br>' . esc_html( sprintf( _n( '%d item', '%d items', $order->get_item_count(), 'genz' ), $order->get_item_count() ) );
	echo '<br>' . wp_kses_post( $order->get_formatted_order_total() );
	if ( $line ) {
		echo '<br>' . esc_html( $line );
	}
	echo '</div>';
}
