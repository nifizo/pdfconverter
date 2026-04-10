#!/usr/bin/env python3
import argparse
import pathlib

from PIL import Image

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png"}

def generate_output_path(input_path: pathlib.Path, output_file: str | None) -> pathlib.Path:
    if output_file is None:
        if input_path.is_file():
            return input_path.with_suffix(".pdf")

        if input_path.is_dir():
            return input_path.parent / f"{input_path.name}.pdf"

        raise ValueError(f"Path {input_path} is neither file nor directory")

    output_path = pathlib.Path(output_file)

    auto_name = (
        input_path.with_suffix(".pdf").name
        if input_path.is_file()
        else f"{input_path.name}.pdf"
    )

    if output_path.exists() and output_path.is_dir():
        return output_path / auto_name
    if output_path.suffix.lower() == ".pdf":
        return output_path
    if output_file.endswith("/") or output_file.endswith("\\"):
        return output_path / auto_name
    if not output_path.exists():
        return output_path / auto_name

    raise ValueError("Output file must have .pdf extension")


def collect_image_files(inputs: list[str], recursive: bool = False) -> list[pathlib.Path]:
    result = []

    for input_path in inputs:
        path = pathlib.Path(input_path)

        if not path.exists():
            raise FileNotFoundError(f"Path {input_path} does not exist")

        if path.is_file():
            if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
                raise TypeError(f"File {input_path} has an unsupported file extension")
            result.append(path)

        elif path.is_dir():
            if recursive:
                folder_images = [
                    file_path
                    for file_path in sorted(path.rglob("*"))
                    if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
                ]
            else:
                folder_images = [
                    file_path
                    for file_path in sorted(path.iterdir())
                    if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
                ]

            if not folder_images:
                raise ValueError(f"Folder {input_path} does not contain supported images")

            result.extend(folder_images)

        else:
            raise ValueError(f"Path {input_path} is neither file nor directory")

    if not result:
        raise ValueError("There are no images to convert")
    result = list(dict.fromkeys(result))
    return result


def convert_files(files: list[str], output_path: pathlib.Path, sort_mode: str,  recursive: bool = False) -> str:
    image_paths = collect_image_files(files, recursive)
    images = []
    if sort_mode == "mtime":
        image_paths.sort(key=lambda path: path.stat().st_mtime)
    elif sort_mode == "name":
        image_paths.sort(key=lambda path: path.name.lower())
    for path in image_paths:
        try:
            with Image.open(path) as img:
                img.verify()
        except Exception as error:
            raise ValueError(f"Invalid image file: {path}") from error

        with Image.open(path) as img:
            rgb_img = img.convert("RGB")
            images.append(rgb_img)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    first_image = images[0]
    other_images = images[1:]

    first_image.save(
        output_path,
        format="PDF",
        save_all=True,
        append_images=other_images
    )

    return str(output_path)


def parse_args():
    parser = argparse.ArgumentParser(
        prog="pdfconvert",
        description="PDF Converter from .jpg, .jpeg, .png to PDF in terminal"
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="Input image files or folders"
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output PDF file or directory"
    )
    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Search for images recursively in subfolders"
    )
    parser.add_argument(
        "-s",
        "--sort",
        nargs="?",
        const="mtime",
        default="none",
        choices=["none", "name", "mtime"],
        help="Sort images before converting. No flag = none, -s = mtime, -s name = sort by name."
    )
    return parser.parse_args()


def main():
    args = parse_args()
    try:
        output_path = generate_output_path(pathlib.Path(args.files[0]), args.output)
        result = convert_files(args.files, output_path, args.sort, args.recursive)
        print(f"PDF created successfully: {result}")
    except Exception as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()