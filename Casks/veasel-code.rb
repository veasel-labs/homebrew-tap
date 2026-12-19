cask "veasel-code" do
  version "0.150.0-next.0"
  sha256 "316e3a5c67dcccbdd2ba377833f5ac979b5c12c867b6df57bd1c34d59f86faf9"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.150.0-next.0/veasel-macOS.tar.gz"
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
