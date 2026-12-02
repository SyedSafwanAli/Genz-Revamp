<?php
/**
 * Default template for policy pages.
 *
 * @package GenZ
 */

get_header();
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( get_the_title(), '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php echo esc_html( get_the_title() ); ?></h1></header>
	<div class="prose"><?php the_content(); ?></div>
	<div class="policy-help">
		<p>
			<?php esc_html_e( 'Questions?', 'genz' ); ?>
			<a href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><?php esc_html_e( 'WhatsApp us', 'genz' ); ?></a>
			<?php esc_html_e( 'or email', 'genz' ); ?>
			<a href="mailto:<?php echo esc_attr( antispambot( genz_opt( 'email' ) ) ); ?>"><?php echo esc_html( antispambot( genz_opt( 'email' ) ) ); ?></a>.
		</p>
	</div>
</div>
<?php get_footer(); ?>
