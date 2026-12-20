cask "veasel-code" do
  version "0.156.0-next.0"
  sha256 "7a60d472bad295ed47c7dbdffb7de60d687504f04f4650da1f03e87418f1e138"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.156.0-next.0/veasel-macOS.tar.gz"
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
