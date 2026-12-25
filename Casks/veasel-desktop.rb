cask "veasel-desktop" do
  version "0.166.2-next.0"
  sha256 "e20516220631d543db81da851cb196f76fcbe193504c9c6d200b75521960c78a"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.166.2-next.0/veasel-desktop-0.166.2-next.0-mac-arm64.dmg"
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
