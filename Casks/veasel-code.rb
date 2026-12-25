cask "veasel-code" do
  version "0.166.2-next.0"
  sha256 "8d91e71f6d7b02e7a77b1868abdec6edfccd1b410cfb3700c71cfde6793194d2"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.166.2-next.0/veasel-macOS.tar.gz"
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
