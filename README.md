# Parsing DCSync output from various sources

## Parse mimikatz output
```PowerShell
python .\dcsyncparser\main.py -p m -if ".\dcsyncparser\tests\NoamLab_Dumps\mimikatz\mimikatz.txt" -of ".\dcsyncparser\tests\parsed.txt"
```

## Parse DSInternals output
```PowerShell
python .\dcsyncparser\main.py -p d -if ".\dcsyncparser\tests\NoamLab_Dumps\mimikatz\mimikatz.txt" -of ".\dcsyncparser\tests\parsed.txt"
```