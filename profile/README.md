<br />

<p align="center">
  <a href="https://flynt-theme.github.io/flynt">
    <img src="https://flynt-theme.github.io/flynt/assets/flynt-logo.png" width="76" alt="Flynt" />
  </a>
</p>

<h1 align="center">Flynt</h1>

<p align="center">Warm tones. Zero visual noise.</p>

<p align="center">
  <a href="https://flynt-theme.github.io/flynt">Website</a>
  ·
  <a href="https://flynt-theme.github.io/flynt#palette">Palette</a>
  ·
  <a href="https://flynt-theme.github.io/flynt#philosophy">Philosophy</a>
  ·
  <a href="https://flynt-theme.github.io/flynt#style-guide">Style Guide</a>
  ·
  <a href="https://github.com/flynt-theme/strike">Strike CLI</a>
</p>

<br />

<table align="center" border="0" cellspacing="0" cellpadding="8"><tr>
  <td><a href="https://flynt-theme.github.io/flynt?theme=dark"><img src="https://raw.githubusercontent.com/flynt-theme/flynt/main/docs/assets/preview-dark.svg" width="380" alt="Flynt Dark" /></a></td>
  <td><a href="https://flynt-theme.github.io/flynt?theme=light"><img src="https://raw.githubusercontent.com/flynt-theme/flynt/main/docs/assets/preview-light.svg" width="380" alt="Flynt Light" /></a></td>
</tr></table>

<br />

### Official Ports

<!-- ports:start -->

| Category | Ports |
| :--- | :--- |
| **Editors** | [VS Code](https://github.com/flynt-theme/flynt-vscode) · [Neovim](https://github.com/flynt-theme/flynt.nvim) · [Zed](https://github.com/flynt-theme/flynt-zed) · [Helix](https://github.com/flynt-theme/flynt-helix) · [Sublime Text](https://github.com/flynt-theme/flynt-sublime) |
| **Terminals** | [Ghostty](https://github.com/flynt-theme/flynt-ghostty) · [Kitty](https://github.com/flynt-theme/flynt-kitty) · [WezTerm](https://github.com/flynt-theme/flynt-wezterm) · [Alacritty](https://github.com/flynt-theme/flynt-alacritty) · [iTerm2](https://github.com/flynt-theme/flynt-iterm2) · [Warp](https://github.com/flynt-theme/flynt-warp) · [Rex](https://github.com/flynt-theme/flynt-rex) |
| **CLI** | [tmux](https://github.com/flynt-theme/flynt-tmux) · [Zellij](https://github.com/flynt-theme/flynt-zellij) · [Yazi](https://github.com/flynt-theme/flynt-yazi) · [fish](https://github.com/flynt-theme/flynt-fish) |
| **Notes** | [Obsidian](https://github.com/flynt-theme/flynt-obsidian) |
| **Web** | [Tailwind CSS](https://github.com/flynt-theme/flynt-tailwind) |

<!-- ports:end -->

### Build a Port

Every port is generated from a single template using [Strike](https://github.com/flynt-theme/strike) and the canonical OKLCH [`palette.json`](https://flynt-theme.github.io/flynt/palette.json):

```sh
brew install flynt-theme/tap/strike
strike build theme.tmpl --out themes/
```

Open a PR or issue in [`flynt-theme/flynt`](https://github.com/flynt-theme/flynt) to add a new port to the org.
