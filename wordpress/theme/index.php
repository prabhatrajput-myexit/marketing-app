<?php get_header(); ?>
<main id="main" <?php if (!is_front_page()) echo 'class="article-main"'; ?>>
<?php if (have_posts()) : while (have_posts()) : the_post(); ?>
<?php if (!is_front_page() && get_post_type() === 'post') : ?><h1><?php the_title(); ?></h1><?php endif; ?>
<?php the_content(); ?>
<?php endwhile; else: ?><h1>Page not found.</h1><p><a href="/">Return to MyExit</a></p><?php endif; ?>
</main>
<?php get_footer(); ?>
