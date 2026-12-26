# C# security hazards

Grounded on 2026-12-12.

Each row names the unsafe form, the safe form, and the detector. Supply chain scanning stays in `SKILL.md` (`NuGet Audit`); log interpolation stays in `SKILL.md` (CA1873).

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Unsafe deserialization | `BinaryFormatter.Deserialize`, and likewise `SoapFormatter`, `NetDataContractSerializer`, `LosFormatter`, `ObjectStateFormatter`, on any payload. Every serialized payload crosses a trust boundary. | `System.Text.Json`, `XmlSerializer`, or `DataContractSerializer`. | Search for the type names; on .NET 9 and later use throws at run time. |
| SQL injection | Concatenating input into `IDbCommand.CommandText`. | Parameterized commands or stored procedures; validate type and content before building the string. | CA2100, which is off by default on .NET 10 and .NET 11, so enable it or review `CommandText` assignments. |
| Regex denial of service | Building a pattern from user input, or matching unconstrained input with a backtracking-heavy pattern. | `Regex.Escape` for user literals, or a restricted syntax translated internally; bound untrusted matches with a time-out or `RegexOptions.NonBacktracking`. | Review `Regex` construction sites for user-controlled patterns. |
| Path traversal and reset | `Path.Combine(root, userInput)` where the user part is rooted or carries parent segments; a rooted later argument discards everything before it. | `Path.Join` or `Path.TryJoin` for user parts, then confirm the result stays under the intended root. A string comparison of paths is lexical and does not see symbolic links, so keep the root free of links and entries untrusted users can change. | Review `Combine` calls whose later arguments come from input. |
| Command injection | Building `ProcessStartInfo.Arguments` by string concatenation with untrusted parts. | Add each argument with `ProcessStartInfo.ArgumentList`, which escapes entries; set exactly one of `ArgumentList` and `Arguments`. Keep `UseShellExecute` false to allow stream redirection. | Review `Arguments =` assignments that interpolate variables. |
| XML external entities | Setting `DtdProcessing.Parse`, which enables DTD processing. | Leave the default `DtdProcessing.Prohibit`, which throws `XmlException` on a DOCTYPE; use `Parse` only for real validation with `ValidationType.DTD`. | Search for `DtdProcessing.Parse`. |
| Weak randomness | `new Random()` for tokens, keys, or anything security sensitive. | `RandomNumberGenerator` static members such as `GetBytes`, `Fill`, `GetInt32`, or `GetHexString`, which produce cryptographically strong values. | Review `Random` uses that feed secrets or tokens. |
| Weak or broken cryptography | `TripleDES`, `SHA1`, `RIPEMD160`, `MD5`, `DES`, or `RC2` to protect data. | `Aes` for encryption and a SHA-2 hash such as `SHA256`, `SHA384`, or `SHA512`. | CA5350 and CA5351, which are both off by default on .NET 10 and .NET 11. |

Even with `ArgumentList`, the `ProcessStartInfo` docs mark launching a process from untrusted data a security risk, so prefer fixed executable names and validate each argument before adding it.

## Sources

- `BinaryFormatter` never safe, .NET 9 throw, safe alternatives: <https://learn.microsoft.com/en-us/dotnet/standard/serialization/binaryformatter-security-guide>
- CA2100 cause, fix, default state: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2100>
- Regex untrusted patterns, `Regex.Escape`, time-out and `NonBacktracking`: <https://learn.microsoft.com/en-us/dotnet/standard/base-types/best-practices-regex>
- `Path.Combine` rooted-argument reset, `Join` and `TryJoin` alternative: <https://learn.microsoft.com/en-us/dotnet/api/system.io.path.combine?view=net-11.0>
- `ArgumentList` escaping and exclusivity, trusted-data warning: <https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.argumentlist?view=net-11.0>
- `UseShellExecute` default and redirection rule: <https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.useshellexecute?view=net-11.0>
- `DtdProcessing` default `Prohibit`: <https://learn.microsoft.com/en-us/dotnet/api/system.xml.xmlreadersettings.dtdprocessing?view=net-11.0>
- Weak algorithms and the stronger fix: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca5350>
- Broken algorithms and the stronger fix: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca5351>
- `RandomNumberGenerator` static members and strength: <https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.randomnumbergenerator?view=net-11.0>
