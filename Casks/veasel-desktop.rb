cask "veasel-desktop" do
  version "0.140.0-next.0"
  sha256 "77bda8a598a30fab18cc0c61c5b83d861f1823eb0861e5e96535db937f8f2aac"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.140.0-next.0/veasel-desktop-0.140.0-next.0-mac-arm64.dmg"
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
