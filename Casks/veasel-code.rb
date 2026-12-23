cask "veasel-code" do
  version "0.164.1-next.0"
  sha256 "879f6dffb63409f46ce6e784505c389ea6f50fda40e0ad90b3ae3ead3e28ae76"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.164.1-next.0/veasel-macOS.tar.gz"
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
