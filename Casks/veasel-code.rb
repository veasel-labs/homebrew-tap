cask "veasel-code" do
  version "0.137.0-next.0"
  sha256 "d09ad0d3692b2dd49d198243e1e8adcdb136f138cd085ecf4bf1f036ff68bdd1"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.137.0-next.0/veasel-macOS.tar.gz"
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
