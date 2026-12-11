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

Download and extract the project ZIP. Then run these commands from the directory containing the extracted `qrpunk-1.1.0` folder.

```bash
sudo apt install pipx
pipx ensurepath
pipx install ./qrpunk-1.1.0
```

Open a new terminal after installation so it picks up the updated `PATH`. You can now run `qrpunk` from any directory. Installation requires Python 3.9 or newer and internet access to fetch the Python dependency.

If you already installed QRPUNK, run `pipx install --force ./qrpunk-1.1.0` to replace the installed version.

Segno encodes the QR code and is the only runtime dependency. The terminal frame uses ANSI styling directly.

## Generate a QR code

```bash
qrpunk 'https://example.com/?q=python&lang=en'
qrpunk 'Hello, Marrakech! مرحبا'
printf 'Line one\nLine two' | qrpunk
```

Quote the input to preserve spaces and shell characters such as `&`. For text that starts with a dash, use `qrpunk -- '-example'`. Piped input includes any final newline, so use `printf '%s' 'your text'` when you want the exact text without a newline.

Point your phone camera at the QR code. A cyan frame and magenta scan status surround the black-and-white code. The footer displays how many UTF-8 bytes you encoded. Each terminal cell holds two rows of QR modules, so the code stays compact. In a narrow terminal, QRPUNK drops the frame first. If the QR code itself does not fit on screen, maximize the terminal or adjust its zoom.

`qrpunk --help` lists the options. `--plain` prints Unicode blocks without ANSI escape sequences, which works best with dark text on a light terminal background. Output redirected to a file uses this format automatically. `NO_COLOR=1` hides the decorative frame while preserving the black-and-white QR code.

```bash
pipx uninstall qrpunk
```
