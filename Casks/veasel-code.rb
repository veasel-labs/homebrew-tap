cask "veasel-code" do
  version "0.121.0-next.0"
  sha256 "e5ef4166137527c461fa3da5cc5ee34f6861d26e609714f9a19205f402b53bde"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.121.0-next.0/veasel-macOS.tar.gz"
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
