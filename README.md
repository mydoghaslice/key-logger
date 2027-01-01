# Python Key Logger

### Description:
This project works by using the library Pynput and tracking keyboard input to any application

### Disclaimer:
This project is a seriously borderline hacking. Please use this on any machine that YOU own, with information that YOU possess. I do not condone any forms of hacking and I am not liable for the damages caused by the use of this tool.

## Features: as of 1/1/2027
- Key logging: running the command without any flags produces output saved to the default file, "test.txt"
- On release: if the -r flag is used the file will also save when the key is released
- Output: if the default file "test.txt" is not preferred use the -o flag to specify the file for output

## Requirements: as of 1/1/2027
- Pynput, can be found in the requirements.txt file

## Usage:

```bash
$ python keylogger.py
$ python keylogger.py -r -o log.txt
```

## License:
See the license file in this repository labeled: LICENSE
