![Threads Post editorial cover](assets/threads-cover.jpg)

# Threads Post

Turn a release note, customer question, or half-finished thought into a Meta Threads post that sounds like you. One portable AI skill helps you find stories, draft posts, manage conversations, and learn from the results. Draft in any language, dialect, or register your assistant supports. Drafting requires no API key.

[Install](#install) · [Explore the workflows](#ways-to-use-it) · [Try a brief](#from-brief-to-post)

## Install

### Codex, Claude Code, Cursor, and other supported agents

With Node.js and npm installed, run this in your project and choose your agent when prompted:

```sh
npx skills add jasper-c-psc/threads-post-skills
```

To select an agent directly, run the matching line:

```sh
# Codex
npx skills add jasper-c-psc/threads-post-skills --agent codex

# Claude Code
npx skills add jasper-c-psc/threads-post-skills --agent claude-code

# Cursor
npx skills add jasper-c-psc/threads-post-skills --agent cursor
```

The installer discovers the root [SKILL.md](SKILL.md). Start a session in the project and ask for a Threads post. [Skills CLI documentation](https://skills.sh/docs/cli)

### Grok Build and agents with project file access

Clone the project, then open the resulting folder in Grok Build or another coding agent:

```sh
git clone https://github.com/jasper-c-psc/threads-post-skills.git threads-post
cd threads-post
```

Paste this into the agent:

```text
Read SKILL.md in this project and use its references as needed. Help me turn my notes into a Threads post. Ask for the notes if I haven't provided them.
```

### ChatGPT, Claude, Grok chat, and DeepSeek

For a workspace with skill uploads, create a ZIP containing the instructions, references, and character checker. Run this in a fresh directory using Git and zip:

```sh
git clone --depth 1 https://github.com/jasper-c-psc/threads-post-skills.git threads-post
zip -r threads-post.zip threads-post/SKILL.md threads-post/references threads-post/scripts
```

In an eligible ChatGPT workspace, open **Plugins → Skills → Add → Upload from your computer**. In Claude, use the skill upload option when available. [ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

For an ordinary ChatGPT, Claude, Grok, or DeepSeek chat, attach the extracted `SKILL.md` and the reference files for your task, or paste their text. Then send:

```text
Follow the attached Threads Post instructions for this conversation. Write in my requested language. Use the facts I supply and give me a draft I can review.
```

## Ways to use it

| Workflow | Try asking |
| --- | --- |
| Post writer | “Turn these launch notes into a post for existing customers. Lead with what changes for them.” |
| Voice editor | “Here are two posts I wrote. Edit this draft to match their rhythm and keep my qualifiers.” |
| Opening analysis | “Explain why this opening catches my attention. Try the technique with my own example.” |
| Reply drafter | “Reply to this customer’s question. Use the confirmed workaround and leave out the unconfirmed release date.” |
| Repurposer | “Turn this newsletter into one useful Threads post in written Cantonese. Keep the attribution.” |
| Content planner | “I can post twice next week. Plan one tutorial and one question for independent designers.” |
| Profile reviewer | “Review my bio and pinned post together. What would a first-time visitor think I offer?” |
| Audience insights | “Compare these twelve posts. Which topics drew useful replies? Suggest one thing to test.” |

### When the brief goes beyond a single post

| What you have | What to ask for | What you get |
| --- | --- | --- |
| A notebook full of observations | “Find the strongest story for new designers.” | Ranked angles grounded in your notes |
| An experience you struggle to explain | “Interview me about the launch, one question at a time.” | A first-person draft in your voice |
| Repeated customer questions | “Turn these replies into a public FAQ.” | Grouped questions and a publishable answer |
| An upcoming launch | “Plan our announcement and follow-up for existing customers.” | Staged drafts tied to confirmed milestones |
| An event agenda | “Prepare a preview, live update template, and recap outline.” | An event coverage kit |
| A product decision | “Design a poll and show how to report the result.” | Poll copy and a follow-up outline |
| One message for two markets | “Adapt this for Hong Kong and UK readers.” | Localized versions with separate character checks |
| A carousel or video | “Make this understandable without seeing the cards or hearing the audio.” | Alt text, captions, or specific accessibility edits |
| A draft full of claims | “Check which claims our sources actually support.” | An evidence review and unresolved questions |
| A busy comment thread | “Which replies need a public answer, and which need a private follow-up?” | A prioritized response queue |
| A published mistake | “We gave the wrong date. Draft the correction.” | A clear correction and any reader action |
| Two plausible openings | “Help me test which opening attracts useful replies.” | Two variants and a measurement plan |

[Read the workflow instructions](references/editorial-tasks.md)

## From brief to post

![A notebook, edited slips of paper, and a finished post](assets/editorial-process.jpg)

**Brief** — “I design book covers. Clients send references but rarely say what they like. I now ask them to circle one detail. Write a tip for other designers.”

**Draft**

> Ask the client to circle one detail on each book cover they send you. A reference tells you which cover they like. The circle tells you whether they came for the lettering, the color, or the empty space.

The skill uses the author’s own detail to choose an opening. For a reply, it can lead with the question being answered. For a carousel, it can turn each reference into a visual example. It can prepare alt text, captions, storyboards, audio briefs, and polls when the brief calls for them. Finished media depends on the tools available to the assistant.

## Review and publish

Each post or reply has a 500-character budget. Long text attachments have a separate 10,000-character budget. Check the exact text locally with Python 3:

```sh
python3 scripts/check_length.py post.txt
python3 scripts/check_length.py --attachment attachment.txt
```

The checker estimates length in UTF-16 units. Confirm near-limit drafts in the composer. Publishing requires approval of the final version and an authorized integration. Otherwise the skill returns copy and assets in posting order.

## Inside the skill

[Editorial workflow](SKILL.md) · [Post design](references/post-design.md) · [Audience planning](references/audiences.md) · [Media production](references/media-production.md) · [Recommendation evidence](references/recommendations.md) · [Design notes](references/design-notes.md)

[MIT License](LICENSE) © 2026 Jasper Chang
