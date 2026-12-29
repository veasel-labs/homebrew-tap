cask "veasel-desktop" do
  version "0.172.1-next.0"
  sha256 "4e8c79d8bb29a9cb81270482a433548707ef6f45fbee8617f0b9064322dff8d3"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.172.1-next.0/veasel-desktop-0.172.1-next.0-mac-arm64.dmg"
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
