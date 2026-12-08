# Threads Post

[繁體中文](#繁體中文) · [English](#english)

## 繁體中文

Threads Post 是一項用於製作 Meta Threads 內容的 AI 技能。它根據產品資料、筆記、草稿或媒體素材，為不同目標受眾構思切入角度、撰寫貼文，並在工具支援時製作配套素材。

### 快速開始

Threads Post 可搭配 Codex、Grok Build、Claude、DeepSeek，以及其他能讀取或接收文字指示的 AI 助理。請依工具提供的功能選擇以下方式。

1. **支援 Agent Skills 的工具**：將完整的 `threads-post` 資料夾放入工具指定的技能目錄，保留 `SKILL.md`、`scripts/` 和 `references/` 的相對位置。依平台的方式啟用技能，例如輸入 `$threads-post`。
2. **支援專案檔案的工具**：開啟此儲存庫，請 AI 先閱讀 [SKILL.md](SKILL.md)，並按需要參閱 [references/](references/)。
3. **純聊天介面**：上載 [SKILL.md](SKILL.md) 或貼上其正文，並按需提供相關參考文件。請 AI 依照這些指示處理你的需求。

提供產品資料、目標受眾和現有素材。你可以指定文字、圖文、影片、音樂或投票，也可以讓 AI 依受眾選擇。

> $threads-post 我想推廣一款供自由工作者使用的發票工具。請分別為剛入行的自由工作者、有固定客戶的設計師及小型工作室撰寫一個版本。請以廣東話撰寫，每個版本須提供正文、字元數、合適的媒體及一項成效指標。內容僅可使用我提供的產品功能。

### 受眾與成效

每篇貼文聚焦於一類主要受眾。同一產品可以按使用情境、需求和購買階段調整切入角度。你可以提供常見客戶問題、現有 Threads 回覆或 Insights 數據。資料有限時，技能會標明哪些受眾是推斷所得，以便你驗證。

| 受眾 | 內容角度 | 成效指標 |
| --- | --- | --- |
| 首次自行開立發票的自由工作者 | 在短貼文中分享可改用的付款提醒範本 | 相關回覆與瀏覽次數 |
| 同時跟進多個項目的工作室 | 以輪播圖片示範如何查看每張發票的狀態 | 詢問流程的回覆，或可追蹤的產品頁瀏覽 |
| 已有帳戶的客戶 | 以附字幕的短片示範已確認支援的功能 | 說明頁瀏覽，或與該功能相關的回覆 |

你可以按產品替換例子中的功能和素材。總瀏覽次數反映觸及規模。若要判斷是否觸及目標受眾，可同時參考相關回覆、可用的受眾資料和可追蹤的行動。

### 支援格式與交付內容

| 格式 | 交付內容 |
| --- | --- |
| 單篇貼文、串文、長文附件 | 可直接使用的正文、回覆順序和字元數 |
| 圖片、輪播 | 圖片或製作指引、圖片順序、貼文及替代文字 |
| 短片 | 分鏡、旁白、字幕，以及工具和素材齊備時輸出的影片 |
| 音樂、聲音 | 原創音訊片段或音樂製作指引。若未確認支援純音訊貼文，可加入封面或波形製成影片 |
| 投票 | 問題和選項，並依發文介面確認可用設定 |

媒體輸出取決於執行環境可用的工具。若無法生成部分素材，技能會標明哪些項目以製作稿交付。如需由 AI 代為發文，請明確提出，並使用已授權且支援所選格式的 Threads 整合工具。

### 字元上限、串文與推薦

主貼文和每則回覆各有 **500 字元**上限。長文附件採用獨立欄位，上限為 **10,000 字元**。能以一篇說清楚的內容可用單篇貼文。拆成串文時，請按完整意思分段，並將編號和換行納入本機字元預算。 [Meta 貼文規格](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) · [Meta 長文附件](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/)

Threads 會參考讀者的興趣、過往互動和貼文主題等訊號提供個人化推薦，回覆也可能獨立出現在動態消息中。技能會在開頭交代主題，讓每則回覆提供具體的新內容，並在相關時建議加入主題或社群。比較貼文成效時，盡量採用相同的觀察時段，並按目標選擇瀏覽次數、相關回覆或其他可用指標。 [Meta 推薦機制](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)

可使用 Python 3 在本機檢查字元數。指令碼以 UTF-16 碼元作保守估算，接近上限時以 Threads 發文介面為準。

```sh
python3 scripts/check_length.py post.txt
python3 scripts/check_length.py --attachment attachment.txt
```

### 檔案與授權

- [SKILL.md](SKILL.md) 記錄主要工作流程。
- [受眾規劃](references/audiences.md) 提供分眾範例和成效衡量方法。
- [媒體製作](references/media-production.md) 說明圖文、影片、音樂及投票的交付要求。
- [推薦機制](references/recommendations.md) 整理 Meta 公開的排序資訊。
- [設計筆記](references/design-notes.md) 記錄參考的 GitHub 程式碼。

[MIT 授權條款](LICENSE) © 2026 Jasper Chang

## English

Threads Post is an AI skill for creating Meta Threads content. It turns product information, notes, drafts, or media you already have into audience-specific post ideas and copy. It also produces supporting media when the available tools allow it.

### Quick start

Use Threads Post with Codex, Grok Build, Claude, DeepSeek, or any other AI assistant that can read or accept text instructions. Choose the setup that fits your tool.

1. **Tools with Agent Skills support** — Place the complete `threads-post` folder in the tool’s skills directory. Keep `SKILL.md`, `scripts/`, and `references/` in their relative locations. Invoke the skill using your platform’s syntax, such as `$threads-post` where supported.
2. **Tools with project file access** — Open this repository and ask the assistant to read [SKILL.md](SKILL.md) first and consult [references/](references/) as needed.
3. **Chat-only tools** — Upload [SKILL.md](SKILL.md) or paste its contents into the chat. Include relevant reference files as needed and ask the assistant to follow the instructions.

Provide product information, your target audience, and any existing assets. Specify text, images, video, music, or a poll, or let the AI choose a format for the audience.

> $threads-post I want to promote an invoicing tool for freelancers. Write one version each for new freelancers, designers with regular clients, and small studios. Write in Cantonese. For each version, include the post copy, character count, suitable media, and one success metric. Use only the product features I provide.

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
- [Audience planning](references/audiences.md) covers audience examples and measurement.
- [Media production](references/media-production.md) covers deliverables for images, video, music, and polls.
- [Recommendations](references/recommendations.md) summarizes Meta’s public ranking guidance.
- [Design notes](references/design-notes.md) records the GitHub code references.

[MIT License](LICENSE) © 2026 Jasper Chang
