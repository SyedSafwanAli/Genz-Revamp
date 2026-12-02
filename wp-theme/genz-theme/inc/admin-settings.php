<?php
/**
 * "Gen Z Settings" admin page: everything on the site that changes often, without touching code.
 *
 * Sections: store details, announcement bar, home banner slides, gift packaging, Build your look sets,
 * and the text of the shop / New arrivals / Under 999 / Sale pages.
 * Saved in the "genz_settings" option (and "genz_listing_seo" for page text).
 * Shop managers can use it (capability: manage_woocommerce).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Settings, merged with defaults.
 *
 * @return array
 */
function genz_settings() {
	$s = get_option( 'genz_settings', array() );
	return wp_parse_args( is_array( $s ) ? $s : array(), genz_default_settings() );
}

add_action( 'admin_menu', 'genz_settings_menu' );
/**
 * Add the menu item.
 */
function genz_settings_menu() {
	add_menu_page( 'Gen Z Settings', 'Gen Z Settings', 'manage_woocommerce', 'genz-settings', 'genz_settings_page', 'dashicons-star-filled', 56 );
}

add_action( 'admin_enqueue_scripts', 'genz_settings_assets' );
/**
 * Media picker for the banner images.
 *
 * @param string $hook Admin page hook.
 */
function genz_settings_assets( $hook ) {
	if ( 'toplevel_page_genz-settings' !== $hook ) {
		return;
	}
	wp_enqueue_media();
	wp_add_inline_script(
		'media-editor',
		"document.addEventListener('click',function(e){var b=e.target.closest('[data-genz-media]');if(!b)return;e.preventDefault();var input=document.getElementById(b.getAttribute('data-genz-media')),prev=document.getElementById(b.getAttribute('data-genz-media')+'-prev');var f=wp.media({title:'Choose image',multiple:false,library:{type:'image'}});f.on('select',function(){var a=f.state().get('selection').first().toJSON();input.value=a.id;if(prev){prev.src=(a.sizes&&a.sizes.medium?a.sizes.medium.url:a.url);prev.hidden=false;}});f.open();});document.addEventListener('click',function(e){var b=e.target.closest('[data-genz-clear]');if(!b)return;e.preventDefault();var id=b.getAttribute('data-genz-clear');document.getElementById(id).value='';var p=document.getElementById(id+'-prev');if(p)p.hidden=true;});"
	);
}

add_action( 'admin_post_genz_save_settings', 'genz_save_settings' );
/**
 * Save the form.
 */
