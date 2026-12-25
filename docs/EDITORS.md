# Editor setup

Any editor works, and the course doesn't need any of this setup: it checks your files whenever you save.
Nothing is opened for you unless you press `e`.

For VS Code, Zed and Sublime Text, see Blood's
[editor support](https://github.com/anomalyco/blood/tree/v0.0.23/editors#readme).

## Neovim

Start `nvim` in the `learn-blood` folder. With `blood lsp` set up, diagnostics appear while you type
(tested with Neovim 0.12, started from that folder). The setup below is from Blood's
[Neovim page](https://github.com/anomalyco/blood/tree/v0.0.23/editors/nvim), which also covers older
Neovim versions and installing without a plugin manager.

Filetype detection and indentation, with `lazy.nvim`:

```lua
{
  "anomalyco/blood",
  rtp = "editors/nvim",
}
```

The language server, in `init.lua` (needs `blood` on your `PATH`):

```lua
vim.lsp.config("blood", {
  cmd = { "blood", "lsp" },
  filetypes = { "blood" },
  root_dir = function(bufnr, on_dir)
    local name = vim.api.nvim_buf_get_name(bufnr)
    local root = vim.fs.root(name, "workspace.blood")
      or vim.fs.root(name, "package.blood")
      or vim.fs.root(name, ".git")
    if root then
      on_dir(root)
    end
  end,
})
vim.lsp.enable("blood")
```

Highlighting needs `nvim-treesitter` (`main` branch, Neovim 0.12+). Register the parser:

```lua
vim.api.nvim_create_autocmd("User", {
  pattern = "TSUpdate",
  callback = function()
    require("nvim-treesitter.parsers").blood = {
      install_info = { url = "https://github.com/anomalyco/tree-sitter-blood" },
    }
  end,
})
```

Run `:TSInstall blood`, then turn it on:

```lua
vim.api.nvim_create_autocmd("FileType", {
  pattern = "blood",
  callback = function()
    vim.treesitter.start()
    vim.wo[0][0].foldmethod = "expr"
    vim.wo[0][0].foldexpr = "v:lua.vim.treesitter.foldexpr()"
    vim.wo[0][0].foldlevel = 99 -- open until you close them
  end,
})
```

Each exercise is its own package, so Neovim starts one language server for every exercise you open,
about 120 MB each. Now and then, restart Neovim or run `:lsp stop blood`, which stops all of them
(Neovim 0.12). Run `:edit` in an exercise to start its server again.

## The `e` key

`e` runs the first of these that is set: `--edit-cmd`, `$VISUAL`, `$EDITOR`.

```sh
./learn-blood --edit-cmd nvim
```

A terminal editor takes over the screen until you quit it. Editors with their own window, such as VS
Code or Zed, open beside the runner.
