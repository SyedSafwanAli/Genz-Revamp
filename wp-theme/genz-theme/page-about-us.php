<?php
/**
 * About page template.
 *
 * @package GenZ
 */

get_header();
?>
<div class="about-hero">
	<img src="<?php echo esc_url( GENZ_URI . '/assets/img/generated/col-women.webp' ); ?>" alt="<?php esc_attr_e( 'Model wearing Gen Z jewellery', 'genz' ); ?>" width="800" height="1000">
	<div class="about-hero-text wrap">
		<span class="pg-kicker"><?php esc_html_e( 'Our story', 'genz' ); ?></span>
		<h1 class="pg-title"><?php echo esc_html( get_the_title() ); ?></h1>
	</div>
</div>
<div class="wrap pg">
	<div class="prose wide"><?php the_content(); ?></div>
	<div class="about-cta"><a class="btn btn-dark" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Shop the collection', 'genz' ); ?> <?php echo genz_icon( 'arrow' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a></div>
</div>
<?php get_footer(); ?>
