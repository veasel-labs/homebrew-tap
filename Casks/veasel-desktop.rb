cask "veasel-desktop" do
  version "0.151.0-next.0"
  sha256 "62ab2d8ad6b9b0d2fe0c558207b0c85efb8b0dfc97c97e77b249eb903463b71f"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.151.0-next.0/veasel-desktop-0.151.0-next.0-mac-arm64.dmg"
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
