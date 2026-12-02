<?php
/**
 * Site header: announcement bar, logo, main menu, search, account and bag buttons.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;
?><!doctype html>
<html <?php language_attributes(); ?> data-theme="bold" data-root="<?php echo esc_url( home_url( '/' ) ); ?>" data-assets="<?php echo esc_url( GENZ_URI . '/assets/' ); ?>">
<head>
	<meta charset="<?php bloginfo( 'charset' ); ?>">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<meta name="theme-color" content="#0e0e0e">
	<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="sr-only" href="#main"><?php esc_html_e( 'Skip to content', 'genz' ); ?></a>
<?php if ( genz_is_checkout_form() ) : ?>
<header class="header header-min">
	<div class="wrap header-row">
		<div class="h-left"><a class="hbtn" href="<?php echo esc_url( wc_get_cart_url() ); ?>"><?php echo genz_icon( 'left' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><?php esc_html_e( 'Bag', 'genz' ); ?></span></a></div>
		<?php genz_logo(); ?>
		<div class="h-right"><span class="secure"><?php echo genz_icon( 'lock' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><?php esc_html_e( 'Secure checkout', 'genz' ); ?></span></span></div>
	</div>
</header>
<?php else : ?>

<div class="announce" aria-live="off">
	<p class="on"><?php esc_html_e( 'Cash on Delivery', 'genz' ); ?> <b><?php esc_html_e( 'all over Pakistan', 'genz' ); ?></b></p>
	<p><?php esc_html_e( 'Free delivery', 'genz' ); ?> · <b><?php echo esc_html( sprintf( /* translators: %d: days */ __( '%d-day returns', 'genz' ), genz_opt( 'return_days' ) ) ); ?></b></p>
	<p><?php esc_html_e( 'Order on WhatsApp:', 'genz' ); ?> <b><?php echo esc_html( genz_opt( 'phone' ) ); ?></b></p>
</div>

<header class="header">
	<div class="wrap header-row">
		<div class="h-left">
			<button class="hbtn" type="button" aria-controls="menu" aria-expanded="false" data-open="menu"><?php echo genz_icon( 'menu3' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><?php esc_html_e( 'Menu', 'genz' ); ?></span></button>
		</div>
		<?php genz_logo(); ?>
		<nav class="nav" aria-label="<?php esc_attr_e( 'Main', 'genz' ); ?>">
			<?php foreach ( genz_nav_links() as $genz_link ) : ?>
				<a href="<?php echo esc_url( $genz_link[1] ); ?>"<?php echo $genz_link[2] ? ' class="' . esc_attr( $genz_link[2] ) . '"' : ''; ?>><?php echo esc_html( $genz_link[0] ); ?></a>
			<?php endforeach; ?>
		</nav>
		<div class="h-right">
			<div class="search-bar desk-only"><?php genz_search_form( 'q-desk', __( 'Search jewellery…', 'genz' ) ); ?></div>
			<a class="hbtn desk-flex" href="<?php echo esc_url( wc_get_page_permalink( 'myaccount' ) ); ?>"><?php echo genz_icon( 'user' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span><?php esc_html_e( 'Account', 'genz' ); ?></span></a>
			<button class="hbtn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><span class="count" data-bag-count data-count="0">0</span></span><span><?php esc_html_e( 'Bag', 'genz' ); ?></span></button>
		</div>
	</div>
	<div class="search-bar mob wrap"><?php genz_search_form( 'q-mob', __( 'Search chains, earrings, bangles…', 'genz' ) ); ?></div>
</header>
<?php endif; ?>

<main id="main">