function genz_save_settings() {
	if ( ! current_user_can( 'manage_woocommerce' ) ) {
		wp_die( esc_html__( 'You are not allowed to change these settings.', 'genz' ) );
	}
	check_admin_referer( 'genz_settings' );
	$in  = isset( $_POST['genz'] ) && is_array( $_POST['genz'] ) ? wp_unslash( $_POST['genz'] ) : array(); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- each field is sanitized below.
	$out = genz_settings();

	// Store details.
	foreach ( array( 'phone', 'city', 'handle', 'delivery_days' ) as $k ) {
		if ( isset( $in[ $k ] ) ) {
			$out[ $k ] = sanitize_text_field( $in[ $k ] );
		}
	}
	if ( isset( $in['phone'] ) ) {
		$digits            = preg_replace( '/\D+/', '', $in['phone'] );
		$intl              = preg_match( '/^0(3\d{9})$/', $digits, $m ) ? '92' . $m[1] : $digits;
		$out['whatsapp']   = $intl;
		$out['phone_intl'] = '+' . $intl;
	}
	if ( isset( $in['email'] ) ) {
		$out['email'] = sanitize_email( $in['email'] );
	}
	foreach ( array( 'instagram', 'tiktok', 'facebook' ) as $k ) {
		if ( isset( $in[ $k ] ) ) {
			$out[ $k ] = esc_url_raw( $in[ $k ] );
		}
	}
	if ( isset( $in['return_days'] ) ) {
		$out['return_days'] = max( 0, min( 60, (int) $in['return_days'] ) );
	}

	// Announcement bar: up to 3 lines, <b> allowed.
	$out['announce'] = array();
	foreach ( array_slice( (array) ( isset( $in['announce'] ) ? $in['announce'] : array() ), 0, 3 ) as $line ) {
		$line = trim( wp_kses( $line, array( 'b' => array() ) ) );
		if ( '' !== $line ) {
			$out['announce'][] = $line;
		}
	}

	// Banner slides.
	$out['slides'] = array();
	foreach ( array_slice( (array) ( isset( $in['slides'] ) ? $in['slides'] : array() ), 0, 4 ) as $s ) {
		$slide = array(
			'desktop' => absint( isset( $s['desktop'] ) ? $s['desktop'] : 0 ),
			'mobile'  => absint( isset( $s['mobile'] ) ? $s['mobile'] : 0 ),
			'alt'     => sanitize_text_field( isset( $s['alt'] ) ? $s['alt'] : '' ),
			'kicker'  => sanitize_text_field( isset( $s['kicker'] ) ? $s['kicker'] : '' ),
			'line1'   => sanitize_text_field( isset( $s['line1'] ) ? $s['line1'] : '' ),
			'line2'   => sanitize_text_field( isset( $s['line2'] ) ? $s['line2'] : '' ),
			'text'    => sanitize_text_field( isset( $s['text'] ) ? $s['text'] : '' ),
			'button'  => sanitize_text_field( isset( $s['button'] ) ? $s['button'] : '' ),
			'link'    => esc_url_raw( isset( $s['link'] ) ? $s['link'] : '' ),
		);
		if ( $slide['desktop'] && ( $slide['line1'] || $slide['line2'] ) ) {
			$out['slides'][] = $slide;
		}
	}

	// Gift packaging.
	foreach ( array( 'pouch', 'box', 'premium' ) as $k ) {
		if ( isset( $in['gift'][ $k ] ) ) {
			$g                    = $in['gift'][ $k ];
			$out['gift'][ $k ] = array(
				'label' => sanitize_text_field( isset( $g['label'] ) ? $g['label'] : '' ),
				'desc'  => sanitize_text_field( isset( $g['desc'] ) ? $g['desc'] : '' ),
				'price' => max( 0, (int) ( isset( $g['price'] ) ? $g['price'] : 0 ) ),
				'on'    => ! empty( $g['on'] ),
				'img'   => absint( isset( $g['img'] ) ? $g['img'] : 0 ),
			);
		}
	}

	// Build your look: product IDs per slot.
	foreach ( array( 'her_neck', 'her_ears', 'her_wrist', 'his_neck', 'his_wrist' ) as $k ) {
		if ( isset( $in['looks'][ $k ] ) ) {
			$out['looks'][ $k ] = implode( ',', array_slice( array_filter( array_map( 'absint', explode( ',', $in['looks'][ $k ] ) ) ), 0, 8 ) );
		}
	}

	update_option( 'genz_settings', $out );

	// Shop page text.
	$seo = get_option( 'genz_listing_seo', array() );
	foreach ( array( 'all', 'new', 'under999', 'sale' ) as $k ) {
		if ( ! isset( $in['listing'][ $k ] ) ) {
			continue;
		}
		$l   = $in['listing'][ $k ];
		$faq = array();
		foreach ( preg_split( '/\r\n|\r|\n/', isset( $l['faq'] ) ? $l['faq'] : '' ) as $row ) {
			$parts = array_map( 'trim', explode( '|', $row, 2 ) );
			if ( 2 === count( $parts ) && '' !== $parts[0] && '' !== $parts[1] ) {
				$faq[] = array( 'q' => sanitize_text_field( $parts[0] ), 'a' => sanitize_text_field( $parts[1] ) );
			}
		}
		$seo[ $k ] = array_merge(
			is_array( isset( $seo[ $k ] ) ? $seo[ $k ] : null ) ? $seo[ $k ] : array(),
			array(
				'h1'        => sanitize_text_field( isset( $l['h1'] ) ? $l['h1'] : '' ),
				'intro'     => sanitize_textarea_field( isset( $l['intro'] ) ? $l['intro'] : '' ),
				'body_html' => wp_kses_post( isset( $l['body_html'] ) ? $l['body_html'] : '' ),
				'faq'       => $faq,
			)
		);
	}
	update_option( 'genz_listing_seo', $seo );
	delete_transient( 'genz_products_js' );

	wp_safe_redirect( add_query_arg( array( 'page' => 'genz-settings', 'saved' => 1 ), admin_url( 'admin.php' ) ) );
	exit;
}

