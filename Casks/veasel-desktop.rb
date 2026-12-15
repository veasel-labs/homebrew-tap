cask "veasel-desktop" do
  version "0.137.0-next.0"
  sha256 "7b65528618b9353309e1a6c066ab8fbd72db441ce38cd100224f41fcbbea5e68"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.137.0-next.0/veasel-desktop-0.137.0-next.0-mac-arm64.dmg"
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
