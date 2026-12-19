cask "veasel-code" do
  version "0.151.0-next.0"
  sha256 "8617fe03fbbec1aece49b54af96bbdd630fd4afd8783e7cf70f8ea069bd649cb"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.151.0-next.0/veasel-macOS.tar.gz"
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
