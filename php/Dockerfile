FROM php:7.4-fpm

# 安装扩展
RUN docker-php-ext-install \
    mysqli \
    pdo_mysql \
    pdo \
    mbstring \
    gd \
    curl \
    zip \
    opcache

# 安装 Composer
RUN curl -sS https://getcomposer.org/installer | php -- --install-dir=/usr/local/bin --filename=composer

# 设置工作目录
WORKDIR /var/www

# 配置 PHP
COPY php.ini /usr/local/etc/php/conf.d/custom.ini