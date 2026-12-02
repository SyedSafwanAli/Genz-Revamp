<?php
/**
 * WooCommerce "my-account" page: the page content is WooCommerce's shortcode, which loads the theme's
 * WooCommerce templates (woocommerce/ folder). No extra wrapper here.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

get_header();
while ( have_posts() ) {
	the_post();
	the_content();
}
get_footer();
