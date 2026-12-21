cask "veasel-code" do
  version "0.158.0-next.0"
  sha256 "a44532f29fca3ea5236da8dbb57f99fe8f5fa654bbb0b89e9cd82cd57b99e755"

  url "https://github.com/veasel-labs/veasel/releases/download/v0.158.0-next.0/veasel-macOS.tar.gz"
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
