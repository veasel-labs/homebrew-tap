cask "veasel-code" do
  version "0.176.1-next.0"
  sha256 "9818057f634651122f837e0b1db6411c01f646c14891d60bbef86ea38ad3b5c9"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.176.1-next.0/veasel-macOS.tar.gz"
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
