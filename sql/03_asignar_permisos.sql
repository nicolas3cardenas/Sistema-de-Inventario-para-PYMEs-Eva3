-- Script 3: Otorgar al usuario de aplicación los permisos sobre la base de datos del proyecto

GRANT ALL PRIVILEGES ON stockpyme_db.* TO 'stockpyme_user'@'localhost';
FLUSH PRIVILEGES;
