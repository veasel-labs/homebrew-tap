cask "veasel-code" do
  version "0.149.0-next.0"
  sha256 "c6c4d2286a7486ce52d37baf72da56d7327bb15b37860f3d99510b01c944dc9b"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.149.0-next.0/veasel-macOS.tar.gz"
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
