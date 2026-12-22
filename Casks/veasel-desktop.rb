cask "veasel-desktop" do
  version "0.163.0-next.0"
  sha256 "6458c517f90181284c3a867e465ee02933a13170961dc35169d5440fc2e8f5f4"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.163.0-next.0/veasel-desktop-0.163.0-next.0-mac-arm64.dmg"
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
