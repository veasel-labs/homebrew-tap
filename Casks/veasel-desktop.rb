cask "veasel-desktop" do
  version "0.131.0-next.0"
  sha256 "bdcc12e78419fd7804f4666cc56560b42b1a31211588623aacbd316be79c0f77"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.131.0-next.0/veasel-desktop-0.131.0-next.0-mac-arm64.dmg"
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
