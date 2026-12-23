# Interactive terminal

1. Run the actual command in an isolated interactive terminal or pseudo-terminal (PTY) with the required build, environment and dimensions. Identify the pane or session and record rows and columns.
2. Send user input through the terminal. Exercise focus, resize, mouse or alternate-screen transitions when relevant. Observe the resulting screen after redraw. Piped stdout, raw escape sequences and snapshots of an isolated widget cannot establish the interactive result.
3. For acceptance fully observable in terminal cells, retain and inspect the rendered screen grid with relevant cursor, styling and geometry intact. Check changed rows and surrounding context. Use a terminal window screenshot and inspect pixels whenever appearance depends on the emulator, glyphs, colors or clipping, the grid loses required detail, or the project requires images.
