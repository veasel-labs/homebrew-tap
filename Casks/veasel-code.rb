cask "veasel-code" do
  version "0.155.0-next.0"
  sha256 "db36583aa6b0b07b4a8324d9c5c98be5f9bf21f24b0b2c297ebfb202cae8af7b"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.155.0-next.0/veasel-macOS.tar.gz"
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
