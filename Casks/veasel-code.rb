cask "veasel-code" do
  version "0.172.0-next.0"
  sha256 "9db64755ccdcc720a6e27b92483e8b39eff08a10bd2a5e12fc9b8c12804d0b0e"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.172.0-next.0/veasel-macOS.tar.gz"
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