/**
 * One text input row.
 *
 * @param string $name  Field name inside genz[...].
 * @param string $label Label.
 * @param string $value Value.
 * @param string $type  Input type.
 * @param string $help  Help text.
 */
function genz_field( $name, $label, $value, $type = 'text', $help = '' ) {
	$id = 'genz-' . preg_replace( '/[^a-z0-9]+/i', '-', $name );
	printf(
		'<tr><th scope="row"><label for="%1$s">%2$s</label></th><td><input class="regular-text" id="%1$s" name="genz%3$s" type="%4$s" value="%5$s">%6$s</td></tr>',
		esc_attr( $id ),
		esc_html( $label ),
		esc_attr( $name ),
		esc_attr( $type ),
		esc_attr( $value ),
		$help ? '<p class="description">' . esc_html( $help ) . '</p>' : ''
	);
}

/**
 * Image picker row.
 *
 * @param string $name  Field name.
 * @param string $label Label.
 * @param int    $id    Attachment ID.
 */
function genz_image_field( $name, $label, $id ) {
	$fid = 'genz-' . preg_replace( '/[^a-z0-9]+/i', '-', $name );
	$src = $id ? wp_get_attachment_image_url( $id, 'medium' ) : '';
	printf(
		'<tr><th scope="row">%1$s</th><td><input type="hidden" id="%2$s" name="genz%3$s" value="%4$s"><img id="%2$s-prev" src="%5$s" alt="" style="max-width:240px;height:auto;display:block;margin:0 0 8px"%6$s><button class="button" data-genz-media="%2$s">Choose image</button> <button class="button-link" data-genz-clear="%2$s">Remove</button></td></tr>',
		esc_html( $label ),
		esc_attr( $fid ),
		esc_attr( $name ),
		esc_attr( $id ? $id : '' ),
		esc_url( $src ),
		$src ? '' : ' hidden'
	);
}

/**
 * The settings page.
 */
