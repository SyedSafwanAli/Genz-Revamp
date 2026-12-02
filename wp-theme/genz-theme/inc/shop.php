<?php
/**
 * Shop, category, shop-view and product-search pages.
 *
 * The server picks the products (category / view / search); the filter drawer then narrows them
 * instantly in the browser (app.js), with live counts. Each page lists up to 96 pieces, then paginates.
 *
 * Page text: categories use their own description (Products → Categories) plus the term meta
 * genz_h1, genz_intro and genz_faq. The shop and the three views read the "genz_listing_seo" option.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

add_filter(
	'loop_shop_per_page',
	function () {
		return 96;
	},
	20
);

add_action( 'init', 'genz_shop_unhook_defaults' );
/**
 * The theme prints its own result count, sorting, pagination and breadcrumbs.
 */
function genz_shop_unhook_defaults() {
	remove_action( 'woocommerce_before_shop_loop', 'woocommerce_output_all_notices', 10 );
	remove_action( 'woocommerce_before_shop_loop', 'woocommerce_result_count', 20 );
	remove_action( 'woocommerce_before_shop_loop', 'woocommerce_catalog_ordering', 30 );
	remove_action( 'woocommerce_after_shop_loop', 'woocommerce_pagination', 10 );
	remove_action( 'woocommerce_no_products_found', 'wc_no_products_found', 10 );
}

/**
 * Labels for listing keys (used for headings and the shop-by-category links).
 *
 * @return array
 */
function genz_listing_labels() {
	return array(
		'all'       => 'All jewellery',
		'new'       => 'New arrivals',
		'women'     => "Women's jewellery",
		'men'       => "Men's jewellery",
		'islamic'   => 'Islamic jewellery',
		'necklaces' => 'Necklaces',
		'chains'    => 'Chains',
		'bracelets' => 'Bracelets',
		'bangles'   => 'Bangles',
		'earrings'  => 'Earrings',
		'gemstone'  => 'Stone jewellery',
		'under999'  => 'Under Rs 1,000',
		'sale'      => 'Sale',
	);
}

/**
 * What the current listing page is: key, heading, intro, SEO body and FAQ.
 *
 * @return array
 */
function genz_listing_context() {
	$labels = genz_listing_labels();
	$seo    = get_option( 'genz_listing_seo', array() );
	$ctx    = array(
		'key'   => 'all',
		'h1'    => $labels['all'],
		'intro' => 'Trendy gold & silver-tone jewellery for Gen Z. Cash on Delivery all over Pakistan.',
		'body'  => '',
		'faq'   => array(),
		'crumb' => array(),
	);
	$shop_url = wc_get_page_permalink( 'shop' );

	if ( is_search() ) {
		$ctx['h1']    = sprintf( 'Search results for “%s”', get_search_query() );
		$ctx['intro'] = '';
		$ctx['crumb'] = array( array( 'Shop', $shop_url ), array( 'Search', '' ) );
		return $ctx;
	}

	$view = get_query_var( 'genz_view' );
	if ( $view || is_shop() ) {
		$key  = $view ? $view : 'all';
		$data = isset( $seo[ $key ] ) && is_array( $seo[ $key ] ) ? $seo[ $key ] : array();
		$ctx  = array_merge(
			$ctx,
			array(
				'key'   => $key,
				'h1'    => ! empty( $data['h1'] ) ? $data['h1'] : $labels[ $key ],
				'intro' => ! empty( $data['intro'] ) ? $data['intro'] : $ctx['intro'],
				'body'  => isset( $data['body_html'] ) ? $data['body_html'] : '',
				'faq'   => isset( $data['faq'] ) ? (array) $data['faq'] : array(),
				'crumb' => $view ? array( array( 'Shop', $shop_url ), array( $labels[ $key ], '' ) ) : array( array( 'Shop', '' ) ),
			)
		);
		return $ctx;
	}

	if ( is_product_category() ) {
		$term = get_queried_object();
		$main = genz_main_categories();
		$h1   = get_term_meta( $term->term_id, 'genz_h1', true );
		$faq  = json_decode( (string) get_term_meta( $term->term_id, 'genz_faq', true ), true );
		$ctx  = array_merge(
			$ctx,
			array(
				'key'   => isset( $main[ $term->slug ] ) ? $term->slug : 'all',
				'h1'    => $h1 ? $h1 : $term->name,
				'intro' => (string) get_term_meta( $term->term_id, 'genz_intro', true ),
				'body'  => term_description( $term ),
				'faq'   => is_array( $faq ) ? $faq : array(),
				'crumb' => array( array( 'Shop', $shop_url ), array( $term->name, '' ) ),
			)
		);
	}
	return $ctx;
}

