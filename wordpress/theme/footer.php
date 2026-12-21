<footer class="site-footer"><div class="container">
<div class="footer-top">
    <a class="brand" href="/">
        <img src="<?php echo esc_url(get_template_directory_uri().'/assets/myexit-logo.svg'); ?>" alt="MyExit home — Know Your Worth. Own Your Future." width="248" height="110" loading="lazy">
    </a>
    <a href="/#resources">Explore the guides</a>
    <a href="/go/app" rel="noreferrer">Start my valuation</a>
    <a href="/privacy/">Preview privacy</a>
</div>
<?php echo myexit_store_buttons('footer'); ?>
<div class="footer-bottom"><span>© <?php echo esc_html(gmdate('Y')); ?> MyExit. All rights reserved.</span><span>Private DEV preview</span></div></div></footer>
<?php require __DIR__.'/planner.php'; wp_footer(); ?>
</body></html>
