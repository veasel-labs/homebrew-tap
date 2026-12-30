cask "veasel-desktop" do
  version "0.176.1-next.0"
  sha256 "cc3393a140093f77bc5a13ed6ad93cb75567dff3985efde3bd8b6fb7c3cc9d26"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.176.1-next.0/veasel-desktop-0.176.1-next.0-mac-arm64.dmg"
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
