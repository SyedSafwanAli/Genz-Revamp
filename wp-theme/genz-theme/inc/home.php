<?php
/**
 * Home page building blocks: hero slider, category stories, product rails and the look builder.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Default banner slides (theme images), used until slides are saved in Gen Z Settings.
 *
 * @return array
 */
function genz_default_slides() {
	$img = GENZ_URI . '/assets/img/generated/';
	return array(
		array( 'desktop_url' => $img . 'hero-v3-desktop.webp', 'mobile_url' => $img . 'hero-v3-mobile.webp', 'alt' => 'Two models wearing Gen Z gold and silver jewellery', 'kicker' => 'New collection', 'line1' => 'Made for', 'line2' => 'Gen Z', 'text' => 'Trendy gold & silver jewellery from Rs 400. Cash on delivery all over Pakistan.', 'button' => 'Shop now', 'link' => genz_cat_url( 'new' ) ),
		array( 'desktop_url' => $img . 'hero-v3-2-desktop.webp', 'mobile_url' => $img . 'hero-v3-2-mobile.webp', 'alt' => 'Model wearing a green emerald pendant necklace and gold stud earrings', 'kicker' => 'For her', 'line1' => 'Shine', 'line2' => 'every day', 'text' => 'Necklaces, earrings and bangles that go with everything. Cash on delivery all over Pakistan.', 'button' => 'Shop women', 'link' => genz_cat_url( 'women' ) ),
		array( 'desktop_url' => $img . 'hero-v3-3-desktop.webp', 'mobile_url' => $img . 'hero-v3-3-mobile.webp', 'alt' => 'Model wearing layered silver chains and a silver chain bracelet', 'kicker' => 'For him', 'line1' => 'Bold in', 'line2' => 'silver', 'text' => 'Chains and bracelets for men, made to layer. Free delivery all over Pakistan.', 'button' => 'Shop men', 'link' => genz_cat_url( 'men' ) ),
	);
}

/**
 * Banner slides from Gen Z Settings (or the defaults).
 *
 * @param bool $raw True = the saved slides as stored (for the settings form).
 * @return array
 */
function genz_hero_slides( $raw = false ) {
	$s     = get_option( 'genz_settings', array() );
	$saved = isset( $s['slides'] ) && is_array( $s['slides'] ) ? $s['slides'] : array();
	if ( $raw ) {
		return $saved;
	}
	if ( ! $saved ) {
		return genz_default_slides();
	}
	$out = array();
	foreach ( $saved as $sl ) {
		$desk = wp_get_attachment_image_url( (int) $sl['desktop'], 'full' );
		if ( ! $desk ) {
			continue;
		}
		$mob   = $sl['mobile'] ? wp_get_attachment_image_url( (int) $sl['mobile'], 'full' ) : '';
		$out[] = array_merge( $sl, array( 'desktop_url' => $desk, 'mobile_url' => $mob ? $mob : $desk ) );
	}
	return $out ? $out : genz_default_slides();
}

/**
 * Print the hero slider (dots only, no arrows). Only slide 1 holds the page's h1.
 */
