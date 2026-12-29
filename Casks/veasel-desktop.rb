cask "veasel-desktop" do
  version "0.171.2-next.0"
  sha256 "30a0f7051ff6ec56ef349d116e631b927e39cedba7fcfa92369972bd2145d36e"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.171.2-next.0/veasel-desktop-0.171.2-next.0-mac-arm64.dmg"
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
