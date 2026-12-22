cask "veasel-code" do
  version "0.163.0-next.0"
  sha256 "c82e5ec782f32a9b9d928c1d41152cce3d3b6302594ddcef7238026a097c52a9"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.163.0-next.0/veasel-macOS.tar.gz"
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
