<?php
/**
 * Shop, category, shop-view (/new-arrivals/, /under-999/, /sale/) and product search pages.
 *
 * Overrides WooCommerce's archive-product.php (template version 8.6.0).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

get_header();

$genz_ctx   = genz_listing_context();
$genz_total = (int) $GLOBALS['wp_query']->found_posts;
?>
<div class="wrap pg">
	<?php genz_crumbs( $genz_ctx['crumb'] ); ?>
	<header class="pg-head">
		<h1 class="pg-title" id="shop-title" data-h1="<?php echo esc_attr( $genz_ctx['h1'] ); ?>"><?php echo esc_html( $genz_ctx['h1'] ); ?></h1>
		<?php if ( $genz_ctx['intro'] ) : ?>
			<p class="pg-sub shop-intro"><?php echo esc_html( $genz_ctx['intro'] ); ?></p>
		<?php endif; ?>
		<p class="pg-sub"><span id="shop-count"><?php echo esc_html( $genz_total ); ?></span> <?php esc_html_e( 'pieces · Cash on Delivery all over Pakistan', 'genz' ); ?></p>
	</header>

	<div class="shop-bar">
		<button class="filter-btn" type="button" aria-controls="filters" aria-expanded="false" data-open="filters"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg> <?php esc_html_e( 'Filter', 'genz' ); ?> <span class="fb-count" data-fcount hidden>0</span></button>
		<span class="shop-bar-gap"></span>
		<label class="sort"><span><?php esc_html_e( 'Sort', 'genz' ); ?></span>
			<select id="shop-sort" aria-label="<?php esc_attr_e( 'Sort products', 'genz' ); ?>">
				<option value="featured"><?php esc_html_e( 'Newest first', 'genz' ); ?></option>
				<option value="price-asc"><?php esc_html_e( 'Price: low to high', 'genz' ); ?></option>
				<option value="price-desc"><?php esc_html_e( 'Price: high to low', 'genz' ); ?></option>
				<option value="off"><?php esc_html_e( 'Biggest discount', 'genz' ); ?></option>
			</select>
		</label>
	</div>
	<div class="active-filters" id="active-filters" hidden></div>
	<p class="search-note" id="search-note" hidden></p>

	<?php do_action( 'woocommerce_before_shop_loop' ); ?>
	<div class="shop-grid" id="shop-grid" data-preset="<?php echo esc_attr( $genz_ctx['key'] ); ?>">
		<?php
		$genz_rank = 0;
		while ( have_posts() ) :
			the_post();
			do_action( 'woocommerce_shop_loop' );
			$genz_p = wc_get_product( get_the_ID() );
			if ( $genz_p ) {
				genz_shop_item( $genz_p, $genz_rank++ );
			}
		endwhile;
		?>
	</div>
	<?php do_action( 'woocommerce_after_shop_loop' ); ?>

	<div class="empty" id="shop-empty"<?php echo have_posts() ? ' hidden' : ''; ?>>
		<p><strong><?php esc_html_e( 'No pieces found.', 'genz' ); ?></strong> <?php esc_html_e( 'Try removing a filter or another search.', 'genz' ); ?></p>
		<?php if ( have_posts() ) : ?>
			<button class="btn btn-outline" type="button" data-fclear><?php esc_html_e( 'Clear filters', 'genz' ); ?></button>
		<?php else : ?>
			<a class="btn btn-outline" href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'See all jewellery', 'genz' ); ?></a>
		<?php endif; ?>
	</div>

	<?php
	$genz_pages = paginate_links(
		array(
			'type'      => 'list',
			'prev_text' => '←',
			'next_text' => '→',
		)
	);
	if ( $genz_pages ) {
		echo '<nav class="pagination" aria-label="' . esc_attr__( 'Pages', 'genz' ) . '">' . wp_kses_post( $genz_pages ) . '</nav>';
	}
	?>
</div>

<?php
genz_seo_block( $genz_ctx );
genz_filter_drawer();
get_footer();
