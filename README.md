# QRPUNK

**Turn a URL or any text into a QR code you can scan from your terminal.**

QRPUNK is a Python command-line app. It encodes the exact text you pass, including spaces, line breaks, Arabic, and emoji. All encoding happens locally. It works offline after installation.

```mermaid
flowchart LR
    A["URL or text"] --> B["Local QR encoder"] --> C["Terminal QR"] --> D["Phone camera"]
    style B fill:#201433,stroke:#ed69ec,color:#fff
    style C fill:#102a30,stroke:#32d9e6,color:#fff
```

## Install on Ubuntu

Download and extract the project ZIP. Then run these commands from the directory containing the extracted `qrpunk` folder.

```bash
sudo apt install pipx
pipx ensurepath
pipx install ./qrpunk
```

Open a new terminal after installation so it picks up the updated `PATH`. You can now run `qrpunk` from any directory. Installation requires Python 3.9 or newer and internet access to fetch the Python dependency.

## Generate a QR code

```bash
qrpunk 'https://example.com/?q=python&lang=en'
qrpunk 'Hello, Marrakech! مرحبا'
printf 'Line one\nLine two' | qrpunk
```

Quote the input to preserve spaces and shell characters such as `&`. For text that starts with a dash, use `qrpunk -- '-example'`. Piped input includes any final newline, so use `printf '%s' 'your text'` when you want the exact text without a newline.

Point your phone camera at the QR code. The cyan and magenta header sits above a high-contrast black-and-white code. Each terminal cell holds two rows of QR modules, so the code stays compact. If the whole QR code does not fit on screen, maximize the terminal or adjust its zoom.

`qrpunk --help` lists the options. `--plain` prints Unicode blocks without ANSI escape sequences, which works best with dark text on a light terminal background. Output redirected to a file uses this format automatically.

```bash
pipx uninstall qrpunk
```
