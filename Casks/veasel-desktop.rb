cask "veasel-desktop" do
  version "0.155.0-next.0"
  sha256 "04410bd3fd1cbb75bc4556a69abfa81746e74145caf225638e8068fa68ad9fe1"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.155.0-next.0/veasel-desktop-0.155.0-next.0-mac-arm64.dmg"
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
