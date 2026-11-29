cask "veasel-desktop" do
  version "0.118.1-next.0"
  sha256 "6ed5a895a474a2d1993050b785f82ad5b169d81d42fe21f25484af01740e1042"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.118.1-next.0/veasel-desktop-0.118.1-next.0-mac-arm64.dmg"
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
