<?php
/**
 * Contact page template.
 *
 * @package GenZ
 */

get_header();
$phone = genz_opt( 'phone' );
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( __( 'Contact', 'genz' ), '' ) ) ); ?>
	<header class="pg-head"><h1 class="pg-title"><?php echo esc_html( get_the_title() ); ?></h1><p class="pg-sub"><?php esc_html_e( "Questions about an order, a product or a gift? We're happy to help.", 'genz' ); ?></p></header>
	<div class="contact">
		<div class="contact-info">
			<a class="contact-wa" href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><span class="cw-ic"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></span><span><strong><?php esc_html_e( 'Chat on WhatsApp', 'genz' ); ?></strong><small><?php esc_html_e( 'Fastest way to reach us', 'genz' ); ?> · <?php echo esc_html( $phone ); ?></small></span><?php echo genz_icon( 'arrow' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
			<div class="prose"><?php the_content(); ?></div>
			<div class="socials-row"><a class="btn btn-outline" href="<?php echo esc_url( genz_opt( 'instagram' ) ); ?>" rel="noopener"><?php esc_html_e( 'Instagram', 'genz' ); ?></a><a class="btn btn-outline" href="<?php echo esc_url( genz_opt( 'tiktok' ) ); ?>" rel="noopener"><?php esc_html_e( 'TikTok', 'genz' ); ?></a><a class="btn btn-outline" href="<?php echo esc_url( genz_opt( 'facebook' ) ); ?>" rel="noopener"><?php esc_html_e( 'Facebook', 'genz' ); ?></a></div>
		</div>
		<form class="contact-form" id="contact-form" data-wa="<?php echo esc_attr( genz_opt( 'whatsapp' ) ); ?>" novalidate>
			<h2 class="pg-title sm"><?php esc_html_e( 'Send a message', 'genz' ); ?></h2>
			<div class="field"><label for="c-name"><?php esc_html_e( 'Name', 'genz' ); ?></label><input id="c-name" type="text" autocomplete="name" required></div>
			<div class="field"><label for="c-phone"><?php esc_html_e( 'Phone', 'genz' ); ?> <span class="opt"><?php esc_html_e( '(optional)', 'genz' ); ?></span></label><input id="c-phone" type="tel" autocomplete="tel"></div>
			<div class="field"><label for="c-msg"><?php esc_html_e( 'Message', 'genz' ); ?></label><textarea id="c-msg" rows="4" required></textarea></div>
			<button class="btn btn-dark btn-block" type="submit"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Send on WhatsApp', 'genz' ); ?></button><small class="hint"><?php esc_html_e( 'Opens WhatsApp with your message ready to send.', 'genz' ); ?></small>
		</form>
	</div>
</div>
<?php get_footer(); ?>
