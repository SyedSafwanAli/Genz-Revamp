<?php
/**
 * Products → Add review: lets the shop add customer reviews (e.g. from WhatsApp) to a product.
 *
 * Reviews are normal WooCommerce reviews (Products → Reviews), so they show on the product page,
 * count toward the star rating and appear in the home page's "Our customers love us" section.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

add_action( 'admin_menu', 'genz_reviews_menu' );
/**
 * Add the submenu under Products.
 */
function genz_reviews_menu() {
	add_submenu_page( 'edit.php?post_type=product', 'Add review', 'Add review', 'moderate_comments', 'genz-add-review', 'genz_add_review_page' );
}

add_action( 'admin_post_genz_add_review', 'genz_save_review' );
/**
 * Save a review.
 */
function genz_save_review() {
	if ( ! current_user_can( 'moderate_comments' ) ) {
		wp_die( esc_html__( 'You are not allowed to add reviews.', 'genz' ) );
	}
	check_admin_referer( 'genz_add_review' );
	// phpcs:disable WordPress.Security.NonceVerification.Missing -- checked above.
	$pid    = absint( isset( $_POST['product'] ) ? $_POST['product'] : 0 );
	$name   = sanitize_text_field( wp_unslash( isset( $_POST['name'] ) ? $_POST['name'] : '' ) );
	$city   = sanitize_text_field( wp_unslash( isset( $_POST['city'] ) ? $_POST['city'] : '' ) );
	$rating = max( 1, min( 5, (int) ( isset( $_POST['rating'] ) ? $_POST['rating'] : 5 ) ) );
	$text   = sanitize_textarea_field( wp_unslash( isset( $_POST['review'] ) ? $_POST['review'] : '' ) );
	$date   = sanitize_text_field( wp_unslash( isset( $_POST['date'] ) ? $_POST['date'] : '' ) );
	// phpcs:enable
	$back = admin_url( 'edit.php?post_type=product&page=genz-add-review' );
	if ( ! $pid || 'product' !== get_post_type( $pid ) || '' === $name || '' === $text ) {
		wp_safe_redirect( add_query_arg( 'genz_err', 1, $back ) );
		exit;
	}
	$when = $date && strtotime( $date ) ? gmdate( 'Y-m-d H:i:s', strtotime( $date . ' 12:00:00' ) ) : current_time( 'mysql' );
	$id   = wp_insert_comment(
		array(
			'comment_post_ID'  => $pid,
			'comment_author'   => $city ? $name . ', ' . $city : $name,
			'comment_content'  => $text,
			'comment_type'     => 'review',
			'comment_approved' => 1,
			'comment_date'     => $when,
			'comment_date_gmt' => get_gmt_from_date( $when ),
			'user_id'          => 0,
		)
	);
	if ( $id ) {
		update_comment_meta( $id, 'rating', $rating );
		update_comment_meta( $id, 'verified', 0 );
		if ( class_exists( 'WC_Comments' ) ) {
			WC_Comments::clear_transients( $pid );
		}
	}
	wp_safe_redirect( add_query_arg( 'genz_added', $id ? 1 : 0, $back ) );
	exit;
}

/**
 * The form.
 */
function genz_add_review_page() {
	$products = wc_get_products(
		array(
			'status'  => 'publish',
			'limit'   => -1,
			'orderby' => 'title',
			'order'   => 'ASC',
		)
	);
	?>
	<div class="wrap">
		<h1>Add a customer review</h1>
		<?php if ( isset( $_GET['genz_added'] ) ) : // phpcs:ignore WordPress.Security.NonceVerification.Recommended -- display only. ?>
			<div class="notice notice-success is-dismissible"><p>Review added. It is live on the product page. Edit or delete reviews under Products → Reviews.</p></div>
		<?php elseif ( isset( $_GET['genz_err'] ) ) : // phpcs:ignore WordPress.Security.NonceVerification.Recommended ?>
			<div class="notice notice-error"><p>Please choose a product and fill in the name and the review.</p></div>
		<?php endif; ?>
		<p>Add reviews customers sent you (WhatsApp, Instagram, calls). They show on the product page, in the star rating and on the home page once there are at least 3.</p>
		<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
			<input type="hidden" name="action" value="genz_add_review">
			<?php wp_nonce_field( 'genz_add_review' ); ?>
			<table class="form-table" role="presentation">
				<tr><th scope="row"><label for="genz-r-product">Product</label></th><td>
					<select id="genz-r-product" name="product" required>
						<option value="">Choose a product…</option>
						<?php foreach ( $products as $p ) : ?>
							<option value="<?php echo esc_attr( $p->get_id() ); ?>"><?php echo esc_html( $p->get_name() ); ?></option>
						<?php endforeach; ?>
					</select></td></tr>
				<tr><th scope="row"><label for="genz-r-name">Customer name</label></th><td><input class="regular-text" id="genz-r-name" name="name" required placeholder="e.g. Ayesha"></td></tr>
				<tr><th scope="row"><label for="genz-r-city">City <span class="description">(optional)</span></label></th><td><input class="regular-text" id="genz-r-city" name="city" placeholder="e.g. Lahore"></td></tr>
				<tr><th scope="row"><label for="genz-r-rating">Stars</label></th><td>
					<select id="genz-r-rating" name="rating">
						<?php for ( $i = 5; $i >= 1; $i-- ) : ?>
							<option value="<?php echo esc_attr( $i ); ?>"><?php echo esc_html( str_repeat( '★', $i ) . ' (' . $i . ')' ); ?></option>
						<?php endfor; ?>
					</select></td></tr>
				<tr><th scope="row"><label for="genz-r-text">Review</label></th><td><textarea class="large-text" rows="4" id="genz-r-text" name="review" required></textarea></td></tr>
				<tr><th scope="row"><label for="genz-r-date">Date <span class="description">(optional)</span></label></th><td><input type="date" id="genz-r-date" name="date"></td></tr>
			</table>
			<?php submit_button( 'Add review' ); ?>
		</form>
	</div>
	<?php
}
