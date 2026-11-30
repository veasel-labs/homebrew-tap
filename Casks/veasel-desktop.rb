cask "veasel-desktop" do
  version "0.119.1-next.0"
  sha256 "71ecbc6b20e372812e54cefa4e57d0d9be75465087535a46f3fcc7ac320983f3"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.119.1-next.0/veasel-desktop-0.119.1-next.0-mac-arm64.dmg"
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
