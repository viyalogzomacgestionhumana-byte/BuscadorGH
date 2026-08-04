[app]
title = Buscador GH
package.name = buscadorgh
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

# Requerimientos sin anclaje estricto para que el servidor resuelva los conflictos
requirements = python3,kivy,kivymd,openpyxl,requests,python-dateutil

orientation = portrait
fullscreen = 0

# Permiso estricto de internet
android.permissions = INTERNET

android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# Aceptación automática de licencias obligatoria para GitHub Actions
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1