/**
 * Print breadcrumbs.
 *
 * @param array $items List of array( label, url ); empty url = current page.
 */
function genz_crumbs( $items ) {
	$parts = array( '<a href="' . esc_url( home_url( '/' ) ) . '">Home</a>' );
	foreach ( $items as $it ) {
		$parts[] = $it[1]
			? '<a href="' . esc_url( $it[1] ) . '">' . esc_html( $it[0] ) . '</a>'
			: '<span aria-current="page">' . esc_html( $it[0] ) . '</span>';
	}
	echo '<nav class="crumbs" aria-label="Breadcrumb">' . implode( '<span aria-hidden="true">/</span>', $parts ) . '</nav>'; // phpcs:ignore WordPress.Security.EscapeOutput -- escaped above.
}

/**
 * Colour (metal tone) slug of a product, from the "Colour" attribute.
 *
 * @param WC_Product $p Product.
 * @return string
 */
function genz_product_tone( $p ) {
	$terms = wc_get_product_terms( $p->get_id(), 'pa_colour', array( 'fields' => 'slugs' ) );
	return $terms ? (string) $terms[0] : '';
}

/**
 * Print one grid item: the product card wrapped with the data the filter drawer reads.
 *
 * @param WC_Product $p    Product.
 * @param int        $rank Position in "newest first" order.
 */
function genz_shop_item( $p, $rank ) {
	$price   = (float) $p->get_price();
	$regular = (float) $p->get_regular_price();
	$off     = ( $regular > $price && $regular > 0 ) ? (int) round( ( $regular - $price ) * 100 / $regular ) : 0;
	$cats    = wp_get_post_terms( $p->get_id(), 'product_cat', array( 'fields' => 'slugs' ) ); // All categories, so new ones filter too.
	printf(
		'<div class="shop-item" data-id="%d" data-price="%s" data-off="%d" data-rank="%d" data-tone="%s" data-filters="%s" data-name="%s">',
		(int) $p->get_id(),
		esc_attr( $price ),
		(int) $off,
		(int) $rank,
		esc_attr( genz_product_tone( $p ) ),
		esc_attr( implode( ' ', $cats ) ),
		esc_attr( strtolower( $p->get_name() ) )
	);
	genz_product_card( $p );
	echo '</div>';
}

/**
 * Filter drawer groups: group key, title, layout, options (key, label, sub label or category slug).
 *
 * @return array
 */
function genz_filter_groups() {
	$tones = array();
	foreach ( get_terms( array( 'taxonomy' => 'pa_colour', 'hide_empty' => true ) ) as $t ) {
		if ( ! is_wp_error( $t ) ) {
			$tones[] = array( $t->slug, $t->name, '' );
		}
	}
	return array(
		array( 'disc', 'Discount', 'tiles', array( array( 'd60', '60%+', 'and above' ), array( 'd40', '40%', 'up to 59%' ), array( 'd20', '20%', 'up to 39%' ), array( 'd10', '10%', 'up to 19%' ) ) ),
		array( 'price', 'Price', 'pills', array( array( 'p1', 'Under Rs 1,000', '' ), array( 'p2', 'Rs 1,000 – 1,249', '' ), array( 'p3', 'Rs 1,250 – 1,499', '' ), array( 'p4', 'Rs 1,500+', '' ) ) ),
		array( 'cat', 'Category', 'cards', genz_filter_categories() ),
		array( 'who', 'Shop for', 'pills', array( array( 'women', 'Women', '' ), array( 'men', 'Men', '' ) ) ),
		array( 'tone', 'Colour', 'swatch', $tones ),
	);
}

/**
 * Category options for the filter drawer: every top-level category that has products
 * (except Women / Men, which have their own "Shop for" group). New categories appear by themselves.
 *
 * @return array
 */
