<?php
/**
 * Site footer, mobile bottom nav, menu + bag panels, toast and WhatsApp button.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

$genz_shop    = wc_get_page_permalink( 'shop' );
$genz_account = wc_get_page_permalink( 'myaccount' );
$genz_check   = wc_get_checkout_url();
$genz_cart    = wc_get_cart_url();
$genz_page    = function ( $slug ) {
	$p = get_page_by_path( $slug );
	return $p ? get_permalink( $p ) : home_url( user_trailingslashit( $slug ) );
};
?>
</main>

<?php if ( genz_is_checkout_form() ) : ?>
<footer class="footer footer-min"><div class="wrap footer-bottom">
	<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> Gen Z Jewellery · Developed by <a href="https://www.thetechio.com/" rel="noopener" target="_blank">The Tech IO</a></span>
	<span><a href="<?php echo esc_url( genz_wa_url() ); ?>">WhatsApp <?php echo esc_html( genz_opt( 'phone' ) ); ?></a></span>
</div></footer>
<?php else : ?>
<footer class="footer">
	<div class="wrap">
		<div class="footer-grid">
			<div class="footer-about">
				<?php genz_logo(); ?>
				<p><?php esc_html_e( 'Trendy, affordable jewellery for Gen Z, delivered all over Pakistan.', 'genz' ); ?></p>
			</div>
			<div><h3><?php esc_html_e( 'Shop', 'genz' ); ?></h3>
				<?php
				if ( has_nav_menu( 'footer_shop' ) ) {
					wp_nav_menu( array( 'theme_location' => 'footer_shop', 'container' => false, 'depth' => 1 ) );
				} else {
					?>
					<ul>
						<li><a href="<?php echo esc_url( genz_cat_url( 'new' ) ); ?>">New arrivals</a></li>
						<li><a href="<?php echo esc_url( genz_cat_url( 'women' ) ); ?>">Women</a></li>
						<li><a href="<?php echo esc_url( genz_cat_url( 'men' ) ); ?>">Men</a></li>
						<li><a href="<?php echo esc_url( genz_cat_url( 'islamic' ) ); ?>">Islamic</a></li>
						<li><a href="<?php echo esc_url( genz_cat_url( 'sale' ) ); ?>">Sale</a></li>
					</ul>
				<?php } ?>
			</div>
			<div><h3><?php esc_html_e( 'Help', 'genz' ); ?></h3>
				<?php
				if ( has_nav_menu( 'footer_help' ) ) {
					wp_nav_menu( array( 'theme_location' => 'footer_help', 'container' => false, 'depth' => 1 ) );
				} else {
					?>
					<ul>
						<li><a href="<?php echo esc_url( $genz_page( 'track-your-orders' ) ); ?>">Track order</a></li>
						<li><a href="<?php echo esc_url( $genz_page( 'refund-policy' ) ); ?>">Returns &amp; refunds</a></li>
						<li><a href="<?php echo esc_url( $genz_page( 'privacy-policy' ) ); ?>">Privacy policy</a></li>
						<li><a href="<?php echo esc_url( $genz_page( 'contact-us' ) ); ?>">Contact us</a></li>
						<li><a href="<?php echo esc_url( $genz_page( 'about-us' ) ); ?>">About us</a></li>
					</ul>
				<?php } ?>
			</div>
			<div><h3><?php esc_html_e( 'Contact', 'genz' ); ?></h3><ul>
				<li><a href="tel:<?php echo esc_attr( genz_opt( 'phone_intl' ) ); ?>"><?php echo esc_html( genz_opt( 'phone' ) ); ?></a></li>
				<li><a href="<?php echo esc_url( genz_wa_url() ); ?>">WhatsApp</a></li>
				<li><a href="mailto:<?php echo esc_attr( genz_opt( 'email' ) ); ?>"><?php esc_html_e( 'Email us', 'genz' ); ?></a></li>
				<li><a href="<?php echo esc_url( genz_opt( 'instagram' ) ); ?>">Instagram</a></li>
				<li><a href="<?php echo esc_url( genz_opt( 'tiktok' ) ); ?>">TikTok</a></li>
			</ul></div>
		</div>
		<div class="footer-bottom">
			<span>© <?php echo esc_html( gmdate( 'Y' ) ); ?> Gen Z Jewellery · <?php echo esc_html( genz_opt( 'city' ) ); ?></span>
			<span class="dev-credit">Developed by <a href="https://www.thetechio.com/" rel="noopener" target="_blank">The Tech IO</a></span>
			<div class="pay"><span><?php esc_html_e( 'Cash on Delivery', 'genz' ); ?></span></div>
		</div>
	</div>
</footer>

<nav class="bottom-nav" aria-label="<?php esc_attr_e( 'Quick links', 'genz' ); ?>">
	<a<?php echo is_front_page() ? ' class="current" aria-current="page"' : ''; ?> href="<?php echo esc_url( home_url( '/' ) ); ?>"><?php echo genz_icon( 'home' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><?php esc_html_e( 'Home', 'genz' ); ?></a>
	<a<?php echo ( is_shop() || is_product_taxonomy() ) ? ' class="current" aria-current="page"' : ''; ?> href="<?php echo esc_url( $genz_shop ); ?>"><?php echo genz_icon( 'grid' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><?php esc_html_e( 'Shop', 'genz' ); ?></a>
	<a href="<?php echo esc_url( $genz_page( 'wishlist' ) ); ?>"><span class="count-wrap"><?php echo genz_icon( 'heart' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span class="count wish-count" data-wish-count data-count="0">0</span></span><?php esc_html_e( 'Wishlist', 'genz' ); ?></a>
	<a<?php echo is_account_page() ? ' class="current" aria-current="page"' : ''; ?> href="<?php echo esc_url( $genz_account ); ?>"><?php echo genz_icon( 'user' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><?php esc_html_e( 'Account', 'genz' ); ?></a>
	<button class="bag-btn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span class="count" data-bag-count data-count="0">0</span></span><?php esc_html_e( 'Bag', 'genz' ); ?></button>
</nav>
<?php endif; ?>

<div class="panel" id="menu" aria-hidden="true">
	<div class="backdrop" data-close></div>
	<div class="sheet sheet-left" role="dialog" aria-modal="true" aria-label="<?php esc_attr_e( 'Menu', 'genz' ); ?>">
		<div class="sheet-head"><h2><?php esc_html_e( 'Menu', 'genz' ); ?></h2><button class="close" type="button" data-close><?php echo genz_icon( 'close' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Close', 'genz' ); ?></button></div>
		<div class="menu-body">
			<ul>
				<?php foreach ( genz_nav_links() as $genz_link ) : ?>
					<li><a href="<?php echo esc_url( $genz_link[1] ); ?>"<?php echo $genz_link[2] ? ' class="' . esc_attr( $genz_link[2] ) . '"' : ''; ?>><?php echo esc_html( $genz_link[0] ); ?> <?php echo str_replace( '<svg', '<svg width=20 height=20', genz_icon( 'right' ) ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a></li>
				<?php endforeach; ?>
			</ul>
			<div class="menu-help"><?php esc_html_e( 'Need help?', 'genz' ); ?>
				<a href="<?php echo esc_url( genz_wa_url() ); ?>">WhatsApp: <?php echo esc_html( genz_opt( 'phone' ) ); ?></a>
				<a href="<?php echo esc_url( $genz_page( 'track-your-orders' ) ); ?>"><?php esc_html_e( 'Track your order', 'genz' ); ?></a>
				<a href="<?php echo esc_url( $genz_account ); ?>"><?php esc_html_e( 'My account', 'genz' ); ?></a>
				<a href="<?php echo esc_url( $genz_page( 'wishlist' ) ); ?>"><?php esc_html_e( 'Wishlist', 'genz' ); ?></a>
			</div>
		</div>
	</div>
</div>

<div class="panel" id="bag" aria-hidden="true">
	<div class="backdrop" data-close></div>
	<aside class="sheet sheet-right" role="dialog" aria-modal="true" aria-label="<?php esc_attr_e( 'Your bag', 'genz' ); ?>">
		<div class="sheet-head"><h2><?php esc_html_e( 'Your bag', 'genz' ); ?></h2><button class="close" type="button" data-close><?php echo genz_icon( 'close' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Close', 'genz' ); ?></button></div>
		<div class="bag-items" data-bag-items></div>
		<div class="bag-foot">
			<div class="subtotal"><span><?php esc_html_e( 'Subtotal', 'genz' ); ?></span><b data-sum="subtotal">Rs 0</b></div>
			<p class="bag-note"><?php esc_html_e( 'Free delivery · Cash on Delivery available', 'genz' ); ?></p>
			<a class="btn btn-dark btn-block" href="<?php echo esc_url( $genz_check ); ?>"><?php esc_html_e( 'Checkout', 'genz' ); ?> <?php echo genz_icon( 'arrow' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
			<a class="bag-view" href="<?php echo esc_url( $genz_cart ); ?>"><?php esc_html_e( 'View bag', 'genz' ); ?></a>
		</div>
	</aside>
</div>

<?php
if ( is_front_page() ) {
	get_template_part( 'template-parts/story-panel' );
}
?>
<div class="toast" id="toast" role="status"><span id="toast-text"><?php esc_html_e( 'Added to bag', 'genz' ); ?></span><a href="<?php echo esc_url( $genz_check ); ?>"><?php esc_html_e( 'Checkout', 'genz' ); ?></a></div>
<p class="sr-only" id="bag-status" aria-live="polite"></p>
<a class="wa" href="<?php echo esc_url( genz_wa_url() ); ?>" aria-label="<?php esc_attr_e( 'Chat on WhatsApp', 'genz' ); ?>" rel="noopener"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>

<?php wp_footer(); ?>
</body>
</html>
