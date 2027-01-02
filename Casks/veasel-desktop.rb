cask "veasel-desktop" do
  version "0.177.1-next.0"
  sha256 "d6dd26aeb96802673ae316266ffed72f8ced6c0030d3a9322027be1685693e42"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.177.1-next.0/veasel-desktop-0.177.1-next.0-mac-arm64.dmg"
  name "Veasel Desktop"
  desc "Local-first coding workspace with Focus and World"
  homepage "https://veasel.dev/"

  depends_on arch: :arm64
  depends_on :macos

  app "Veasel-desktop.app"

  caveats <<~EOS
    The release manifest marks this installer unsigned.
    macOS may ask you to approve opening it.
    Veasel Desktop bundles its own local Veasel backend.
    Install veasel-code separately if you also want the CLI and terminal interface.
  EOS
end
