<?php
/**
 * Fallback template (blog posts, search results outside the shop). Store pages have their own templates.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

get_header();
?>
<section class="section">
	<div class="wrap">
		<?php if ( have_posts() ) : ?>
			<?php
			while ( have_posts() ) :
				the_post();
				?>
				<article <?php post_class(); ?>>
					<h1 class="display"><?php the_title(); ?></h1>
					<?php the_content(); ?>
				</article>
			<?php endwhile; ?>
		<?php else : ?>
			<p><?php esc_html_e( 'Nothing found.', 'genz' ); ?></p>
		<?php endif; ?>
	</div>
</section>
<?php
get_footer();