function genz_settings_page() {
	if ( ! current_user_can( 'manage_woocommerce' ) ) {
		return;
	}
	$s      = genz_settings();
	$seo    = get_option( 'genz_listing_seo', array() );
	$slides = genz_hero_slides( true );
	$gifts  = genz_gift_options( true );
	$looks  = genz_look_ids();
	?>
	<div class="wrap">
		<h1>Gen Z Settings</h1>
		<?php if ( isset( $_GET['saved'] ) ) : // phpcs:ignore WordPress.Security.NonceVerification.Recommended -- display only. ?>
			<div class="notice notice-success is-dismissible"><p>Settings saved.</p></div>
		<?php endif; ?>
		<p>Change what the store shows without touching code. Products, prices and categories are edited under Products.</p>
		<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
			<input type="hidden" name="action" value="genz_save_settings">
			<?php wp_nonce_field( 'genz_settings' ); ?>

			<h2>Store details</h2>
			<table class="form-table" role="presentation">
				<?php
				genz_field( '[phone]', 'Phone / WhatsApp', $s['phone'], 'text', 'Shown on the site. WhatsApp links use this number.' );
				genz_field( '[email]', 'Email', $s['email'], 'email' );
				genz_field( '[city]', 'City (footer)', $s['city'] );
				genz_field( '[delivery_days]', 'Delivery time', $s['delivery_days'], 'text', 'e.g. 3–5 working days' );
				genz_field( '[return_days]', 'Return days', (string) $s['return_days'], 'number' );
				genz_field( '[instagram]', 'Instagram link', $s['instagram'], 'url' );
				genz_field( '[tiktok]', 'TikTok link', $s['tiktok'], 'url' );
				genz_field( '[facebook]', 'Facebook link', $s['facebook'], 'url' );
				genz_field( '[handle]', 'Social handle', $s['handle'], 'text', 'Shown on the banner and home page, e.g. @genzjewellery_' );
				?>
			</table>

			<h2>Announcement bar</h2>
			<p class="description">The top black bar rotates these lines. Wrap words in &lt;b&gt;…&lt;/b&gt; to show them in gold. Leave a line empty to drop it.</p>
			<table class="form-table" role="presentation">
				<?php
				$ann = genz_announcements();
				for ( $i = 0; $i < 3; $i++ ) {
					genz_field( "[announce][$i]", 'Line ' . ( $i + 1 ), isset( $ann[ $i ] ) ? $ann[ $i ] : '' );
				}
				?>
			</table>

			<h2>Home banner (slider)</h2>
			<p class="description">Up to 4 slides. Desktop image about 1920×823 (wide), mobile image about 900×1125 (tall), dark background with empty space for the text. A slide needs a desktop image and a heading.</p>
			<?php for ( $i = 0; $i < 4; $i++ ) : $sl = isset( $slides[ $i ] ) ? $slides[ $i ] : array(); ?>
				<h3>Slide <?php echo esc_html( $i + 1 ); ?></h3>
				<table class="form-table" role="presentation">
					<?php
					genz_image_field( "[slides][$i][desktop]", 'Desktop image', isset( $sl['desktop'] ) ? (int) $sl['desktop'] : 0 );
					genz_image_field( "[slides][$i][mobile]", 'Mobile image', isset( $sl['mobile'] ) ? (int) $sl['mobile'] : 0 );
					genz_field( "[slides][$i][kicker]", 'Small heading', isset( $sl['kicker'] ) ? $sl['kicker'] : '' );
					genz_field( "[slides][$i][line1]", 'Heading (white)', isset( $sl['line1'] ) ? $sl['line1'] : '' );
					genz_field( "[slides][$i][line2]", 'Heading (gold)', isset( $sl['line2'] ) ? $sl['line2'] : '' );
					genz_field( "[slides][$i][text]", 'Text', isset( $sl['text'] ) ? $sl['text'] : '' );
					genz_field( "[slides][$i][button]", 'Button text', isset( $sl['button'] ) ? $sl['button'] : '' );
					genz_field( "[slides][$i][link]", 'Button link', isset( $sl['link'] ) ? $sl['link'] : '', 'url' );
					genz_field( "[slides][$i][alt]", 'Image description', isset( $sl['alt'] ) ? $sl['alt'] : '', 'text', 'For Google and screen readers, e.g. "Model wearing a gold chain".' );
					?>
				</table>
			<?php endfor; ?>

			<h2>Gift packaging</h2>
			<table class="form-table" role="presentation">
				<?php foreach ( $gifts as $g ) : if ( 'none' === $g['key'] ) { continue; } ?>
					<tr><th scope="row"><?php echo esc_html( ucfirst( $g['key'] ) ); ?></th><td>
						<label><input type="checkbox" name="genz[gift][<?php echo esc_attr( $g['key'] ); ?>][on]" value="1" <?php checked( ! empty( $g['on'] ) ); ?>> Offer this option</label><br>
						<input class="regular-text" name="genz[gift][<?php echo esc_attr( $g['key'] ); ?>][label]" value="<?php echo esc_attr( $g['label'] ); ?>" placeholder="Name"><br>
						<input class="regular-text" name="genz[gift][<?php echo esc_attr( $g['key'] ); ?>][desc]" value="<?php echo esc_attr( $g['desc'] ); ?>" placeholder="Short description"><br>
						Rs <input type="number" min="0" step="1" name="genz[gift][<?php echo esc_attr( $g['key'] ); ?>][price]" value="<?php echo esc_attr( $g['price'] ); ?>"><br><br>
						<?php $genz_gid = 'genz-gift-' . $g['key'] . '-img'; ?>
						<input type="hidden" id="<?php echo esc_attr( $genz_gid ); ?>" name="genz[gift][<?php echo esc_attr( $g['key'] ); ?>][img]" value="<?php echo esc_attr( $g['img_id'] ? $g['img_id'] : '' ); ?>">
						<img id="<?php echo esc_attr( $genz_gid ); ?>-prev" src="<?php echo esc_url( $g['img'] ); ?>" alt="" style="width:80px;height:80px;object-fit:cover;display:block;margin:0 0 6px">
						<button class="button" data-genz-media="<?php echo esc_attr( $genz_gid ); ?>">Change photo</button> <span class="description">Square photo, about 400×400.</span>
					</td></tr>
				<?php endforeach; ?>
			</table>

			<h2>Build your look</h2>
			<p class="description">Product IDs for each spot, separated by commas (the first one is shown first). Find a product's ID by hovering it in Products.</p>
			<table class="form-table" role="presentation">
				<?php
				genz_field( '[looks][her_neck]', 'Her look: necklace', $looks['her_neck'] );
				genz_field( '[looks][her_ears]', 'Her look: earrings', $looks['her_ears'] );
				genz_field( '[looks][her_wrist]', 'Her look: bracelet', $looks['her_wrist'] );
				genz_field( '[looks][his_neck]', 'His look: chain', $looks['his_neck'] );
				genz_field( '[looks][his_wrist]', 'His look: bracelet', $looks['his_wrist'] );
				?>
			</table>

			<h2>Shop page text</h2>
			<p class="description">Category pages are edited under Products → Categories. These are the pages that are not categories. FAQ: one per line, as "Question | Answer".</p>
			<?php
			foreach ( array( 'all' => 'Shop (all jewellery)', 'new' => 'New arrivals', 'under999' => 'Under Rs 999', 'sale' => 'Sale' ) as $k => $title ) :
				$l   = isset( $seo[ $k ] ) && is_array( $seo[ $k ] ) ? $seo[ $k ] : array();
				$faq = implode( "\n", array_map( function ( $f ) { return $f['q'] . ' | ' . $f['a']; }, isset( $l['faq'] ) ? (array) $l['faq'] : array() ) );
				?>
				<h3><?php echo esc_html( $title ); ?></h3>
				<table class="form-table" role="presentation">
					<?php genz_field( "[listing][$k][h1]", 'Heading', isset( $l['h1'] ) ? $l['h1'] : '' ); ?>
					<tr><th scope="row"><label for="genz-intro-<?php echo esc_attr( $k ); ?>">Intro</label></th><td><textarea class="large-text" rows="2" id="genz-intro-<?php echo esc_attr( $k ); ?>" name="genz[listing][<?php echo esc_attr( $k ); ?>][intro]"><?php echo esc_textarea( isset( $l['intro'] ) ? $l['intro'] : '' ); ?></textarea></td></tr>
					<tr><th scope="row"><label for="genz-body-<?php echo esc_attr( $k ); ?>">Buying guide</label></th><td><textarea class="large-text code" rows="6" id="genz-body-<?php echo esc_attr( $k ); ?>" name="genz[listing][<?php echo esc_attr( $k ); ?>][body_html]"><?php echo esc_textarea( isset( $l['body_html'] ) ? $l['body_html'] : '' ); ?></textarea><p class="description">Each &lt;h2&gt; heading starts a new card.</p></td></tr>
					<tr><th scope="row"><label for="genz-faq-<?php echo esc_attr( $k ); ?>">FAQ</label></th><td><textarea class="large-text" rows="4" id="genz-faq-<?php echo esc_attr( $k ); ?>" name="genz[listing][<?php echo esc_attr( $k ); ?>][faq]"><?php echo esc_textarea( $faq ); ?></textarea></td></tr>
				</table>
			<?php endforeach; ?>

			<?php submit_button( 'Save settings' ); ?>
		</form>
	</div>
	<?php
}
