cask "veasel-code" do
  version "0.170.0-next.0"
  sha256 "120fae162573ccc3ad812117cda77cd25374b956c7f88c0ae2f3d480927553c7"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.170.0-next.0/veasel-macOS.tar.gz"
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
