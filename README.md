<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/logo-dark.svg">
  <img src="images/logo-light.svg" alt="mindprint" width="420">
</picture>

**Build a wordlist from what you know about a person.**

[![license: MIT](https://img.shields.io/badge/license-MIT-111827)](LICENSE)
![Python 3.13+](https://img.shields.io/badge/python-3.13%2B-111827?logo=python)

[Install](#install) · [Usage](#usage) · [Options](#options) · [License](#license)

</div>

Answer a few questions (name, age, pets, hobbies, favorite colors, keywords)
and mindprint mixes the answers into a password list for authorized password
audits.

![mindprint collecting details and generating a password list](images/demo.gif?v=2)

It shows how guessable passwords built from personal details are. If a
password could come out of this tool, it's a weak password.

> For authorized security testing and education only. Don't use it against
> accounts you don't own or have permission to test.

## Install

Requires Python 3.13+.

```bash
git clone https://github.com/dincertekin/mindprint.git
cd mindprint
pip install -r requirements.txt     # or: poetry install
```

## Usage

```bash
python mindprint.py                          # 100 passwords, 6 to 12 characters
python mindprint.py --min 8 --max 16 -l 5000 # 5,000 passwords, 8 to 16 characters
```

mindprint asks for the details one by one (lists are comma separated), echoes
them back as a profile, then writes the passwords to `passwords.lst` in the
current folder, ready for tools like Hashcat, John the Ripper or Hydra.

## Options

| Option | Default | What it does |
|---|---|---|
| `-a`, `--min` | 6 | Minimum password length |
| `-z`, `--max` | 12 | Maximum password length |
| `-l`, `--limit` | 100 | How many passwords to generate |

Inspired by [CUPP](https://github.com/Mebus/cupp).

## License

[MIT](LICENSE)
