<?php
/**
 * Home page.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

get_header();

$genz_img = GENZ_URI . '/assets/img/generated/';
$genz_arrow = genz_icon( 'arrow' );

genz_story_circles();
genz_hero_slider();
?>

<section class="trust" aria-label="<?php esc_attr_e( 'Why shop with us', 'genz' ); ?>">
	<ul>
		<li><?php echo genz_icon( 'truck' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><strong><?php esc_html_e( 'Free delivery', 'genz' ); ?></strong><span><?php echo esc_html( 'All over Pakistan, ' . genz_opt( 'delivery_days' ) ); ?></span></li>
		<li><?php echo genz_icon( 'cash' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><strong><?php esc_html_e( 'Cash on delivery', 'genz' ); ?></strong><span><?php esc_html_e( 'Pay when it arrives', 'genz' ); ?></span></li>
		<li><?php echo genz_icon( 'shield' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><strong><?php esc_html_e( 'Quality checked', 'genz' ); ?></strong><span><?php esc_html_e( 'Every piece, before dispatch', 'genz' ); ?></span></li>
		<li><?php echo genz_icon( 'return' ); // phpcs:ignore WordPress.Security.EscapeOutput ?><strong><?php echo esc_html( genz_opt( 'return_days' ) . '-day returns' ); ?></strong><span><?php esc_html_e( 'Unused, in original packaging', 'genz' ); ?></span></li>
	</ul>
</section>

<?php genz_rail( 'rail-new', 'New arrivals', 'Fresh drops, just landed.', genz_ids_for( 'new' ), genz_cat_url( 'new' ), false ); ?>

<section class="section" style="padding-top:0">
	<div class="wrap posters">
		<?php
		foreach ( array(
			array( 'new', 'col-new', 'Model wearing the emerald pendant', 'New', 'arrival', 'Shop now' ),
			array( 'men', 'col-men', 'Model wearing a silver rope chain and bracelet', "Men's", 'collection', 'Shop men' ),
			array( 'women', 'col-women', 'Model wearing onyx studs, pendant and bangle', "Women's", 'collection', 'Shop women' ),
		) as $genz_p ) :
			?>
			<a class="poster reveal" href="<?php echo esc_url( genz_cat_url( $genz_p[0] ) ); ?>"><img src="<?php echo esc_url( $genz_img . $genz_p[1] . '.webp' ); ?>" alt="<?php echo esc_attr( $genz_p[2] ); ?>" width="800" height="1000" loading="lazy" decoding="async">
				<div class="poster-text"><span class="dash"></span><h3 class="display"><?php echo esc_html( $genz_p[3] ); ?> <em><?php echo esc_html( $genz_p[4] ); ?></em></h3><span><?php echo esc_html( $genz_p[5] ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></div></a>
		<?php endforeach; ?>
	</div>
</section>

<?php
genz_rail( 'rail-men', 'Men', 'Stainless steel chains & bracelets.', genz_ids_for( 'men' ), genz_cat_url( 'men' ) );
genz_rail( 'rail-women', 'Women', 'Pendants, studs & bangles.', genz_ids_for( 'women' ), genz_cat_url( 'women' ) );
genz_look_builder();

$genz_reviews = array(
	array( 'A', 'Real customer review goes here — product quality, delivery, packaging.' ),
	array( 'B', 'Real customer review goes here — how the piece looks after a month.' ),
	array( 'C', 'Real customer review goes here — WhatsApp feedback text.' ),
	array( 'D', 'Real customer review goes here — gift for a friend, fast delivery.' ),
	array( 'E', 'Real customer review goes here — Cash on Delivery experience.' ),
);
$genz_rv = function ( $rows ) {
	$out = '';
	foreach ( $rows as $r ) {
		$out .= '<div class="review"><span class="av">' . esc_html( $r[0] ) . '</span><div><b>Customer name</b><span class="stars" aria-label="5 stars">★★★★★</span><p>' . esc_html( $r[1] ) . '</p></div></div>';
	}
	return $out;
};
$genz_row_a = $genz_rv( $genz_reviews );
$genz_row_b = $genz_rv( array_reverse( $genz_reviews ) );
?>

<section class="section reviews">
	<h2 class="display reveal"><?php esc_html_e( 'Our customers love us', 'genz' ); ?></h2>
	<p class="sub"><?php esc_html_e( 'Real reviews from real customers', 'genz' ); ?></p>
	<div class="rev-row"><div class="rev-track"><?php echo $genz_row_a . $genz_row_a; // phpcs:ignore WordPress.Security.EscapeOutput -- escaped above. ?></div></div>
	<div class="rev-row"><div class="rev-track"><?php echo $genz_row_b . $genz_row_b; // phpcs:ignore WordPress.Security.EscapeOutput ?></div></div>
	<span class="sample"><?php esc_html_e( 'Design sample — real customer reviews will be shown here.', 'genz' ); ?></span>
</section>

<?php $genz_islamic = genz_ids_for( 'islamic', 6 ); ?>
<?php if ( $genz_islamic ) : ?>
<section class="section band">
	<div class="wrap band-grid">
		<div class="reveal">
			<span class="dash"></span>
			<h2 class="display"><?php esc_html_e( 'Islamic', 'genz' ); ?> <em><?php esc_html_e( 'collection', 'genz' ); ?></em></h2>
			<p><?php esc_html_e( 'Ayatul Kursi, Naad-e-Ali and Zulfiqar pendants, finely detailed in stainless steel.', 'genz' ); ?></p>
			<a class="btn btn-white" href="<?php echo esc_url( genz_cat_url( 'islamic' ) ); ?>"><?php esc_html_e( 'Shop Islamic', 'genz' ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
		</div>
		<div class="rail" id="rail-islamic">
			<?php array_map( 'genz_product_card', $genz_islamic ); ?>
		</div>
	</div>
</section>
<?php endif; ?>

<section class="editorial">
	<img src="<?php echo esc_url( $genz_img . 'editorial.webp' ); ?>" alt="<?php esc_attr_e( 'Man wearing silver chain bracelets', 'genz' ); ?>" width="1600" height="900" loading="lazy" decoding="async">
	<div class="editorial-text reveal">
		<small><?php esc_html_e( 'Stylish jewellery', 'genz' ); ?></small>
		<h2 class="display"><?php esc_html_e( 'Stack it.', 'genz' ); ?><br><?php esc_html_e( 'Style it.', 'genz' ); ?></h2>
		<p><?php esc_html_e( 'Chains and bracelets that go from campus to Eid. Built to last, priced for you.', 'genz' ); ?></p>
		<a class="btn btn-dark" href="<?php echo esc_url( genz_cat_url( 'bracelets' ) ); ?>"><?php esc_html_e( 'Shop bracelets', 'genz' ); ?> <?php echo $genz_arrow; // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
	</div>
</section>
<div class="editorial-strip"></div>

<section class="section insta">
	<div class="wrap">
		<h2 class="display reveal"><?php echo esc_html( genz_opt( 'handle' ) ); ?></h2>
		<p><?php esc_html_e( 'Follow us for new drops, offers and styling ideas.', 'genz' ); ?></p>
		<div class="insta-links">
			<a class="btn btn-dark" href="<?php echo esc_url( genz_opt( 'instagram' ) ); ?>" rel="noopener">Instagram</a>
			<a class="btn btn-outline" href="<?php echo esc_url( genz_opt( 'tiktok' ) ); ?>" rel="noopener">TikTok</a>
			<a class="btn btn-outline" href="<?php echo esc_url( genz_opt( 'facebook' ) ); ?>" rel="noopener">Facebook</a>
		</div>
	</div>
</section>

<?php
get_footer();
