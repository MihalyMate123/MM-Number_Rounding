Feature: Szám kerekítése

Scenario Outline: "<description>"
Given the number is "<szam>"
And the decimel is "<tizedes>"
When I round the number
Then the result should be "<answer>"

Examples:
|szam|tizedes|answer|description        |
|3.7   | 0   | 4    | Felfele kerekítés |
|3.2   | 0   | 3    | Lefele  kerekítés |
|3.46  | 1   | 3.5  | Felfele kerekítés |
|3.456 | 2   | 3.46 | Felfele kerekítés |
|3.5   | 1   | 3.5  | Felfele kerekítés |
|-3.7  | 0   | -4   | Lefele  kerekítés |
|-3.2  | 0   | -3   | Felfele kerekítés |