function genz_filter_categories() {
	$first = array( 'necklaces', 'chains', 'bracelets', 'bangles', 'earrings', 'gemstone', 'islamic' );
	$terms = get_terms(
		array(
			'taxonomy'   => 'product_cat',
			'parent'     => 0,
			'hide_empty' => true,
		)
	);
	if ( is_wp_error( $terms ) ) {
		return array();
	}
	usort(
		$terms,
		function ( $a, $b ) use ( $first ) {
			$ia = array_search( $a->slug, $first, true );
			$ib = array_search( $b->slug, $first, true );
			$ia = false === $ia ? 99 : $ia;
			$ib = false === $ib ? 99 : $ib;
			return $ia === $ib ? strcmp( $a->name, $b->name ) : $ia - $ib;
		}
	);
	$out = array();
	foreach ( $terms as $t ) {
		if ( in_array( $t->slug, array( 'women', 'men', 'uncategorized' ), true ) ) {
			continue;
		}
		$out[] = array( $t->slug, $t->name, '' );
	}
	return $out;
}

/**
 * Thumbnail for a category card in the filter drawer: the newest product's photo in that category.
 *
 * @param string $slug Category slug.
 * @return string
 */
function genz_category_thumb( $slug ) {
	$ids = wc_get_products(
		array(
			'status'   => 'publish',
			'limit'    => 1,
			'return'   => 'ids',
			'category' => array( $slug ),
		)
	);
	return $ids ? genz_img_url( get_post_thumbnail_id( $ids[0] ), 'genz-thumb' ) : '';
}

/**
 * Print the filter drawer.
 */
