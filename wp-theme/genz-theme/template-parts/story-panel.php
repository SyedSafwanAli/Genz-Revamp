<?php
/**
 * Full-screen story viewer for the category circles (home page only). Filled by app.js.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;
$genz_blank = 'data:image/gif;base64,R0lGODlhAQABAAAAACw=';
?>
<div class="panel story-view" id="story" aria-hidden="true">
	<div class="backdrop" data-close></div>
	<div class="sv-box" role="dialog" aria-modal="true" aria-label="<?php esc_attr_e( 'Story', 'genz' ); ?>">
		<img id="sv-img" src="<?php echo esc_attr( $genz_blank ); ?>" alt="">
		<div class="sv-bars" id="sv-bars"></div>
		<div class="sv-head"><img id="sv-thumb" src="<?php echo esc_attr( $genz_blank ); ?>" alt=""><span id="sv-label"></span>
			<button class="sv-close" type="button" aria-label="<?php esc_attr_e( 'Close story', 'genz' ); ?>" data-close><?php echo genz_icon( 'close' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button></div>
		<button class="sv-tap sv-prev" type="button" aria-label="<?php esc_attr_e( 'Previous', 'genz' ); ?>" data-sv="-1"></button>
		<button class="sv-tap sv-next" type="button" aria-label="<?php esc_attr_e( 'Next', 'genz' ); ?>" data-sv="1"></button>
		<div class="sv-foot">
			<h3 id="sv-name"></h3>
			<p id="sv-price"></p>
			<button class="btn btn-accent btn-block" type="button" id="sv-add"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Add to bag', 'genz' ); ?></button>
			<div class="sv-links"><a id="sv-link" href="#"><?php esc_html_e( 'View details', 'genz' ); ?></a><a id="sv-all" href="#"><?php esc_html_e( 'See all', 'genz' ); ?></a></div>
		</div>
	</div>
</div>
