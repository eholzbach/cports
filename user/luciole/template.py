pkgname = "luciole"
pkgver = "1.3.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "--buildtype=release",
    f"-Dbuild_revision=v{pkgver}",
    "-Dtests=disabled",
]
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "acl-devel",
    "boost-devel",
    "cairo-devel",
    "curl-devel",
    "fontconfig-devel",
    "freetype-devel",
    "gdk-pixbuf-devel",
    "glib-devel",
    "harfbuzz-devel",
    "libarchive-devel",
    "libpng-devel",
    "librsvg-devel",
    "libxkbcommon-devel",
    "libxml2-devel",
    "mesa-devel",
    "nlohmann-json",
    "pango-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
    "xz-devel",
]
depends = [
    "gsettings-desktop-schemas",
    "gvfs",
]
pkgdesc = "Native Wayland file manager"
license = "MIT"
url = "https://github.com/noctalia-dev/luciole"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "bf7ff42de103eeb4cf6a6a0dc26fef6b5a6dcbe9d4f2c7ac0fb3c5928e876abd"
