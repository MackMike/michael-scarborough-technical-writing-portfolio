# Apache OpenOffice Technical Editing

> 📁 **Portfolio sample.** [About this sample](openoffice-technical-editing-project.md): where it came from and the decisions behind it.

I was a volunteer technical editor for the Apache OpenOffice 4.1 user guides for **Calc, Math, Draw, and Impress**. The edited guides are published on the project wiki, and I'm credited by name in their acknowledgments.

The examples below come from those guides. Each one shows the original text, my revision, and the reason for the change. They're ordered by how much the edit changes for the reader, starting with structure.

## Example 1: Reordering a section so readers understand the code before they see it

**Type:** Structural edit · **Source:** Calc 4.1 Guide, Chapter 12, "Calc Macros"

**Original.** The section opened by telling readers they didn't need to understand it, then asked them to read the full macro with no guidance. The explanation came afterward:

> It's not necessary for users to be proficient in Basic, or in using it to create macros like those presented later in this chapter. But macros rely on Basic, and on some of the mechanisms it offers. Here is a macro made with the macro recorder. Don't worry about what it does.
>
> *[the full recorded macro, about 15 lines of Basic]*
>
> Notice first that it begins with `sub` and ends with `end sub`. From the table above, you can learn that the lines that start with `rem` are documentation and the lines that start with `dim` define the extent or type of a variable.

**Revised.** I reordered the section so it moves from purpose to parts to the whole:

1. Why macros depend on Basic.
2. What the key parts of the code do: `sub` and `end sub`, `rem` comments, `dim` declarations, and the `document` variable.
3. The full macro, which readers can now follow line by line.
4. The reassurance that readers don't need to be proficient in Basic, placed where it supports the explanation instead of undercutting it.

**Why.** "Don't worry about what it does" told readers to skip the very thing the section was teaching. Readers who understand `rem`, `dim`, and the `document` variable before they reach the code can read the macro instead of scanning past it. Opening with reassurance also signaled that the section was optional; moving it later kept readers engaged through the explanation.

## Example 2: Making a sentence say what the list actually contains

**Type:** Content edit · **Source:** Impress 4.1 Guide

**Original**

> The fields you can use in Impress are:

**Revised**

> The types of data you can use as fields in Impress are:

The list that follows was unchanged:

- Date (fixed)
- Date (variable): updates automatically when you reload the file
- Time (fixed)
- Time (variable): updates automatically when you reload the file
- Author: the first and last names in the Apache OpenOffice user data
- Page number (slide number)
- File name

**Why.** In Impress, a field is the placeholder you insert. The list describes what a field can contain. The original sentence blurred the two, so a reader looking for *how to insert a field* could think this list was the answer. The revision makes the introduction match the content, which is the cheapest way to prevent a misreading.

## Example 3: Tightening a paragraph without changing its meaning

**Type:** Copyedit · **Source:** Impress 4.1 Guide, "Adding and Formatting Text"

Deleted text is struck through; added text is underlined.

**Original, marked up**

> However, the pasted text <del>will probably not</del> <ins>may not</ins> match the formatting of the surrounding text<del>,</del> or that of the other slides in the presentation. While this may be <del>what you want on some occasions</del> <ins>acceptable in some situations</ins>, in most cases<ins>,</ins> you want to ensure the presentation style is consistent.

**Why**

- **"will probably not" → "may not":** Whether pasted text matches depends on its source formatting. "Will probably not" predicts an outcome the writer can't know; "may not" states the actual condition.
- **"what you want on some occasions" → "acceptable in some situations":** The original suggests readers might *want* mismatched formatting. The real point is that sometimes it's tolerable, and "acceptable" says that directly.
- **Comma removed before "or that of":** "Or that of the other slides" completes the same comparison, so it isn't a separate clause and shouldn't be set off.
- **Comma added after "in most cases":** An introductory phrase before the main clause gets a comma, which also makes the sentence easier to read aloud.

## Smaller fixes, repeated across the guides

Most of my edits were small and frequent. Individually they're minor; across a long guide, they decide whether a guide reads as one document or as many.

- **Product name.** "Apache Open Office" → "Apache OpenOffice", the project's official name. The misspelling appeared as early as the title page.
- **Terminology.** The same feature called by the same name throughout a guide, so readers don't wonder whether two names mean two features.
- **Grammar, spelling, sentence structure, and word choice.** Common in chapters written and revised by many volunteer authors, and the bulk of what I corrected.

## Compare for yourself

These are unedited chapters from before my review. Compare them with the published versions on the wiki.

- [Calc 4.1 Guide: Calc Macros (unedited, PDF)](../assets/pdfs/unedited-calc-macros-guide.pdf)
- [Draw 4.1 Guide: Drawing Shapes (unedited, PDF)](../assets/pdfs/unedited-draw-drawing-shapes-guide.pdf)
- [Impress 4.1 Guide: Adding Text (unedited, PDF)](../assets/pdfs/unedited-impress-add-text-guide.pdf)
- [Impress 4.1 Guide: Introduction (unedited, PDF)](../assets/pdfs/unedited-impress-introduction-guide.pdf)
- [Published Apache OpenOffice 4.1 user guides](https://wiki.openoffice.org/wiki/Documentation/AOO4_User_Guides/AOO4.1_User_Guide_Chapters)
