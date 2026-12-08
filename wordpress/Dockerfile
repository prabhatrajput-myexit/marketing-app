FROM wordpress:7.1.5-php8.3-apache@sha256:5514072bf6fadd563e98959724880fbc0afb99455a8644e878d373aabf7706d5
# A fixed internal port makes localhost exports work in local and cloud installs.
RUN sed -i 's/Listen 80/Listen 8087/' /etc/apache2/ports.conf \
 && sed -i 's/:80>/:8087>/' /etc/apache2/sites-available/000-default.conf
EXPOSE 8087
