<?php
/**
 * Store settings, edited on the "Gen Z Settings" admin page (inc/admin-settings.php) and stored in the "genz_settings" option.
 * Every value has a default so the theme works on a fresh install.
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

/**
 * Default store settings.
 *
 * @return array
 */
function genz_default_settings() {
	return array(
		'phone'         => '0335 3210988',
		'phone_intl'    => '+923353210988',
		'whatsapp'      => '923353210988',
		'email'         => 'genzjewellery.official@gmail.com',
		'city'          => 'Karachi, Pakistan',
		'instagram'     => 'https://www.instagram.com/genzjewellery_',
		'tiktok'        => 'https://www.tiktok.com/@genzjewellery_',
		'facebook'      => 'https://www.facebook.com/genzjewellery',
		'handle'        => '@genzjewellery_',
		'delivery_days' => '3–5 working days',
		'return_days'   => 7,
	);
}

/**
 * Read one store setting.
 *
 * @param string $key Setting key.
 * @return mixed
 */
function genz_opt( $key ) {
	static $settings = null;
	if ( null === $settings ) {
		$saved    = get_option( 'genz_settings', array() );
		$settings = wp_parse_args( is_array( $saved ) ? $saved : array(), genz_default_settings() );
	}
	return isset( $settings[ $key ] ) ? $settings[ $key ] : '';
}

/**
 * WhatsApp chat link.
 *
 * @return string
 */
function genz_wa_url() {
	return 'https://wa.me/' . rawurlencode( (string) genz_opt( 'whatsapp' ) );
}
