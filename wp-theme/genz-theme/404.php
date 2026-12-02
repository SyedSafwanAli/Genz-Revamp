<?php
/**
 * Not-found template.
 *
 * @package GenZ
 */

get_header();
?>
<div class="wrap pg">
	<div class="nf">
		<span class="nf-big">404</span>
		<h1 class="pg-title"><?php esc_html_e( 'This page wandered off', 'genz' ); ?></h1>
		<p><?php esc_html_e( "The page you're looking for doesn't exist. Let's get you back to the good stuff.", 'genz' ); ?></p>
		<div class="ty-actions">
			<a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Shop jewellery', 'genz' ); ?></a>
			<a class="btn btn-outline" href="<?php echo esc_url( home_url( '/' ) ); ?>"><?php esc_html_e( 'Go home', 'genz' ); ?></a>
		</div>
	</div>
</div>
<?php get_footer(); ?>
