# Parsing DCSync output from various sources

## Consume as a module from another script
```python
 import dcsyncparser
 results = dcsyncparser.run(input_file=r'PATH\input_file.txt', output_file=r'PATH\output_parsed_file.txt', parser='m')
```


## Consume as a standalone script from CLI
```PowerShell
python .\dcsyncparser\main.py -p m -if "C:\Users\user\Desktop\DCSyncParser\dcsyncparser\tests\mimikatz\mimikatz.txt" -of "C:\Users\user\Desktop\DCSyncParser\dcsyncparser\tests\parsed.txt"
```


## Consume as a python module from CLI
```PowerShell
python -m dcsyncparser -p m -if "C:\Users\user\Desktop\DCSyncParser\dcsyncparser\tests\mimikatz\mimikatz.txt" -of "C:\Users\user\Desktop\DCSyncParser\dcsyncparser\tests\parsed.txt"
```

