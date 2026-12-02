<?php
/**
 * Minimal Blog — functions.php
 */

if ( ! defined( 'ABSPATH' ) ) exit;

/* ─────────────────────────────────────
   Theme Setup
───────────────────────────────────── */
function minimal_blog_setup() {
    add_theme_support( 'automatic-feed-links' );
    add_theme_support( 'title-tag' );
    add_theme_support( 'post-thumbnails' );
    add_theme_support( 'html5', [ 'search-form', 'comment-form', 'gallery', 'caption' ] );

    register_nav_menus( [
        'primary' => __( 'Primary Menu', 'minimal-blog' ),
        'footer'  => __( 'Footer Menu',  'minimal-blog' ),
    ] );
}
add_action( 'after_setup_theme', 'minimal_blog_setup' );

/* ─────────────────────────────────────
   Enqueue Styles & Scripts
───────────────────────────────────── */
function minimal_blog_enqueue() {
    wp_enqueue_style(
        'minimal-blog-style',
        get_stylesheet_uri(),
        [],
        wp_get_theme()->get( 'Version' )
    );

    wp_enqueue_script(
        'minimal-blog-nav',
        get_template_directory_uri() . '/js/nav.js',
        [],
        '1.0.0',
        true
    );
}
add_action( 'wp_enqueue_scripts', 'minimal_blog_enqueue' );

/* ─────────────────────────────────────
   Excerpt Length
───────────────────────────────────── */
function minimal_blog_excerpt_length( $length ) {
    return 30;
}
add_filter( 'excerpt_length', 'minimal_blog_excerpt_length' );

function minimal_blog_excerpt_more( $more ) {
    return '…';
}
add_filter( 'excerpt_more', 'minimal_blog_excerpt_more' );
