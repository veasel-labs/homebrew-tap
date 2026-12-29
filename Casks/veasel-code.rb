cask "veasel-code" do
  version "0.172.1-next.0"
  sha256 "edc8fd0530310c47462809fd99f741e78578f8dac3a7b6ed7191bbb1eaeff9cc"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.172.1-next.0/veasel-macOS.tar.gz"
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
