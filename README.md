# pdfconvert

A small CLI tool for converting JPG, JPEG, and PNG images into a single PDF.

## Setup

Clone the repository and enter the project folder:

```bash
git clone https://github.com/nifizo/pdfconvert.git
cd pdfconverter
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode:

```bash
pip install -e .
```

After that, the `pdfconvert` command should be available in your shell.

## How it works

`pdfconvert` takes one or more image files or folders and combines all supported images into a single PDF.

Supported formats:
- `.jpg`
- `.jpeg`
- `.png`

If you do not provide an output path, the tool automatically generates one from the first input.

Examples:
- `photo.jpg` -> `photo.pdf`
- `./images` -> `images.pdf`

## Usage

Basic usage:

```bash
pdfconvert [FILES_OR_FOLDERS ...] [-o OUTPUT] [-r] [-s [SORT_MODE]]
```

### Examples

Convert multiple files into one PDF:

```bash
pdfconvert image1.jpg image2.png -o output.pdf
```
Convert all images in a folder:

```bash
pdfconvert ./images -o output.pdf
```
Search recursively in subfolders:

```bash
pdfconvert ./images -r -o output.pdf
```

Generate the output file name automatically:

```bash
pdfconvert image1.jpg image2.png
```

Use sorting by modification time:

```bash
pdfconvert ./images -s
```

Sort by filename:

```bash
pdfconvert ./images -s name
```

## Options

- `-o`, `--output`  
  Output PDF file or output directory.

- `-r`, `--recursive`  
  Search for images recursively in subfolders.

- `-s`, `--sort`  
  Sorting mode for images before conversion.

  Behavior:
  - no `-s` -> no sorting
  - `-s` -> sort by modification time
  - `-s name` -> sort by filename
  - `-s mtime` -> sort by modification time

## Notes

- If `--output` points to a directory, the PDF name is generated automatically.
- If `--output` is omitted, the output name is generated from the first input.
- The tool validates image files before conversion.

## License

MIT
