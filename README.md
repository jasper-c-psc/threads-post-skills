# Threads Post

面向唔同客群嘅 Meta Threads 內容製作 skill。由產品資料、筆記、現有草稿或者媒體素材開始，幫 AI 設計發帖角度、寫正文、製作所需素材，再交付一套方便出帖嘅內容。

## 快速開始

1. 解壓下載包，將完整嘅 `threads-post` 資料夾加入你嘅 Agent Skills 目錄。保留 `SKILL.md`、`scripts/` 同 `references/` 嘅相對位置。
2. 喺支援 skill 呼叫嘅環境，用 `$threads-post` 開始。其他環境可以按該平台嘅方式載入 `SKILL.md`。
3. 畀 AI 產品資料、想接觸嘅客群同手上素材。你可以指定文字、圖文、影片、音樂或者投票，亦可以交畀 AI 按客群揀。

> $threads-post 我想推廣一個自由工作者用嘅開單工具。請分別為新手 freelancer、有固定客戶嘅設計師同小型工作室寫一個版本。用廣東話，每版交正文、字數、合適嘅媒體同一個成效指標。只能用我提供嘅產品功能。

## 點樣針對唔同客群

每篇帖集中服務一個主要客群。同一產品可以按使用場景、需要同購買階段換角度。你有客人常問嘅問題、現有 Threads 回覆或者 Insights，就一齊畀 AI。資料有限時，skill 會標明推斷出嚟嘅客群，方便你驗證。

| 客群 | 內容角度 | 可觀察嘅成效 |
| --- | --- | --- |
| 第一次自己開單嘅 freelancer | 一篇短帖，分享可直接改用嘅收款提醒 | 相關回覆同觀看 |
| 要跟進幾個項目嘅工作室 | 一組輪播圖，示範點樣睇每張單嘅狀態 | 詢問流程嘅回覆，或可追蹤嘅產品頁到訪 |
| 已有帳戶嘅客戶 | 一條有字幕嘅短片，示範已確認支援嘅功能 | 幫助頁到訪，或功能相關回覆 |

例子入面嘅功能同素材可按你嘅產品替換。總觀看反映觸及規模。想判斷有冇接觸到目標客群，可以再睇相關回覆、可用嘅受眾資料同可追蹤嘅行動。

## 支援格式同交付

| 格式 | 可以交付嘅內容 |
| --- | --- |
| 單帖、串帖、長文附件 | 可直接貼出嘅正文、回覆順序同字數 |
| 圖片、輪播 | 圖片或製作 brief、卡片次序、帖文同替代文字 |
| 短片 | 分鏡、旁白、字幕，並喺具備工具同素材時輸出影片 |
| 音樂、聲音 | 原創片段或音樂 brief。純音訊發帖支援未確認時，可配封面或波形做成影片 |
| 投票 | 問題同選項，按出帖介面確認可用設定 |

成片、圖片同音訊輸出視乎執行環境可用嘅工具。有素材未能生成時，skill 會交代邊部分係製作稿。要由 AI 代發帖，請明確提出，並使用支援所選格式嘅已授權 Threads 整合。

## 字數、拆帖同推薦

主帖同每段回覆各有 **500 字元**上限。長文附件係獨立欄位，上限 **10,000 字元**。內容能夠喺一帖講清楚就用單帖，拆開時按完整意思分段，編號同換行都計入本地預算。[Meta 帖文規格](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) · [Meta 長文附件](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/)

Threads 推薦會按讀者嘅興趣、過往互動同帖文主題等訊號個人化，回覆亦有機會獨立出現喺 feed。Skill 因此會讓開頭講明主題，令每段回覆都有具體新內容，有貼切嘅 Topic 或 Community 先建議加。比較內容時，盡量用相同觀察時段，按目標睇觀看、相關回覆或其他可用指標。[Meta 推薦機制](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)

可以用 Python 3 本地驗字數。腳本用 UTF-16 單位做保守估算，貼近上限時以 Threads 發帖框為準。

```sh
python3 scripts/check_length.py post.txt
python3 scripts/check_length.py --attachment attachment.txt
```

## 檔案同授權

- [SKILL.md](SKILL.md) 記錄 AI 嘅主要工作流程。
- [客群規劃](references/audiences.md) 包括分眾例子同成效量度。
- [媒體製作](references/media-production.md) 有圖文、影片、音樂同投票交付要求。
- [推薦機制](references/recommendations.md) 整理 Meta 公開嘅排序資訊。
- [設計筆記](references/design-notes.md) 記錄 GitHub 程式碼參考。

[MIT License](LICENSE) © 2026 Jasper Chang
