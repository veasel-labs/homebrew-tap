cask "veasel-code" do
  version "0.164.2-next.0"
  sha256 "d48a299dbb542c64e41cb88dc4c86348dbaa752773b5e93a6402fc2c2e6bb065"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.164.2-next.0/veasel-macOS.tar.gz"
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
