<?php
/**
 * The bag: keeps WooCommerce's cart in step with the bag drawer in the browser.
 *
 * The browser keeps the bag for instant updates and sends the whole bag to one endpoint
 * (/?wc-ajax=genz_bag) after every change. The server rebuilds WooCommerce's cart to match
 * and answers with the cart as it really is (stock and prices checked), which the browser adopts.
 *
 * A bag line is a product {id, qty} or a look-builder set {id: "set-…", type: "set", items: [ids], pack, qty}.
 * Set pieces are normal cart items tagged with the set id. Gift packaging and the note card live in the
 * WooCommerce session; packaging prices are added as fees and everything is saved on the order.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Gift packaging option by key (falls back to "none").
 *
 * @param string $key Option key.
 * @return array
 */
function genz_gift_option( $key ) {
	foreach ( genz_gift_options() as $g ) {
		if ( $g['key'] === $key ) {
			return $g;
		}
	}
	return genz_gift_options()[0];
}

/**
 * Order-level gift state from the session.
 *
 * @return array pack, noteOn, to, note, from.
 */
function genz_session_gift() {
	$g = WC()->session ? WC()->session->get( 'genz_gift' ) : null;
	return wp_parse_args(
		is_array( $g ) ? $g : array(),
		array(
			'pack'   => 'none',
			'noteOn' => false,
			'to'     => '',
			'note'   => '',
			'from'   => '',
		)
	);
}

/**
 * Clean gift data sent by the browser.
 *
 * @param mixed $g Raw data.
 * @return array
 */
function genz_clean_gift( $g ) {
	$g = is_array( $g ) ? $g : array();
	return array(
		'pack'   => genz_gift_option( isset( $g['pack'] ) ? sanitize_key( $g['pack'] ) : 'none' )['key'],
		'noteOn' => ! empty( $g['noteOn'] ),
		'to'     => mb_substr( sanitize_text_field( isset( $g['to'] ) ? $g['to'] : '' ), 0, 40 ),
		'note'   => mb_substr( sanitize_textarea_field( isset( $g['note'] ) ? $g['note'] : '' ), 0, 200 ),
		'from'   => mb_substr( sanitize_text_field( isset( $g['from'] ) ? $g['from'] : '' ), 0, 40 ),
	);
}

/**
 * The cart as bag lines for the browser.
 *
 * @return array
 */
function genz_cart_to_bag() {
	$lines = array();
	$sets  = array();
	foreach ( WC()->cart->get_cart() as $item ) {
		$pid = (string) $item['product_id'];
		$qty = (int) $item['quantity'];
		if ( ! empty( $item['genz_set'] ) ) {
			$sid = (string) $item['genz_set'];
			if ( ! isset( $sets[ $sid ] ) ) {
				$sets[ $sid ]    = count( $lines );
				$lines[]         = array(
					'id'    => $sid,
					'type'  => 'set',
					'items' => array(),
					'pack'  => isset( $item['genz_pack'] ) ? (string) $item['genz_pack'] : 'none',
					'qty'   => $qty,
				);
			}
			$lines[ $sets[ $sid ] ]['items'][] = $pid;
		} else {
			$lines[] = array(
				'id'  => $pid,
				'qty' => $qty,
			);
		}
	}
	return $lines;
}

/**
 * Rebuild WooCommerce's cart from the browser's bag.
 *
 * @param array $bag Bag lines.
 */
function genz_bag_to_cart( $bag ) {
	$cart = WC()->cart;
	$cart->empty_cart( false );
	foreach ( array_slice( (array) $bag, 0, 40 ) as $line ) {
		if ( ! is_array( $line ) ) {
			continue;
		}
		$qty = max( 1, min( 9, isset( $line['qty'] ) ? (int) $line['qty'] : 1 ) );
		if ( isset( $line['type'] ) && 'set' === $line['type'] ) {
			$items = array_slice( array_filter( array_map( 'absint', isset( $line['items'] ) ? (array) $line['items'] : array() ) ), 0, 6 );
			if ( ! $items ) {
				continue;
			}
			$pack = genz_gift_option( isset( $line['pack'] ) ? sanitize_key( $line['pack'] ) : 'none' )['key'];
			$sid  = 'set-' . implode( '-', $items ) . '-' . $pack;
			foreach ( $items as $pid ) {
				$cart->add_to_cart( $pid, $qty, 0, array(), array( 'genz_set' => $sid, 'genz_pack' => $pack ) );
			}
		} else {
			$pid = absint( isset( $line['id'] ) ? $line['id'] : 0 );
			if ( $pid ) {
				$cart->add_to_cart( $pid, $qty );
			}
		}
	}
	wc_clear_notices(); // Stock messages are reflected in the answer instead.
}

/**
 * State for the browser.
 *
 * @return array
 */
function genz_bag_state() {
	WC()->cart->calculate_totals();
	return array(
		'bag'   => genz_cart_to_bag(),
		'gift'  => genz_session_gift(),
		'total' => (float) WC()->cart->get_total( 'edit' ),
	);
}

add_action( 'wc_ajax_genz_bag', 'genz_ajax_bag' );
/**
 * GET: the current bag. POST (JSON body {bag, gift}): replace the bag, then answer with the result.
 */
