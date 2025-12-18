# WebP converter

A high-performance REST API built with FastAPI that converts almost any image format to WebP using Pillow. It features on-the-fly compression to reduce file size without sacrificing quality.

## Installation

Use the package manager to install every library

```bash
pip install -r requirements.txt
```

## Usage

```python
http://0.0.0.0:8000/convert_to_webp

#This needs -> list[UploadFile] = File(...)
```

## Contributing

Pull requests are welcome. For major changes, please open an issue first
to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

[Creative Commons BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en)