function genz_filter_drawer() {
	$down = genz_icon( 'down' );
	?>
	<div class="panel" id="filters" aria-hidden="true">
		<div class="backdrop" data-close></div>
		<aside class="sheet sheet-right fdrawer" role="dialog" aria-modal="true" aria-label="<?php esc_attr_e( 'Filter products', 'genz' ); ?>">
			<div class="fd-head">
				<div><h2><?php esc_html_e( 'Filter', 'genz' ); ?></h2><p><b data-fmatch>0</b> <?php esc_html_e( 'products match', 'genz' ); ?></p></div>
				<button class="fd-close" type="button" aria-label="<?php esc_attr_e( 'Close filters', 'genz' ); ?>" data-close><?php echo genz_icon( 'close' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
			</div>
			<div class="fd-body">
				<?php
				foreach ( genz_filter_groups() as $group ) :
					list( $gk, $title, $kind, $opts ) = $group;
					if ( ! $opts ) {
						continue;
					}
					?>
					<details class="fsec" open><summary><?php echo esc_html( $title ); ?> <?php echo $down; // phpcs:ignore WordPress.Security.EscapeOutput ?></summary>
						<div class="fopts fopts-<?php echo esc_attr( $kind ); ?>">
							<?php
							foreach ( $opts as $o ) :
								list( $key, $label, $sub ) = $o;
								$fopt = $gk . ':' . $key;
								?>
								<button class="fopt fopt-<?php echo esc_attr( $kind ); ?>" type="button" data-fopt="<?php echo esc_attr( $fopt ); ?>" aria-pressed="false">
									<?php if ( 'tiles' === $kind ) : ?>
										<b class="fo-big"><?php echo esc_html( $label ); ?></b><small><?php echo esc_html( $sub ); ?></small>
									<?php elseif ( 'cards' === $kind ) : ?>
										<?php $thumb = genz_category_thumb( $key ); ?>
										<?php if ( $thumb ) : ?><img src="<?php echo esc_url( $thumb ); ?>" alt="" width="44" height="44" loading="lazy"><?php endif; ?>
										<span><?php echo esc_html( $label ); ?></span>
									<?php elseif ( 'swatch' === $kind ) : ?>
										<span class="fo-sw sw-<?php echo esc_attr( $key ); ?>" aria-hidden="true"></span><span><?php echo esc_html( $label ); ?></span>
									<?php else : ?>
										<span><?php echo esc_html( $label ); ?></span>
									<?php endif; ?>
									<i class="fo-n" data-fn="<?php echo esc_attr( $fopt ); ?>">0</i>
								</button>
							<?php endforeach; ?>
						</div></details>
				<?php endforeach; ?>
			</div>
			<div class="fd-foot">
				<button class="fd-clear" type="button" data-fclear><?php esc_html_e( 'Clear all', 'genz' ); ?></button>
				<button class="btn btn-dark fd-show" type="button" data-close><?php esc_html_e( 'Show', 'genz' ); ?>&nbsp;<span data-fmatch>0</span>&nbsp;<?php esc_html_e( 'products', 'genz' ); ?></button>
			</div>
		</aside>
	</div>
	<?php
}

/**
 * Print the SEO copy as cards (one per <h2> section), shop-by-category links and a 2-column FAQ.
 *
 * @param array $ctx Listing context.
 */
function genz_seo_block( $ctx ) {
	$body = (string) $ctx['body'];
	if ( '' === trim( wp_strip_all_tags( $body ) ) && ! $ctx['faq'] ) {
		return;
	}
	$parts = preg_split( '#<h2[^>]*>(.*?)</h2>#is', $body, -1, PREG_SPLIT_DELIM_CAPTURE );
	$lead  = trim( (string) array_shift( $parts ) );
	$secs  = array();
	for ( $i = 0; $i + 1 < count( $parts ); $i += 2 ) {
		$secs[] = array( $parts[ $i ], trim( $parts[ $i + 1 ] ) );
	}
	$links = array( 'new', 'women', 'men', 'islamic', 'necklaces', 'chains', 'bracelets', 'bangles', 'earrings', 'under999', 'sale' );
	$names = array(
		'new'      => 'New arrivals',
		'under999' => 'Under Rs 1,000',
		'sale'     => 'Sale',
	);
	$main  = genz_main_categories();
	?>
	<section class="seo-block">
		<div class="wrap">
			<header class="seo-head">
				<span class="pg-kicker"><?php esc_html_e( 'Buying guide', 'genz' ); ?></span>
				<h2 class="pg-title"><?php esc_html_e( 'About this collection', 'genz' ); ?></h2>
				<?php if ( wp_strip_all_tags( $lead ) ) : ?>
					<div class="seo-lead"><?php echo wp_kses_post( $lead ); ?></div>
				<?php endif; ?>
			</header>
			<?php if ( $secs ) : ?>
				<div class="seo-cards<?php echo count( $secs ) > 2 ? ' collapsed' : ''; ?>" data-seo-cards>
					<?php foreach ( $secs as $n => $s ) : ?>
						<article class="seo-card"><span class="seo-num"><?php echo esc_html( sprintf( '%02d', $n + 1 ) ); ?></span><h3><?php echo esc_html( wp_strip_all_tags( $s[0] ) ); ?></h3><?php echo wp_kses_post( $s[1] ); ?></article>
					<?php endforeach; ?>
				</div>
				<?php if ( count( $secs ) > 2 ) : ?>
					<button class="seo-more" type="button" data-seo-more aria-expanded="false"><?php esc_html_e( 'Read more ↓', 'genz' ); ?></button>
				<?php endif; ?>
			<?php endif; ?>
			<div class="seo-links-wrap"><span class="seo-links-h"><?php esc_html_e( 'Shop by category', 'genz' ); ?></span>
				<nav class="seo-links" aria-label="<?php esc_attr_e( 'Shop by category', 'genz' ); ?>">
					<?php foreach ( $links as $k ) : ?>
						<a href="<?php echo esc_url( genz_cat_url( $k ) ); ?>"><?php echo esc_html( isset( $names[ $k ] ) ? $names[ $k ] : $main[ $k ] ); ?></a>
					<?php endforeach; ?>
				</nav>
			</div>
			<?php if ( $ctx['faq'] ) : ?>
				<div class="seo-faq">
					<h2 class="pg-title sm"><?php esc_html_e( 'Frequently asked questions', 'genz' ); ?></h2>
					<div class="seo-faq-grid">
						<?php foreach ( $ctx['faq'] as $f ) : ?>
							<details><summary><?php echo esc_html( $f['q'] ); ?></summary><p><?php echo esc_html( $f['a'] ); ?></p></details>
						<?php endforeach; ?>
					</div>
				</div>
			<?php endif; ?>
		</div>
	</section>
	<?php
}

add_action( 'init', 'genz_allow_category_html' );
/**
 * Category descriptions hold the buying-guide text (headings, paragraphs, lists).
 * WordPress strips almost all HTML from term descriptions; allow the same safe HTML as post content.
 */
function genz_allow_category_html() {
	remove_filter( 'pre_term_description', 'wp_filter_kses' );
	add_filter( 'pre_term_description', 'wp_filter_post_kses' );
}
