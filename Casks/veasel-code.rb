cask "veasel-code" do
  version "0.119.1-next.0"
  sha256 "13a638fb17aaab8701e0ae8b87ec89539f9381c5fb394fd1ede96503bb832c62"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.119.1-next.0/veasel-macOS.tar.gz"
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
