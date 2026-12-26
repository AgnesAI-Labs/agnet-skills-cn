# Swift versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Swift | 6.4.3 | 2026-11-20 | unconfirmed on 2026-12-12; Swift publishes no LTS line and endoflife.date returned 404 | https://github.com/swiftlang/swift/releases/tag/swift-6.4.3-RELEASE |
| Swiftly | 1.2.0 | 2026-09-22 | unconfirmed on 2026-12-12 | https://github.com/swiftlang/swiftly/releases/tag/1.2.0 |
| `swift-format` | 604.0.0 | 2026-09-16 | unconfirmed on 2026-12-12; bundled in the toolchain | https://github.com/swiftlang/swift-format/releases/tag/604.0.0 |
| SwiftLint | 0.65.1 | 2026-08-21 | unconfirmed on 2026-12-12 | https://github.com/realm/SwiftLint/releases/tag/0.65.1 |
| Swift Testing | 6.4.3 (bundled) | 2026-11-20 | unconfirmed on 2026-12-12 | https://github.com/swiftlang/swift-testing/releases/tag/swift-6.4.3-RELEASE |
| `swift-subprocess` | 1.0.3 | 2026-12-07 | unconfirmed on 2026-12-12 | https://github.com/swiftlang/swift-subprocess/releases/tag/1.0.3 |
| `swift-argument-parser` | 1.8.2 | 2026-06-04 | unconfirmed on 2026-12-12 | https://github.com/apple/swift-argument-parser/releases/tag/1.8.2 |
| `swift-log` | 1.18.0 (minimum Swift 6.2.3) | 2026-12-09 | unconfirmed on 2026-12-12 | https://github.com/apple/swift-log/releases/tag/1.18.0 |
| `swift-collections` | 1.7.7 | 2026-11-30 | unconfirmed on 2026-12-12 | https://github.com/apple/swift-collections/releases/tag/1.7.7 |

## Maintenance checks for picks

- On 2026-12-12 no single third-party QuickCheck library had broad stable adoption; the picks rely on Swift Testing's `@Test(arguments:)`. (unconfirmed on 2026-12-12)

## Sources

- https://www.swift.org/blog/swift-6.4-released/
- https://www.swift.org/blog/swift-6.3-released/
- https://www.swift.org/blog/swift-6.2-released/
- https://github.com/swiftlang/swift/releases/tag/swift-6.4.3-RELEASE
- https://github.com/swiftlang/swiftly/releases/tag/1.2.0
- https://github.com/swiftlang/swift-format/releases/tag/604.0.0
- https://raw.githubusercontent.com/swiftlang/swift-format/604.0.0/README.md
- https://github.com/realm/SwiftLint/releases/tag/0.65.1
- https://github.com/swiftlang/swift-testing/releases/tag/swift-6.4.3-RELEASE
- https://raw.githubusercontent.com/swiftlang/swift-testing/swift-6.4.3-RELEASE/Sources/Testing/Testing.docc/exit-testing.md
- https://github.com/swiftlang/swift-subprocess/releases/tag/1.0.3
- https://raw.githubusercontent.com/swiftlang/swift-subprocess/1.0.3/Sources/Subprocess/Documentation.docc/GettingStarted.md
- https://github.com/apple/swift-argument-parser/releases/tag/1.8.2
- https://github.com/apple/swift-log/releases/tag/1.18.0
- https://github.com/apple/swift-collections/releases/tag/1.7.7
- https://github.com/typelift/SwiftCheck
