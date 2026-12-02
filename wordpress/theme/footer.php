<footer class="site-footer" role="contentinfo">
    <div class="container">
        <div class="footer-inner">

            <p class="footer-copy">
                &copy; <?php echo date( 'Y' ); ?>
                <a href="<?php echo esc_url( home_url( '/' ) ); ?>">
                    <?php bloginfo( 'name' ); ?>
                </a>
                &mdash; All rights reserved.
            </p>

            <nav class="footer-nav" aria-label="Footer">
                <?php
                wp_nav_menu( [
                    'theme_location' => 'footer',
                    'container'      => false,
                    'fallback_cb'    => false,
                ] );
                ?>
            </nav>

        </div>
    </div>
</footer>

<?php wp_footer(); ?>
</body>
</html>