function genz_ajax_bag() {
	if ( ! WC()->cart ) {
		wp_send_json_error( null, 500 );
	}
	nocache_headers();
	if ( 'POST' === $_SERVER['REQUEST_METHOD'] ) { // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- method name only.
		// No nonce (pages may be cached), but a custom header: browsers only send it from this site's own scripts.
		if ( empty( $_SERVER['HTTP_X_GENZ_BAG'] ) ) {
			wp_send_json_error( null, 403 );
		}
		$body = json_decode( (string) file_get_contents( 'php://input' ), true );
		$body = is_array( $body ) ? $body : array();
		if ( ! WC()->session->has_session() ) {
			WC()->session->set_customer_session_cookie( true );
		}
		if ( isset( $body['gift'] ) ) {
			WC()->session->set( 'genz_gift', genz_clean_gift( $body['gift'] ) );
		}
		if ( isset( $body['bag'] ) ) {
			genz_bag_to_cart( $body['bag'] );
		}
	}
	wp_send_json_success( genz_bag_state() );
}

// Keep set data when a set piece is in the cart (WooCommerce stores extra keys as given; we only make sure they survive the session).
add_filter(
	'woocommerce_get_cart_item_from_session',
	function ( $item, $values ) {
		foreach ( array( 'genz_set', 'genz_pack' ) as $k ) {
			if ( isset( $values[ $k ] ) ) {
				$item[ $k ] = $values[ $k ];
			}
		}
		return $item;
	},
	10,
	2
);

add_action( 'woocommerce_cart_calculate_fees', 'genz_gift_fees' );
/**
 * Packaging fees: one for the order's gift packaging, one per gift set from the look builder.
 *
 * @param WC_Cart $cart Cart.
 */
function genz_gift_fees( $cart ) {
	if ( $cart->is_empty() ) {
		return;
	}
	$g = genz_gift_option( genz_session_gift()['pack'] );
	if ( $g['price'] > 0 ) {
		$cart->add_fee( 'Gift packaging: ' . $g['label'], $g['price'] );
	}
	$seen = array();
	foreach ( $cart->get_cart() as $item ) {
		if ( empty( $item['genz_set'] ) || isset( $seen[ $item['genz_set'] ] ) ) {
			continue;
		}
		$seen[ $item['genz_set'] ] = true;
		$pk                        = genz_gift_option( isset( $item['genz_pack'] ) ? $item['genz_pack'] : 'none' );
		if ( $pk['price'] > 0 ) {
			$cart->add_fee( sprintf( 'Gift set packaging: %s (×%d)', $pk['label'], (int) $item['quantity'] ), $pk['price'] * (int) $item['quantity'] );
		}
	}
}

add_action( 'woocommerce_checkout_create_order_line_item', 'genz_line_item_meta', 10, 3 );
/**
 * Mark set pieces on the order so the shop knows to pack them together.
 *
 * @param WC_Order_Item_Product $item Order item.
 * @param string                $key  Cart item key.
 * @param array                 $values Cart item.
 */
function genz_line_item_meta( $item, $key, $values ) {
	if ( ! empty( $values['genz_set'] ) ) {
		$pk = genz_gift_option( isset( $values['genz_pack'] ) ? $values['genz_pack'] : 'none' );
		$item->add_meta_data( 'Look set', 'none' === $pk['key'] ? 'Your look' : 'Gift set (' . $pk['label'] . ')', true );
		$item->add_meta_data( '_genz_set', $values['genz_set'], true );
	}
}

add_action( 'woocommerce_checkout_create_order', 'genz_order_gift_meta' );
/**
 * Save the gift packaging and note card on the order.
 *
 * @param WC_Order $order Order.
 */
function genz_order_gift_meta( $order ) {
	$g = genz_session_gift();
	if ( 'none' !== $g['pack'] ) {
		$order->update_meta_data( '_genz_gift_pack', $g['pack'] );
	}
	if ( $g['noteOn'] && '' !== trim( $g['note'] ) ) {
		$order->update_meta_data( '_genz_gift_to', $g['to'] );
		$order->update_meta_data( '_genz_gift_note', $g['note'] );
		$order->update_meta_data( '_genz_gift_from', $g['from'] );
	}
}

add_action( 'woocommerce_checkout_order_processed', 'genz_clear_gift_after_order' );
/**
 * Start fresh after an order.
 */
function genz_clear_gift_after_order() {
	if ( WC()->session ) {
		WC()->session->set( 'genz_gift', null );
	}
}

add_action( 'woocommerce_admin_order_data_after_shipping_address', 'genz_admin_gift_box' );
/**
 * Show the gift packaging and note card to the shop on the order screen.
 *
 * @param WC_Order $order Order.
 */
function genz_admin_gift_box( $order ) {
	$pack = $order->get_meta( '_genz_gift_pack' );
	$note = $order->get_meta( '_genz_gift_note' );
	if ( ! $pack && ! $note ) {
		return;
	}
	echo '<div class="genz-gift"><h3>Gift</h3>';
	if ( $pack ) {
		echo '<p><strong>Packaging:</strong> ' . esc_html( genz_gift_option( $pack )['label'] ) . '</p>';
	}
	if ( $note ) {
		printf(
			'<p><strong>Note card</strong><br>To: %s<br>%s<br>From: %s</p>',
			esc_html( $order->get_meta( '_genz_gift_to' ) ),
			nl2br( esc_html( $note ) ),
			esc_html( $order->get_meta( '_genz_gift_from' ) )
		);
	}
	echo '</div>';
}

add_action( 'wp_enqueue_scripts', 'genz_trim_woocommerce_scripts', 99 );
/**
 * The theme talks to the cart itself, so WooCommerce's jQuery cart scripts are not needed.
 * Order attribution (where a customer came from) stays on.
 */
function genz_trim_woocommerce_scripts() {
	foreach ( array( 'wc-cart-fragments', 'wc-add-to-cart', 'woocommerce', 'wc-cart', 'wc-checkout', 'wc-add-to-cart-variation', 'selectWoo', 'select2' ) as $h ) {
		wp_dequeue_script( $h );
	}
	wp_dequeue_style( 'select2' );
}
