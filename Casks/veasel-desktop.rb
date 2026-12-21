cask "veasel-desktop" do
  version "0.158.1-next.0"
  sha256 "426bc1724be81515ee41ee1a4e48ee5d53f19149d7d1843f5e63c248cc121b5d"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.158.1-next.0/veasel-desktop-0.158.1-next.0-mac-arm64.dmg"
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
