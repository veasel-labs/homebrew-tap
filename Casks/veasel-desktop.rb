cask "veasel-desktop" do
  version "0.125.0-next.0"
  sha256 "cc48253077f2939232d2fd11c0acd184f0221c40b26a66578fa10b190ad6b729"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.125.0-next.0/veasel-desktop-0.125.0-next.0-mac-arm64.dmg"
  name "Veasel Desktop"
  desc "Local-first coding workspace with Focus and World"
  homepage "https://veasel.dev/"

  depends_on arch: :arm64
  depends_on :macos

  app "Veasel.app"

  caveats <<~EOS
    The release manifest marks this installer unsigned.
    macOS may ask you to approve opening it.
    Veasel Desktop bundles its own local Veasel backend.
    Install veasel-code separately if you also want the CLI and terminal interface.
  EOS
end
