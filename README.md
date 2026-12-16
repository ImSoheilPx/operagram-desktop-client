![OperaGram](media/readme/operagram-banner.png)

# OperaGram for Desktop

Desktop client for Windows and Linux. Choose between the official Telegram network and the OperaGram server at operagram.nightwolf.shop:2398. Adding or editing other servers is disabled.

Download builds from [GitHub Releases](https://github.com/ImSoheilPx/operagram-desktop-client/releases).

App links use `oprag://`; official Telegram links continue to use `tg://`.

## Build and release

Run the **Build and release** workflow from the Actions tab with version `v0.1.0`. GitHub Actions compiles the application and publishes the release only after the build succeeds.

Initialize submodules with `git submodule update --init --recursive`. Build on Linux with `bash scripts/build-linux.sh --docker --release --no-monitor`, or follow [Windows build instructions](docs/building-win.md). Set `OPERAGRAM_BUILD=0.1.0`. Published assets include the Windows executable, portable Linux executable and Debian package.

## License

See `LICENSE` and the retained source copyright notices.
