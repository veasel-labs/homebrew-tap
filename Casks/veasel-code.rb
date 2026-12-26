cask "veasel-code" do
  version "0.169.0-next.0"
  sha256 "d2936c6ea3d956dbb411d15e7664f79de5ca1ec1b2c7a8382e0907c56c022740"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.169.0-next.0/veasel-macOS.tar.gz"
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
