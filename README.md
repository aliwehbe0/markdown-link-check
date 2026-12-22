# Markdown Link Check

A small Python command-line tool that finds missing files linked from Markdown documentation. It reports the source file, line number and missing target so you can fix links after moving or renaming files.

## Usage

Requires Python 3.9 or later and uses only the standard library.

```sh
python3 check_links.py .
python3 check_links.py docs/guide.md
```

The command returns 0 when all checked targets exist and 1 when it finds a missing target. Directory scans include subdirectories.

The checker supports common inline links and images with relative paths. It skips fenced code blocks, external URLs and root-relative links. It checks file and directory existence. Heading anchors, reference-style links and complex Markdown link syntax are outside its current scope.

## Contributing

Issues and pull requests are welcome. For a link syntax bug, include a small Markdown example and the expected result.

Licensed under the [MIT License](LICENSE).
