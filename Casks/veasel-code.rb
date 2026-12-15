cask "veasel-code" do
  version "0.134.2-next.0"
  sha256 "1267508c8a2130383029df3dadc9a4ac586d433b60989287febadd3baf5b2f5a"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.134.2-next.0/veasel-macOS.tar.gz"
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
