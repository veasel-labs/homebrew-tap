cask "veasel-code" do
  version "0.177.0-next.0"
  sha256 "8f1964d4e8e73b46bf978b1fef31d9f017f3a664ddc9d0677d7852b470a0366b"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.177.0-next.0/veasel-macOS.tar.gz"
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
