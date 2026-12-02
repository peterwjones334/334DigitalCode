<?php get_header(); ?>

<main class="site-main" id="main" role="main">
    <div class="container">

        <?php if ( have_posts() ) : ?>

            <div class="post-list">
                <?php while ( have_posts() ) : the_post(); ?>

                    <article id="post-<?php the_ID(); ?>" <?php post_class( 'post-card' ); ?>>

                        <?php if ( has_post_thumbnail() ) : ?>
                            <div class="post-thumbnail">
                                <a href="<?php the_permalink(); ?>">
                                    <?php the_post_thumbnail( 'large' ); ?>
                                </a>
                            </div>
                        <?php endif; ?>

                        <div class="post-meta">
                            <time datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>">
                                <?php echo get_the_date( 'F j, Y' ); ?>
                            </time>

                            <?php
                            $categories = get_the_category();
                            if ( $categories ) :
                                $cat = $categories[0];
                            ?>
                                <span class="sep">/</span>
                                <span class="post-category">
                                    <a href="<?php echo esc_url( get_category_link( $cat->term_id ) ); ?>">
                                        <?php echo esc_html( $cat->name ); ?>
                                    </a>
                                </span>
                            <?php endif; ?>

                            <span class="sep">/</span>
                            <?php echo get_the_author(); ?>
                        </div>

                        <h2 class="post-title">
                            <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
                        </h2>

                        <div class="post-excerpt">
                            <?php the_excerpt(); ?>
                        </div>

                        <a class="read-more" href="<?php the_permalink(); ?>">
                            Read more
                        </a>

                    </article>

                <?php endwhile; ?>
            </div>

            <nav class="pagination" aria-label="Posts navigation">
                <?php
                echo paginate_links( [
                    'prev_text' => '← Older',
                    'next_text' => 'Newer →',
                    'type'      => 'plain',
                ] );
                ?>
            </nav>

        <?php else : ?>

            <div class="no-posts">
                <p>No posts found. Start writing!</p>
            </div>

        <?php endif; ?>

    </div>
</main>

<?php get_footer(); ?>
