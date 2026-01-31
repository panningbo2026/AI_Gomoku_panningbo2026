# research.md

## Decisions

- Decision: Target platform is 64-bit Windows (x86_64).
  - Rationale: Modern Windows systems are overwhelmingly 64-bit; focusing on x86_64 simplifies packaging and allows using current toolchains (PyInstaller, native libs) while meeting the user's requirement to run on x86 Windows machines.
  - Alternatives considered: 32-bit-only build (broader legacy compatibility) and producing both 32/64 builds (higher QA and CI cost). Rejected in favor of single x86_64 target to reduce scope.

- Decision: Provide two AI difficulty presets: Easy and Hard.
  - Rationale: Two levels balance simplicity and player choice; Easy uses a lightweight heuristic, Hard uses deeper search. Three or more levels add tuning and testing overhead.
  - Alternatives considered: Single difficulty (too limiting), three+ levels (better UX but higher implementation cost).

- Decision: Prototype/implementation language: Python 3.11 with tkinter for UI; packaging with PyInstaller to produce a single x86_64 executable.
  - Rationale: Fast to prototype, cross-platform development tools available on Windows, minimal dependencies (tkinter is included in standard library), and PyInstaller can produce a single-folder or single-file distributable that users can open and run.
  - Alternatives considered: C#/.NET (native Windows UX but larger implementation time), C++/Win32 (native performance but higher engineering cost), Electron (heavyweight). Chosen for speed-to-delivery.

## Risk & Mitigation

- Risk: Packaging Python as a single exe may produce large binaries and require testing on target machines.
  - Mitigation: Produce single-folder distribution if single-file creates issues; test on a representative x86_64 Windows VM.

- Risk: Third-party code licensing.
  - Mitigation: Use only permissively-licensed libraries (MIT/Apache-2.0) and vet any third-party source before inclusion.

## Outcome

This research resolves outstanding clarifications (target platform and AI difficulty) and selects a practical, low-effort tech stack for rapid prototyping and packaging to a runnable x86_64 Windows executable.
