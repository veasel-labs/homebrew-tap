cask "veasel-code" do
  version "0.125.0-next.0"
  sha256 "19a00c51bcca321a4939bc0c7ec4a2cf3788fd16c0484e258524d15c7b7cc2b3"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.125.0-next.0/veasel-macOS.tar.gz"
  name "Veasel Code"
  desc "V-native AI coding agent with a local terminal interface"
  homepage "https://veasel.dev/"

  depends_on arch: :arm64

  binary "veasel"

  caveats <<~EOS
    Veasel Code starts or reuses its local backend when you run `veasel`.
    Use `/connect` in the home screen for guided provider/model setup.
    Press `n` to create a session; `s` opens advanced model settings.
  EOS
end
