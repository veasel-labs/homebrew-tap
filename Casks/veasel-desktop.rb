cask "veasel-desktop" do
  version "0.177.0-next.0"
  sha256 "ddbc1855fd4e2a8a2d89817d61be50563affc2e14818088529ea24b4a894ef14"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.177.0-next.0/veasel-desktop-0.177.0-next.0-mac-arm64.dmg"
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
