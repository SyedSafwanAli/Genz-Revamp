<?php
/**
 * Thank-you page with a printable receipt.
 *
 * Overrides WooCommerce's checkout/thankyou.php (template version 11.2.0).
 *
 * @package GenZ
 *
 * @var WC_Order|false $order
 */

defined( 'ABSPATH' ) || exit;

if ( ! $order ) :
	?>
	<div class="wrap pg"><div class="empty big"><h1 class="pg-title"><?php esc_html_e( 'No recent order', 'genz' ); ?></h1>
		<p><?php esc_html_e( "We couldn't find this order.", 'genz' ); ?></p>
		<a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Shop jewellery', 'genz' ); ?></a></div></div>
	<?php
	return;
endif;

do_action( 'woocommerce_before_thankyou', $order->get_id() );

$genz_printer = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/></svg>';
$genz_failed  = $order->has_status( 'failed' );
$genz_first   = $order->get_billing_first_name();
$genz_phone   = $order->get_billing_phone();
$genz_sub     = 0;
$genz_reg     = 0;

// Group set pieces into one receipt row.
$genz_rows = array();
foreach ( $order->get_items() as $genz_item ) {
	/** @var WC_Order_Item_Product $genz_item */
	$genz_prod = $genz_item->get_product();
	$genz_qty  = (int) $genz_item->get_quantity();
	$genz_line = (float) $genz_item->get_total();
	$genz_r    = $genz_prod ? (float) $genz_prod->get_regular_price() * $genz_qty : $genz_line;
	$genz_sub += $genz_line;
	$genz_reg += max( $genz_r, $genz_line );
	$genz_set  = (string) $genz_item->get_meta( '_genz_set' );
	$genz_key  = $genz_set ? $genz_set : 'i' . $genz_item->get_id();
	if ( ! isset( $genz_rows[ $genz_key ] ) ) {
		$genz_rows[ $genz_key ] = array(
			'set'   => (bool) $genz_set,
			'label' => $genz_set ? (string) $genz_item->get_meta( 'Look set' ) : $genz_item->get_name(),
			'qty'   => $genz_qty,
			'total' => 0,
			'img'   => $genz_prod ? genz_img_url( $genz_prod->get_image_id(), 'genz-thumb' ) : '',
			'unit'  => $genz_qty ? $genz_line / $genz_qty : $genz_line,
			'reg'   => $genz_prod ? (float) $genz_prod->get_regular_price() : 0,
			'items' => array(),
		);
	}
	$genz_rows[ $genz_key ]['total'] += $genz_line;
	$genz_rows[ $genz_key ]['items'][] = array( $genz_item->get_name(), $genz_qty ? $genz_line / $genz_qty : $genz_line );
}
$genz_pack = $order->get_meta( '_genz_gift_pack' );
$genz_note = $order->get_meta( '_genz_gift_note' );
?>
<div class="wrap pg">
	<div class="ty" id="ty" data-server>
		<div class="ty-hero no-print">
			<span class="ty-ic"><?php echo genz_icon( $genz_failed ? 'close' : 'check' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
			<?php if ( $genz_failed ) : ?>
				<h1 class="pg-title"><?php esc_html_e( 'Your order could not be placed', 'genz' ); ?></h1>
				<p class="pg-sub"><?php esc_html_e( 'Please try again, or WhatsApp us and we will place it for you.', 'genz' ); ?></p>
			<?php else : ?>
				<h1 class="pg-title"><?php esc_html_e( 'Thank you', 'genz' ); ?><?php echo $genz_first ? ', ' . esc_html( $genz_first ) : ''; ?>!</h1>
				<p class="pg-sub"><?php esc_html_e( "Your order has been placed. We'll keep you posted on", 'genz' ); ?> <b><?php echo esc_html( $genz_phone ? $genz_phone : __( 'your phone', 'genz' ) ); ?></b>.</p>
			<?php endif; ?>
			<div class="ty-actions">
				<button class="btn btn-dark" type="button" data-print><?php echo $genz_printer; // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Print / Save as PDF', 'genz' ); ?></button>
				<a class="btn btn-outline" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Continue shopping', 'genz' ); ?></a>
			</div>
		</div>

		<article class="receipt" id="receipt" aria-label="<?php esc_attr_e( 'Order receipt', 'genz' ); ?>">
			<header class="rc-head">
				<div class="rc-brand"><span class="rc-logo">GEN <b>Z</b></span><small>JEWELLERY</small></div>
				<div class="rc-meta">
					<span class="rc-tag"><?php esc_html_e( 'Order receipt', 'genz' ); ?></span>
					<b>#<?php echo esc_html( $order->get_order_number() ); ?></b>
					<small><?php echo esc_html( wc_format_datetime( $order->get_date_created(), 'j M Y, g:i a' ) ); ?></small>
				</div>
			</header>

			<div class="rc-status no-print-hide">
				<span class="rc-dot"></span> <b><?php echo esc_html( wc_get_order_status_name( $order->get_status() ) ); ?></b> · <?php esc_html_e( 'Pay cash when your order arrives', 'genz' ); ?>
			</div>

			<div class="rc-grid">
				<section><h3><?php esc_html_e( 'Deliver to', 'genz' ); ?></h3>
					<p><b><?php echo esc_html( $order->get_formatted_billing_full_name() ); ?></b><br>
						<?php echo esc_html( trim( $order->get_billing_address_1() . ', ' . $order->get_billing_city(), ', ' ) ); ?><br>
						<?php echo esc_html( $genz_phone ); ?>
						<?php if ( $order->get_billing_email() ) : ?><br><?php echo esc_html( $order->get_billing_email() ); ?><?php endif; ?></p>
					<?php if ( $order->get_customer_note() ) : ?>
						<p class="rc-notes"><small><?php esc_html_e( 'Notes:', 'genz' ); ?></small> <?php echo esc_html( $order->get_customer_note() ); ?></p>
					<?php endif; ?>
				</section>
				<section><h3><?php esc_html_e( 'Payment', 'genz' ); ?></h3>
					<p><b><?php echo esc_html( $order->get_payment_method_title() ? $order->get_payment_method_title() : 'Cash on Delivery' ); ?></b><br><?php esc_html_e( 'Pay in cash when your order arrives', 'genz' ); ?></p>
					<h3><?php esc_html_e( 'Delivery', 'genz' ); ?></h3>
					<p><?php echo esc_html( 'Free delivery · ' . genz_opt( 'delivery_days' ) ); ?></p>
				</section>
			</div>

			<section class="rc-items">
				<h3><?php esc_html_e( 'Items', 'genz' ); ?></h3>
				<div>
					<?php foreach ( $genz_rows as $genz_row ) : ?>
						<div class="rc-row">
							<?php if ( $genz_row['img'] ) : ?><img src="<?php echo esc_url( $genz_row['img'] ); ?>" alt="" width="56" height="56"><?php endif; ?>
							<?php if ( $genz_row['set'] ) : ?>
								<div class="rc-name"><b><?php echo esc_html( false !== strpos( $genz_row['label'], 'Gift' ) ? '🎁 ' . $genz_row['label'] : '✦ ' . $genz_row['label'] ); ?></b> · <?php echo esc_html( count( $genz_row['items'] ) . ' pieces' ); ?></div>
								<span class="rc-qty">× <?php echo esc_html( $genz_row['qty'] ); ?></span><b class="rc-price"><?php echo esc_html( genz_rs( $genz_row['total'] ) ); ?></b>
								<ul class="rc-sub">
									<?php foreach ( $genz_row['items'] as $genz_si ) : ?>
										<li><span><?php echo esc_html( $genz_si[0] ); ?></span><span><?php echo esc_html( genz_rs( $genz_si[1] ) ); ?></span></li>
									<?php endforeach; ?>
								</ul>
							<?php else : ?>
								<div class="rc-name"><b><?php echo esc_html( $genz_row['label'] ); ?></b>
									<small><?php echo esc_html( genz_rs( $genz_row['unit'] ) . ' each' ); ?><?php if ( $genz_row['reg'] > $genz_row['unit'] ) : ?> · <del><?php echo esc_html( genz_rs( $genz_row['reg'] ) ); ?></del><?php endif; ?></small></div>
								<span class="rc-qty">× <?php echo esc_html( $genz_row['qty'] ); ?></span><b class="rc-price"><?php echo esc_html( genz_rs( $genz_row['total'] ) ); ?></b>
							<?php endif; ?>
						</div>
					<?php endforeach; ?>
				</div>
			</section>

			<?php if ( $genz_pack || $genz_note ) : ?>
				<section class="rc-gift">
					<h3><?php esc_html_e( 'Gift', 'genz' ); ?></h3>
					<p><?php echo $genz_pack ? esc_html( 'Packed in: ' . genz_gift_option( $genz_pack )['label'] ) : esc_html__( 'Standard packaging', 'genz' ); ?></p>
					<?php if ( $genz_note ) : ?>
						<div class="gn-card rc-card">
							<span class="gn-to">To <b><?php echo esc_html( $order->get_meta( '_genz_gift_to' ) ? $order->get_meta( '_genz_gift_to' ) : '…' ); ?></b></span>
							<p><?php echo esc_html( $genz_note ); ?></p>
							<span class="gn-from">— <b><?php echo esc_html( $order->get_meta( '_genz_gift_from' ) ? $order->get_meta( '_genz_gift_from' ) : '…' ); ?></b></span>
						</div>
					<?php endif; ?>
				</section>
			<?php endif; ?>

			<section class="rc-totals">
				<div><span><?php esc_html_e( 'Subtotal', 'genz' ); ?></span><b><?php echo esc_html( genz_rs( $genz_sub ) ); ?></b></div>
				<div><span><?php esc_html_e( 'Delivery', 'genz' ); ?></span><b><?php echo (float) $order->get_shipping_total() > 0 ? esc_html( genz_rs( $order->get_shipping_total() ) ) : esc_html__( 'Free', 'genz' ); ?></b></div>
				<?php foreach ( $order->get_fees() as $genz_fee ) : ?>
					<div><span><?php echo esc_html( $genz_fee->get_name() ); ?></span><b><?php echo esc_html( genz_rs( $genz_fee->get_total() ) ); ?></b></div>
				<?php endforeach; ?>
				<?php if ( $genz_reg > $genz_sub ) : ?>
					<div class="rc-save"><span><?php esc_html_e( 'You saved', 'genz' ); ?></span><b><?php echo esc_html( genz_rs( $genz_reg - $genz_sub ) ); ?></b></div>
				<?php endif; ?>
				<div class="rc-total"><span><?php esc_html_e( 'Total', 'genz' ); ?> <small><?php esc_html_e( 'to pay on delivery', 'genz' ); ?></small></span><b><?php echo esc_html( genz_rs( $order->get_total() ) ); ?></b></div>
			</section>

			<footer class="rc-foot">
				<p><?php echo esc_html( sprintf( 'Questions about your order? WhatsApp %s or email %s.', genz_opt( 'phone' ), genz_opt( 'email' ) ) ); ?></p>
				<p><?php echo esc_html( sprintf( 'Returns accepted within %d days of delivery for unused items in original packaging.', genz_opt( 'return_days' ) ) ); ?></p>
			</footer>
		</article>

		<ol class="ty-steps no-print">
			<li><b><?php esc_html_e( 'Order placed', 'genz' ); ?></b><span><?php esc_html_e( "We've received your order.", 'genz' ); ?></span></li>
			<li><b><?php esc_html_e( 'Packed with care', 'genz' ); ?></b><span><?php esc_html_e( 'Quality-checked and packed for delivery.', 'genz' ); ?></span></li>
			<li><b><?php esc_html_e( 'On its way', 'genz' ); ?></b><span><?php echo esc_html( 'Delivered to your door in ' . genz_opt( 'delivery_days' ) . '.' ); ?></span></li>
		</ol>
		<div class="ty-actions no-print">
			<a class="btn btn-outline" href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Questions? WhatsApp us', 'genz' ); ?></a>
			<?php $genz_track = get_page_by_path( 'track-your-orders' ); ?>
			<?php if ( $genz_track ) : ?>
				<a class="btn btn-outline" href="<?php echo esc_url( get_permalink( $genz_track ) ); ?>"><?php esc_html_e( 'Track order', 'genz' ); ?></a>
			<?php endif; ?>
		</div>
	</div>
</div>
<?php
do_action( 'woocommerce_thankyou', $order->get_id() );
