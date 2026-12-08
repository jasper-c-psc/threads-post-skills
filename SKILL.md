---
name: threads-post
description: Use when drafting, rewriting, replying to, or reviewing Meta Threads posts, including launches, stories, tutorials, community questions, customer updates, polls, and media posts, or when checking character limits or turning a brief into a publishable Threads package.
---

# Threads post

Turn the user's notes, source text, or draft into ready-to-paste Meta Threads copy and requested media. Write in any language the user requests. Match their requested dialect, script, and register, and provide multiple language versions when requested. If the user does not specify an output language, use the language of their request. For Cantonese, default to natural written Cantonese in Traditional Chinese. Preserve names, figures, claims, links, and the author's degree of certainty.

## Understand the situation

Read the brief, draft, source material, and prior conversation for five things: what prompted the post, what the user wants to happen, who will read it and what they already know, what the author can substantiate, and any limits on voice, format, facts, or calls to action. Preserve the scope of the request. If the user wants exact copy or only a length check, skip the editorial workflow and go to the output check.

Separate supplied facts from inferences. If a safe default lets you draft, proceed and mention a material assumption briefly outside the copy. Ask one focused question if the missing answer changes the goal or audience, or if the requested post depends on an unconfirmed fact, promise, or link. If useful, provide a draft that omits the missing detail while awaiting confirmation. For a reply or quote post, use the original text or a user-supplied summary. Ask for it if the draft depends on what was said.

Give each post one primary audience and one primary outcome. If several audiences are requested, vary the reader problem, evidence, and next step for each. Use [audience planning](references/audiences.md) when audience segments or measurement need more work.

## Design the post

Use [post design](references/post-design.md) to match the situation to an opening, supporting detail, and optional next step. When the user delegates the angle, choose the strongest idea supported by what they shared. Give the reader a concrete reason to keep reading in the first line. Use a real detail, an observation, a useful contrast, or a clear answer. Let the objective determine whether to end with a takeaway, a focused question, a link, or no call to action.

When the user asks for options, vary the underlying angle and explain the difference briefly. Match the author’s voice from their instructions, draft, or examples. Use humor only where it fits the author and situation. Avoid formulaic hooks, manufactured urgency, invented experience or results, and questions included solely to collect replies.

Default to one post when it can carry the idea. Use other formats when they help the reader understand or participate. For image, carousel, video, audio, poll, or multi-format requests, follow [media production](references/media-production.md). Create the requested assets with available tools, then package them with the final copy. For publishing, check that the chosen Threads composer or integration supports the selected asset.

## Choose the post structure

| Format | When to use | Length |
| --- | --- | --- |
| Single post | One clear point fits comfortably | 500 characters maximum for the post body |
| Reply chain | The user asks to split, or distinct points need separate beats | 500 characters maximum per post, including any numbering |
| Text attachment | The user wants to preserve a continuous long piece and can use the Threads text attachment feature | 500 characters for the main post, up to 10,000 for the separate attachment |

The limits come from [Meta's Threads announcement](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) and [Meta's text attachment announcement](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/). When asked about a specific publishing integration, check its current attachment support separately.

For new drafts, aim for roughly 150–350 characters in a single post or 200–400 per chain entry when the material warrants it. These are flexible editing defaults. Never pad a short post to hit a range. When a user requests exact copy, keep edits within their authorization and surface any conflict with the limit.

## Draft and split

1. Put the main point or payoff in the opening line. Use short paragraphs and preserve concrete details. Add a question only if it genuinely invites a useful answer.
2. Keep a single post when one fits. For a chain, give the root enough context to stand alone. Map each later post to a distinct point and split at paragraph or sentence boundaries. Keep URLs, mentions, emoji sequences, and quotations intact. Move clauses or tighten optional wording if a unit is too long. If an indivisible item exceeds the limit, identify it and ask for an acceptable substitution.
3. Prefer the shortest chain that preserves the content. If numbering helps or is requested, use a consistent format such as `1/3`, including the prefix and its newline in the count. Finalize the total before checking every segment. If a split changes, update and recheck all numbers.
4. Preview root first, then replies in order. In a reply chain, each new entry replies to the preceding entry. Put each exact pasteable body in its own plain-text block. Put position labels and counts outside those blocks. For an attachment, label the post body and attachment separately.

## Edit for discovery and conversation

Apply these checks to new drafts and to rewrites that request reach or recommendation optimization. Keep exact-copy tasks within the requested editing scope.

- **Audience and topic.** Pick the most specific audience and subject supported by the brief. Name the subject and give the reader a concrete reason to care in the opening lines. If a relevant topic or community is available, suggest it outside the copy block as a composer setting. Omit this suggestion when none fits. Treat the tag as a discovery aid.
- **Original contribution.** Bring forward a supplied observation, firsthand detail, useful example, or defensible point of view. Keep the meaning faithful. If the brief supplies no personal experience, use a supported observation without inventing an anecdote.
- **Replies that can stand alone.** Write each chain entry so someone encountering it in their feed can identify the subject with just enough context. Each reply adds one example, takeaway, exception, or next step. For a reply to someone else's post, address their specific point and contribute new information. If inviting responses, ask one specific, answerable question where the answers would add value.
- **Format and links.** Choose the format that delivers the point best. Give enough information in the post to make sense without opening a link or attachment. Keep a source or action link where it helps the reader. Avoid generic engagement prompts, irrelevant trend tags, and artificial splits.

When the user asks for the rationale, timing, or a performance review, use [recommendation notes](references/recommendations.md). Only include a topic suggestion or experiment note when it helps the requested output.

## Check the exact output

With a terminal, pipe each final body to `python3 <skill-dir>/scripts/check_length.py` or pass the path to a UTF-8 plain-text file containing the exact body. Use `--attachment` for the attachment only. The checker counts UTF-16 units as a conservative local budget, including spaces, URLs, emoji, numbering and line breaks. Meta's published character limits do not specify a Unicode counting algorithm in the cited announcements. Treat local counts as estimates, and use the Threads composer as the final check for ambiguous or near-limit text.

Use the final pasteable text for verification, excluding any surrounding Markdown fences or outside labels. Keep intentional whitespace. When terminal access is unavailable, keep comfortable headroom and label counts as estimates. If a check exceeds the budget and edits are within scope, tighten or resplit and check the changed draft again. For exact-copy or count-only requests, report the overage and preserve the supplied body.

Lead with the requested deliverable. Include brief assumptions, rationale, or follow-up ideas when they help the user decide or act. Keep them outside the pasteable copy.

Deliver a draft unless the user explicitly requests publishing. For a publishing request, use an authorized Threads integration if one is available and supports the selected format.

Read [the design notes](references/design-notes.md) when reviewing why the workflow differs from Instagram publishing.
