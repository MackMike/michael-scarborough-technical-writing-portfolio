# Migrate User Administrative Tool Documentation

**Type:** Administrator guide, interface text, and code comments · **Audience:** Desktop support technicians and macOS administrators · **Tools:** AppleScript, Markdown

**Origin:** My own AppleScript tool, used by the Desktop team at BlackRock. This sample is my edit of my own earlier work, with the original included for comparison.

[See the revised documentation and script](migrate-user-administrative-tool.md){ .md-button .md-button--primary } [View the original script](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/blob/main/docs/assets/pdfs/code/migrate-user-tool-original.applescript){ .md-button }

## Context

One of the fastest ways to move someone to a new Mac was to copy their entire home folder onto a freshly imaged machine. When a technician then created a user with the same name in System Settings, macOS detected the folder and offered to assign it to that user. The copied files could still carry the wrong ownership and permissions, though. This tool fixed those permissions.

## Constraints

The tool runs a recursive ownership change, with administrator privileges, on an entire home folder. A wrong name or a folder in the wrong place affects the wrong files. Technicians ran it in the middle of a migration, often with the user waiting, and for most of them the dialog boxes were the only documentation they ever saw.

## Decisions

I rewrote every prompt to say exactly what to enter and where to find it ("Enter the name exactly as it appears in /Users"). I replaced "LAST CHANCE! Bad things may happen…" with a confirmation that lists the three conditions to check, and "Something went wrong. Sorry." with a list of likely causes. While editing, I found and fixed two bugs: the group change ran only if the ownership change failed, and the success message appeared even after an error. I also added an administrator README covering prerequisites and limitations.

## Result

The sample shows editing at three levels for the same tool: the interface text, the code comments, and the administrator documentation, with the original and revised scripts side by side.
