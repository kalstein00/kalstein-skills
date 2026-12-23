# Native desktop

1. Identify the executable, build mode, platform, profile and actual window by process and visible content. Use an isolated instance or fixture when required. Recheck focus and window identity after a modal, relaunch or window switch.
2. Use a project driver, accessibility automation or OS input such as Computer Use to operate real controls. Confirm support for the accepted gesture on the required build. For custom drawing, locate the rendered target and verify the effect of input there. A test context that simulates events can cover a smaller seam.
3. If a driver lacks capture, pair it with an authorized window screenshot tool on that same instance. Inspect the resulting pixels, including any relevant popup. State reports and accessibility trees supplement screenshots.
4. Keep debug-only probes separate from required release or installed verification. If the release disables the driver, use supported OS input and capture on that build. For responsiveness, measure visible progress and input response separately from worker completion.
