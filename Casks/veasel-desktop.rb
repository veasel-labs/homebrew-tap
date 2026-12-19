cask "veasel-desktop" do
  version "0.149.0-next.0"
  sha256 "c33f1677d6c8eefc666927fbfbb43994eae05dc0a01e1f0e6f2c99f9dfa7d268"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.149.0-next.0/veasel-desktop-0.149.0-next.0-mac-arm64.dmg"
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
