# Security and Privacy

## Supported version

Security and privacy fixes are applied to the latest released version.

## Reporting

Please report vulnerabilities privately through GitHub's security-advisory feature once the repository is published. Do not include confidential manuscripts or local build logs in a public issue.

## Important limitations

- Audit output can expose absolute paths, usernames, and local directory layouts.
- `\input`, `\include`, graphics, and bibliography references may point outside the manuscript directory.
- `--compile` invokes the local `latexmk` executable. Compiling untrusted TeX or repository-controlled build configuration can expose local files or execute unsafe toolchain behavior.
- Continuous integration intentionally tests compilation logic through synthetic inputs and does not compile user-supplied manuscripts.

Review manuscripts and logs before sharing them publicly. Run the tools only on files you trust or inside an appropriately isolated environment.
