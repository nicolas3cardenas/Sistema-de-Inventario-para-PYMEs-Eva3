-- Script 2: Crear el usuario de aplicación que usará Django para conectarse a la base de datos
-- (reemplaza 'mi_contraseña' por una contraseña propia; debe coincidir con DB_PASSWORD del archivo .env)

CREATE USER IF NOT EXISTS 'stockpyme_user'@'localhost' IDENTIFIED BY 'mi_contraseña';
