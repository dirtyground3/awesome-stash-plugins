# Contributing

To suggest a plugin or report one that's broken, open an issue with a link to its forum topic. You can also send a pull request.

## Add or change a plugin

1. Check that the plugin meets the [rules for being listed](README.md#how-plugins-are-chosen).
2. Edit [`data/plugins.toml`](data/plugins.toml). Don't edit the tables in `README.md` or anything in `docs/`, because the script overwrites them.

   ```toml
   [[plugin]]
   forum = "https://discourse.stashapp.cc/t/librarian/13453"
   name = "Librarian"
   section = "renaming"
   description = "Renames scene, gallery and image files from rules you set up inside Stash. No config files."
   repo = "https://github.com/Maista6969/plugins/tree/main/librarian"
   source = "https://maista6969.github.io/plugins/main/index.yml"
   plugin_id = "librarian"
   ```

3. Rebuild the README and the [web page](https://dirtyground3.github.io/awesome-stash-plugins/). You need Python 3.11 or later and the [GitHub CLI](https://cli.github.com), signed in.

   ```
   pip install pyyaml
   python scripts/build.py --refresh
   ```

The script fetches stars and last commit dates from GitHub. For plugins hosted elsewhere, it uses the release date in their source. It also lists any plugin whose source is down, that has left its source, or that's been tagged deprecated, broken or unmaintained on the forum.

GitHub also runs it every Monday to keep stars and dates current.

## Write a description

- Say what the plugin does in one or two short sentences.
- Mention anything people need to know first, such as a separate server, a paid plan or images sent to a hosted service.
- Leave out praise.
