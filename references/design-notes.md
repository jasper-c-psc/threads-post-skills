# GitHub code review and design choices

GitHub stars are a snapshot from this review on 2026-12-08. The sample covers a high-star multi-platform scheduler and a popular Instagram-specific client.

| Project | Observed code | Decision for this skill |
| --- | --- | --- |
| Postiz, 43.3k stars | The Instagram provider separates its 2,200-character caption limit from media validation and requires media for the first post. | Keep the platform limit separate from editorial length targets. Threads drafts can begin with text alone. |
| Postiz, same repository | The Threads provider sets its own 500-character limit and passes `reply_to_id` on text replies. | Validate every entry independently and give users an ordered reply chain. |
| instagrapi, 7.2k stars | The Instagram `photo_upload` entry point takes a photo path and caption as distinct inputs. | Treat content and attachments as separate parts of the draft. A Threads long-text attachment gets its own budget. |

- [Postiz repository](https://github.com/gitroomhq/postiz-app)
- [Postiz Instagram provider](https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/instagram.provider.ts#L2297)
- [Postiz Threads provider](https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/threads.provider.ts)
- [instagrapi repository](https://github.com/subzeroid/instagrapi)
- [instagrapi photo upload implementation](https://github.com/subzeroid/instagrapi/blob/master/instagrapi/mixins/photo.py)

Meta documents 500 characters for the post body and up to 10,000 characters for a text attachment. Suggested draft lengths and semantic split rules are editorial defaults chosen for this skill. [Threads post limits](https://about.fb.com/news/2023/07/introducing-threads-new-app-text-sharing/) · [Text attachments](https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/)
