cask "veasel-code" do
  version "0.177.1-next.0"
  sha256 "a073c53769cedcd83223a2d2858c9c00b217cd84996919a0b7fbb71f8ac8bcd2"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.177.1-next.0/veasel-macOS.tar.gz"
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
