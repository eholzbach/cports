pkgname = "harper"
pkgver = "3.4.0"
pkgrel = 0
build_style = "cargo"
make_build_args = ["-p", "harper-cli", "-p", "harper-ls"]
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable", "pkgconf", "zstd-devel"]
makedepends = ["rust-std"]
pkgdesc = "Grammar checker cli and language server"
license = "Apache-2.0"
url = "https://github.com/Automattic/harper"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "6f2a3cf305ddeced71b560e2bf9611e03c4d8f3bed40b62e95124d3a95692fc5"
# generates completions with host binary
options = ["!cross"]


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"harper-cli.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "harper-cli"),
                "completion",
                shell,
                stdout=f,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "harper-cli"))
    self.install_bin(cargo.target_path(self, "harper-ls"))
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"harper-cli.{shell}", shell, "harper-cli")
