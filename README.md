# Threads Post

Threads Post is an AI skill for creating Meta Threads content. It turns product information, notes, drafts, or media you already have into audience-specific post ideas and copy. It also produces supporting media when the available tools allow it.

### Quick start

Use Threads Post with Codex, Grok Build, Claude, DeepSeek, or any other AI assistant that can read or accept text instructions. Choose the setup that fits your tool.

1. **Tools with Agent Skills support** — Place the complete `threads-post` folder in the tool’s skills directory. Keep `SKILL.md`, `scripts/`, and `references/` in their relative locations. Invoke the skill using your platform’s syntax, such as `$threads-post` where supported.
2. **Tools with project file access** — Open this repository and ask the assistant to read [SKILL.md](SKILL.md) first and consult [references/](references) as needed.
3. **Chat-only tools** — Upload [SKILL.md](SKILL.md) or paste its contents into the chat. Include relevant reference files as needed and ask the assistant to follow the instructions.

Provide product information, your target audience, and any existing assets. Request any language, dialect, script, or writing style for your output. Specify text, images, video, music, or a poll, or let the AI choose a format for the audience.

> $threads-post I want to promote an invoicing tool for freelancers. Write one version each for new freelancers, designers with regular clients, and small studios. Write in Cantonese. For each version, include the post copy, character count, suitable media, and one success metric. Use only the product features I provide.

### How the skill designs a post

The skill reads the situation, audience, goal, available facts, and author’s voice before choosing an opening and format. A launch leads with what changed and who can use it. A tutorial gives the reader a usable step. A community question gives people a specific experience to respond with. A customer reply addresses the issue and states the next step the author can actually take.

You can also ask the skill to audit a draft, analyze an opening, adapt a newsletter or other long-form piece, or plan a week of posts. Share examples of your writing if you want the posts to match your voice.

When a brief leaves out a detail that changes the post, the skill asks a focused question. It can also draft around missing details when there’s enough information to be useful.

### Audience and measurement

Give each post one primary audience. Adjust the angle for different use cases, needs, and stages of the buying journey. Share customer questions, existing Threads replies, or Insights data when available. If evidence is limited, the skill labels inferred audiences so you can validate them.

| Audience | Content angle | Success metric |
| --- | --- | --- |
| Freelancers sending their first invoice | A short post with a payment reminder template they can adapt | Relevant replies and views |
| Studios tracking several projects | A carousel showing how to check the status of each invoice | Replies about the workflow or trackable product page visits |
| Existing customers | A short, captioned video demonstrating a confirmed feature | Help page visits or replies about the feature |

Adapt the example features and assets to your product. Total views show the scale of exposure. Relevant replies, available audience data, and trackable actions help you assess whether you reached the intended audience.

### Supported formats and deliverables

| Format | Deliverables |
| --- | --- |
| Single post, thread, or text attachment | Ready-to-paste copy, reply order, and character counts |
| Image or carousel | Images or a production brief, slide order, post copy, and alt text |
| Short video | Storyboard, voiceover, captions, and a finished video when the tools and assets are available |
| Music or audio | An original audio clip or a music brief. A cover image or waveform can turn audio into a video if support for audio-only posts is unconfirmed |
| Poll | A question and options, with available settings checked in the composer |

Media output depends on the tools available in your environment. If the skill cannot generate an asset, it identifies what it can supply as a production draft. To have the AI publish a post, request publication explicitly and use an authorized Threads integration that supports the chosen format.

### Character limits, threads, and recommendations

The main post and each reply can contain up to **500 characters**. A separate text attachment can contain up to **10,000 characters**. Use a single post when the idea fits. If you split it into a thread, give each reply a complete thought and include numbering and line breaks in the local character count. [Meta post specifications](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) · [Meta text attachments](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/)

Threads personalizes recommendations using signals such as reader interests, past interactions, and the post topic. Replies can also appear on their own in the feed. The skill introduces the topic up front, adds concrete information in each reply, and suggests a Topic or Community when relevant. Compare posts over the same time window when possible, using views, relevant replies, or other available metrics that match your goal. [Meta recommendations](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)

Use Python 3 to check character counts locally. The script uses UTF-16 code units for a conservative estimate. When close to the limit, check the count in the Threads composer.

```sh
python3 scripts/check_length.py post.txt
python3 scripts/check_length.py --attachment attachment.txt
```

### Files and license

- [SKILL.md](SKILL.md) describes the main workflow.
- [Post design](references/post-design.md) maps common Threads situations to openings, formats, and reader actions.
- [Audience planning](references/audiences.md) covers audience examples and measurement.
- [Media production](references/media-production.md) covers deliverables for images, video, music, and polls.
- [Recommendations](references/recommendations.md) summarizes Meta’s public ranking guidance.
- [Design notes](references/design-notes.md) records the GitHub code references.

[MIT License](LICENSE) © 2026 Jasper Chang