function genz_hero_slider() {
	$slides = genz_hero_slides();
	$count  = count( $slides );
	?>
	<section class="hero" data-hero-slider aria-roledescription="carousel" aria-label="<?php esc_attr_e( 'Featured collections', 'genz' ); ?>">
		<div class="hs-track">
			<?php
			foreach ( $slides as $i => $s ) :
				$first = 0 === $i;
				$tag   = $first ? 'h1' : 'h2';
				?>
				<div class="hero-slide" role="group" aria-roledescription="slide" aria-label="<?php echo esc_attr( ( $i + 1 ) . ' of ' . $count ); ?>"<?php echo $first ? '' : ' aria-hidden="true"'; ?>>
					<picture>
						<source media="(min-width: 700px)" srcset="<?php echo esc_url( $s['desktop_url'] ); ?>" width="1920" height="823">
						<img src="<?php echo esc_url( $s['mobile_url'] ); ?>" alt="<?php echo esc_attr( $s['alt'] ); ?>" width="900" height="1125" <?php echo $first ? 'fetchpriority="high"' : 'loading="lazy" decoding="async"'; ?>>
					</picture>
					<div class="hero-text">
						<div>
							<span class="dash"></span>
							<span class="hero-kicker"><?php echo esc_html( $s['kicker'] ); ?></span>
							<<?php echo $tag; // phpcs:ignore WordPress.Security.EscapeOutput -- fixed h1/h2. ?> class="display"><?php echo esc_html( $s['line1'] ); ?><br><em><?php echo esc_html( $s['line2'] ); ?></em></<?php echo $tag; // phpcs:ignore WordPress.Security.EscapeOutput ?>>
							<p><?php echo esc_html( $s['text'] ); ?></p>
							<a class="btn btn-accent" href="<?php echo esc_url( $s['link'] ? $s['link'] : genz_cat_url( 'new' ) ); ?>"<?php echo $first ? '' : ' tabindex="-1"'; ?>><?php echo esc_html( $s['button'] ); ?> <?php echo genz_icon( 'arrow' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></a>
						</div>
					</div>
				</div>
			<?php endforeach; ?>
		</div>
		<div class="hs-dots">
			<?php for ( $i = 0; $i < $count; $i++ ) : ?>
				<button type="button" class="hs-dot<?php echo 0 === $i ? ' on' : ''; ?>" aria-label="<?php echo esc_attr( 'Show slide ' . ( $i + 1 ) ); ?>"<?php echo 0 === $i ? ' aria-current="true"' : ''; ?>></button>
			<?php endfor; ?>
		</div>
		<span class="hero-tag"><?php echo esc_html( genz_opt( 'handle' ) ); ?></span>
	</section>
	<?php
}

/**
 * Product IDs for a home rail or story.
 *
 * @param string $key   Category slug, or new / sale.
 * @param int    $limit How many.
 * @return int[]
 */
function genz_ids_for( $key, $limit = 8 ) {
	$args = array(
		'status'  => 'publish',
		'limit'   => $limit,
		'return'  => 'ids',
		'orderby' => 'date',
		'order'   => 'DESC',
	);
	if ( 'sale' === $key ) {
		$ids = wc_get_product_ids_on_sale();
		if ( ! $ids ) {
			return array();
		}
		$args['include'] = $ids;
	} elseif ( 'new' !== $key ) {
		$args['category'] = array( $key );
	}
	return array_map( 'intval', wc_get_products( $args ) );
}

/**
 * Story circles + the JSON the story viewer and look builder read.
 */
function genz_story_circles() {
	$circles = array(
		'new'       => 'New in',
		'women'     => 'Women',
		'men'       => 'Men',
		'islamic'   => 'Islamic',
		'earrings'  => 'Earrings',
		'bracelets' => 'Bracelets',
		'necklaces' => 'Necklaces',
		'sale'      => 'Sale',
	);
	$stories = array();
	$html    = '';
	foreach ( $circles as $key => $label ) {
		$items = genz_ids_for( $key, 6 );
		if ( ! $items ) {
			continue;
		}
		$thumb = 'new' === $key
			? GENZ_URI . '/assets/img/generated/col-new-thumb.webp'
			: genz_img_url( get_post_thumbnail_id( $items[0] ), 'genz-thumb' );

		$stories[ $key ] = array(
			'label' => $label,
			'thumb' => $thumb,
			'items' => $items,
			'all'   => genz_cat_url( $key ),
		);
		$html .= sprintf(
			'<button class="circle%1$s" type="button" data-story="%2$s" aria-label="%3$s"><span class="circle-img"><img src="%4$s" alt="" width="74" height="74" decoding="async"></span>%5$s</button>',
			'sale' === $key ? ' sale' : '',
			esc_attr( $key ),
			esc_attr( sprintf( 'View %s story', $label ) ),
			esc_url( $thumb ),
			esc_html( $label )
		);
	}
	echo '<nav class="circles" aria-label="' . esc_attr__( 'Category stories', 'genz' ) . '"><div class="circles-row">' . $html . '</div></nav>'; // phpcs:ignore WordPress.Security.EscapeOutput -- escaped above.
	$data = array(
		'stories' => $stories,
		'looks'   => genz_looks(),
	);
	echo '<script type="application/json" id="genz-data">' . wp_json_encode( $data, JSON_HEX_TAG | JSON_UNESCAPED_SLASHES ) . '</script>';
}

/**
 * Print a horizontal product rail.
 *
 * @param string $id    Element ID.
 * @param string $title Heading.
 * @param string $sub   Sub-heading.
 * @param int[]  $ids   Product IDs.
 * @param string $link  "View all" URL.
 * @param bool   $flush Remove top padding.
 */
function genz_rail( $id, $title, $sub, $ids, $link, $flush = true ) {
	if ( ! $ids ) {
		return;
	}
	?>
	<section class="section"<?php echo $flush ? ' style="padding-top:0"' : ''; ?>>
		<div class="wrap">
			<div class="sec-head reveal">
				<div><h2 class="display"><?php echo esc_html( $title ); ?></h2><p><?php echo esc_html( $sub ); ?></p></div>
				<div class="ctrls">
					<button class="ctrl" type="button" data-rail="<?php echo esc_attr( $id ); ?>" data-dir="-1" aria-label="<?php esc_attr_e( 'Previous products', 'genz' ); ?>"><?php echo genz_icon( 'left' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
					<button class="ctrl" type="button" data-rail="<?php echo esc_attr( $id ); ?>" data-dir="1" aria-label="<?php esc_attr_e( 'Next products', 'genz' ); ?>"><?php echo genz_icon( 'right' ); // phpcs:ignore WordPress.Security.EscapeOutput ?></button>
				</div>
			</div>
			<div class="rail" id="<?php echo esc_attr( $id ); ?>">
				<?php array_map( 'genz_product_card', $ids ); ?>
			</div>
			<a class="view-all" href="<?php echo esc_url( $link ); ?>"><?php esc_html_e( 'View all', 'genz' ); ?></a>
		</div>
	</section>
	<?php
}

/**
 * Look builder sets (product IDs per slot). Matches the live store's product IDs.
 *
 * @return array
 */
function genz_look_ids() {
	$defaults = array(
		'her_neck'  => '240,242,241,243',
		'her_ears'  => '244,245',
		'her_wrist' => '249,247,250,248,246',
		'his_neck'  => '232,230,228,234,237',
		'his_wrist' => '233,231,229,239',
	);
	$s = get_option( 'genz_settings', array() );
	return wp_parse_args( isset( $s['looks'] ) && is_array( $s['looks'] ) ? $s['looks'] : array(), $defaults );
}

/**
 * Product IDs from a comma list.
 *
 * @param string $list Comma-separated IDs.
 * @return int[]
 */
function genz_id_list( $list ) {
	return array_values( array_filter( array_map( 'absint', explode( ',', (string) $list ) ) ) );
}

/**
 * Look builder sets (product IDs per slot), from Gen Z Settings.
 *
 * @return array
 */
function genz_looks() {
	$ids   = genz_look_ids();
	$looks = array(
		'her' => array(
			'label' => 'Her look',
			'slots' => array(
				array( 'key' => 'neck', 'label' => 'Necklace', 'options' => genz_id_list( $ids['her_neck'] ) ),
				array( 'key' => 'ears', 'label' => 'Earrings', 'options' => genz_id_list( $ids['her_ears'] ) ),
				array( 'key' => 'wrist', 'label' => 'Bracelet', 'options' => genz_id_list( $ids['her_wrist'] ) ),
			),
		),
		'his' => array(
			'label' => 'His look',
			'slots' => array(
				array( 'key' => 'neck', 'label' => 'Chain', 'options' => genz_id_list( $ids['his_neck'] ) ),
				array( 'key' => 'wrist', 'label' => 'Bracelet', 'options' => genz_id_list( $ids['his_wrist'] ) ),
			),
		),
	);
	// Drop products that no longer exist, then empty slots.
	foreach ( $looks as $k => $look ) {
		foreach ( $look['slots'] as $i => $slot ) {
			$looks[ $k ]['slots'][ $i ]['options'] = array_values(
				array_filter(
					$slot['options'],
					function ( $pid ) {
						$p = wc_get_product( $pid );
						return $p && $p->is_visible();
					}
				)
			);
		}
		$looks[ $k ]['slots'] = array_values(
			array_filter(
				$looks[ $k ]['slots'],
				function ( $s ) {
					return ! empty( $s['options'] );
				}
			)
		);
	}
	return $looks;
}

/**
 * Worn (close-up) photo for a look-builder tile: a gallery image named "-close", else any gallery image, else the main one.
 *
 * @param WC_Product $p Product.
 * @return string
 */
function genz_tile_img( $p ) {
	$urls = array_filter( array_map( 'genz_img_url', $p->get_gallery_image_ids() ) );
	foreach ( $urls as $u ) {
		if ( preg_match( '/-close[.-]/', $u ) ) {
			return $u;
		}
	}
	foreach ( $urls as $u ) {
		if ( preg_match( '/-model[.-]/', $u ) ) {
			return $u;
		}
	}
	return genz_img_url( $p->get_image_id() );
}

/**
 * Print the "Build your look" section.
 */
function genz_look_builder() {
	$looks = genz_looks();
	if ( empty( $looks['her']['slots'] ) ) {
		return;
	}
	$look  = $looks['her'];
	$sel   = array();
	$total = 0;
	$reg   = 0;
	foreach ( $look['slots'] as $s ) {
		$p                 = wc_get_product( $s['options'][0] );
		$sel[ $s['key'] ] = $p;
		$total           += (float) $p->get_price();
		$reg             += (float) ( $p->get_regular_price() ? $p->get_regular_price() : $p->get_price() );
	}
	$close = str_replace( '<svg', '<svg', genz_icon( 'close' ) );
	?>
	<section class="section look-builder lb-bold" id="look-builder" style="padding-top:0">
		<div class="wrap"><div class="lb-card">
			<div class="lb-head reveal">
				<div><span class="dash"></span><h2 class="display"><?php esc_html_e( 'Build your look', 'genz' ); ?></h2>
					<p><?php esc_html_e( 'Pick a piece for each spot, see it worn, then add one piece or the whole look.', 'genz' ); ?></p></div>
				<div class="lb-switch" role="tablist" aria-label="<?php esc_attr_e( 'Look', 'genz' ); ?>">
					<button class="on" type="button" role="tab" aria-selected="true" data-look-set="her"><?php esc_html_e( 'Her look', 'genz' ); ?></button>
					<?php if ( ! empty( $looks['his']['slots'] ) ) : ?>
						<button type="button" role="tab" aria-selected="false" data-look-set="his"><?php esc_html_e( 'His look', 'genz' ); ?></button>
					<?php endif; ?>
				</div>
			</div>
			<div class="lb-grid">
				<div class="lb-tiles lb-n<?php echo count( $look['slots'] ); ?>" id="lb-tiles">
					<?php foreach ( $look['slots'] as $s ) : ?>
						<figure class="lb-tile lb-<?php echo esc_attr( $s['key'] ); ?>"><img src="<?php echo esc_url( genz_tile_img( $sel[ $s['key'] ] ) ); ?>" alt="<?php echo esc_attr( $sel[ $s['key'] ]->get_name() . ' worn' ); ?>" width="500" height="625" loading="lazy" decoding="async"><figcaption><?php echo esc_html( $s['label'] ); ?></figcaption></figure>
					<?php endforeach; ?>
				</div>
				<div class="lb-panel">
					<div id="lb-slots">
						<?php
						foreach ( $look['slots'] as $s ) :
							$p = $sel[ $s['key'] ];
							?>
							<div class="lb-slot" data-slot="<?php echo esc_attr( $s['key'] ); ?>"><div class="lb-sel">
								<span class="lb-label"><?php echo esc_html( $s['label'] ); ?></span>
								<a class="lb-name" href="<?php echo esc_url( $p->get_permalink() ); ?>"><?php echo esc_html( $p->get_name() ); ?></a>
								<span class="lb-price"><?php echo esc_html( genz_rs( $p->get_price() ) ); ?></span>
								<button class="lb-add" type="button" data-add="<?php echo esc_attr( $p->get_id() ); ?>"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Add', 'genz' ); ?></button></div>
								<div class="lb-opts" role="radiogroup" aria-label="<?php echo esc_attr( 'Choose ' . strtolower( $s['label'] ) ); ?>">
									<button class="lb-opt lb-none-opt" type="button" role="radio" aria-checked="false" data-pick="<?php echo esc_attr( $s['key'] ); ?>:0" aria-label="<?php echo esc_attr( 'No ' . strtolower( $s['label'] ) ); ?>"><span class="lb-none"><?php echo $close; // phpcs:ignore WordPress.Security.EscapeOutput ?></span></button>
									<?php
									foreach ( $s['options'] as $oid ) :
										$o  = wc_get_product( $oid );
										$on = $oid === $p->get_id();
										?>
										<button class="lb-opt<?php echo $on ? ' on' : ''; ?>" type="button" role="radio" aria-checked="<?php echo $on ? 'true' : 'false'; ?>" data-pick="<?php echo esc_attr( $s['key'] . ':' . $oid ); ?>" aria-label="<?php echo esc_attr( $o->get_name() . ', ' . genz_rs( $o->get_price() ) ); ?>"><img src="<?php echo esc_url( genz_img_url( $o->get_image_id(), 'genz-thumb' ) ); ?>" alt="" width="52" height="52" loading="lazy"></button>
									<?php endforeach; ?>
								</div></div>
						<?php endforeach; ?>
					</div>
					<div class="lb-slot lb-gift"><div class="lb-sel"><span class="lb-label"><?php esc_html_e( 'Gift packaging (optional)', 'genz' ); ?></span>
						<span class="lb-name" id="lb-gift-label"><?php esc_html_e( 'No gift packaging', 'genz' ); ?></span>
						<a class="lb-note" href="<?php echo esc_url( wc_get_cart_url() . '#gift' ); ?>"><?php echo genz_icon( 'mail' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Note card', 'genz' ); ?></a></div>
						<div class="lb-opts" role="radiogroup" aria-label="<?php esc_attr_e( 'Gift packaging', 'genz' ); ?>">
							<?php foreach ( genz_gift_options() as $g ) : ?>
								<button class="lb-opt lb-gift-opt<?php echo 'none' === $g['key'] ? ' on' : ''; ?>" type="button" role="radio" aria-checked="<?php echo 'none' === $g['key'] ? 'true' : 'false'; ?>" data-lb-pack="<?php echo esc_attr( $g['key'] ); ?>" aria-label="<?php echo esc_attr( $g['label'] . ( $g['price'] ? ', ' . genz_rs( $g['price'] ) : '' ) ); ?>">
									<?php if ( $g['img'] ) : ?>
										<img src="<?php echo esc_url( $g['img'] ); ?>" alt="" width="50" height="50" loading="lazy">
									<?php else : ?>
										<span class="lb-none"><?php echo $close; // phpcs:ignore WordPress.Security.EscapeOutput ?></span>
									<?php endif; ?>
								</button>
							<?php endforeach; ?>
						</div></div>
					<div class="lb-total"><span id="lb-total-label"><?php esc_html_e( 'Full look', 'genz' ); ?></span><span><del id="lb-reg"><?php echo esc_html( genz_rs( $reg ) ); ?></del><b id="lb-sum"><?php echo esc_html( genz_rs( $total ) ); ?></b></span></div>
					<button class="btn btn-dark btn-block" type="button" id="lb-all" data-add-set="<?php echo esc_attr( implode( ',', array_map( function ( $p ) { return $p->get_id(); }, $sel ) ) ); ?>" data-pack="none"><?php echo genz_icon( 'bag' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Add full look to bag', 'genz' ); ?></button>
				</div>
			</div>
		</div></div>
	</section>
	<?php
}

/**
 * Announcement bar lines from Gen Z Settings (with <b> for the gold words).
 *
 * @return string[]
 */
function genz_announcements() {
	$s = get_option( 'genz_settings', array() );
	if ( ! empty( $s['announce'] ) && is_array( $s['announce'] ) ) {
		return $s['announce'];
	}
	return array(
		'Cash on Delivery <b>all over Pakistan</b>',
		'Free delivery · <b>' . (int) genz_opt( 'return_days' ) . '-day returns</b>',
		'Order on WhatsApp: <b>' . esc_html( genz_opt( 'phone' ) ) . '</b>',
	);
}

/**
 * Latest approved product reviews for the home page (only real ones; the section hides when there are none).
 *
 * @param int $n How many.
 * @return WP_Comment[]
 */
function genz_home_reviews( $n = 10 ) {
	return get_comments(
		array(
			'post_type' => 'product',
			'status'    => 'approve',
			'type'      => 'review',
			'number'    => $n,
		)
	);
}
