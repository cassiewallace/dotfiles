---
name: swiftui-preview-conventions
description: Apply Cassie’s preferences when creating or editing SwiftUI previews, including preview count, environment variants, and sheet presentation.
---

# SwiftUI preview conventions

- Prefer one preview per meaningful content or interaction state. Use Xcode’s preview settings for device, size, orientation, light/dark appearance, and Dynamic Type variations; avoid separate declarations that differ only in those settings unless explicitly requested.
- Preview sheets in their presentation context. Use a minimal host, such as `Color.clear`, and the project’s existing sheet modifier. Initialize the presentation binding to `true` or provide the initial item so the sheet opens immediately.
- Keep dismissal interactive. Set the presentation binding to `false` or clear the item from each action that dismisses the sheet. A launch button is unnecessary when the preview’s purpose is reviewing the presented sheet.
- Reuse the project’s preview container and fixture data. Additional previews should demonstrate distinct product states, such as loading or error.
- Opt interactive sheet previews out of default snapshots when the renderer captures the host view. With `FetchPreviewContainer`, use `snapshots: .disabled(reason: "Presents a sheet")`, as the Frisbee and Weekly Bonus error sheet previews do.
- Use representative data for the state the reviewer should see. For server-supplied copy, put the specified copy in a `#if DEBUG` fixture and feed it through the existing response mapping. Reuse suitable localized keys for runtime fallback. Preview copy belongs in the fixture.
- Reuse existing remote artwork URLs in previews. Do not download duplicate artwork, create preview asset folders, or add custom caches and URL rewriting solely to make previews work offline unless the user explicitly requests offline previews. Keep preview setup minimal and mention network dependence when relevant.
- Keep preview-only assets out of production resource bundles. A `#if DEBUG` guard around Swift code does not exclude files from a target’s processed resources.

- Follow the surrounding module’s preview placement convention. In FetchPay, keep previews at the bottom of the view file under `// MARK: Preview` and `#if DEBUG`, including small preview hosts and fixtures. Prefer this placement over a separate `+Previews.swift` file.
