# SoundCloud API

[English](#english) · [中文](#中文)

## English

This repo reads public SoundCloud data with Python or curl. You can search tracks and playlists by keyword and read a track's details and an artist's profile. You need one EveryInfra API key. You do not need a SoundCloud account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra SoundCloud API has 6 capabilities, all listed on the platform page: <https://everyinfra.com/en/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/soundcloud-api.git
cd soundcloud-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search lofi --out tracks.csv
python main.py track "<track url>" --out track.json
python main.py artist "<artist url>"
python main.py playlists lofi --out playlists.csv
```

- For `track`, pass a track link. For `artist`, pass a soundcloud.com/<artist> page (a track link also works; the artist part is used). The `url` and `artist_url` from a `search` result work.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"soundcloud","action":"search","params":{"keyword":"lofi"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `track`, `artist`, and `search_playlists` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `track` | $1.39 |
| `artist` | $1.39 |
| `search_playlists` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_pricing>
- Prices for the other 2 SoundCloud capabilities are on the platform page: <https://everyinfra.com/en/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `tags` | Array of tags. |
| `duration_sec` | Duration in **seconds** (note: other platforms use duration_ms in milliseconds). |
| `artist_name` | Artist name. |
| `artist_url` | Artist's profile page. |
| `artist_avatar_url` | Artist's avatar. |
| `artist_follower_count` | Artist's follower count. |
| `artist_verified` | Whether the artist is verified. |
| `play_count` | Play count. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `download_count` | Number of downloads. |
| `artwork_url` | Cover image. |
| `license` | Copyright license type (including Creative Commons licenses; check before making derivative works). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `genre` | Genre. |

All parameters and fields: <https://everyinfra.com/en/soundcloud-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_fields_search>

#### `track` (track)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `genre` | Genre. |
| `tags` | Array of tags. |
| `duration_sec` | Duration in **seconds** (note: other platforms use duration_ms in milliseconds). |
| `artist_name` | Artist name. |
| `artist_url` | Artist's profile page. |
| `artist_avatar_url` | Artist's avatar. |
| `artist_follower_count` | Artist's follower count. |
| `artist_verified` | Whether the artist is verified. |
| `play_count` | Play count. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `download_count` | Number of downloads. |
| `artwork_url` | Cover image. |
| `license` | Copyright license type (including Creative Commons licenses; check before making derivative works). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

In this test `text`, `genre`, and `tags` were empty. Not every record has a value for them.

All parameters and fields: <https://everyinfra.com/en/soundcloud-api/track?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_fields_track>

#### `artist` (artist details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `username` | Username (@handle). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `avatar_url` | Avatar image link. |
| `city` | City name in the platform's language, not normalized. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `track_count` | Number of tracks. |
| `playlist_count` | Number of playlists. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `is_pro` | Whether it is a paid Pro account. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

In this test `bio` and `city` were empty. Not every record has a value for them.

All parameters and fields: <https://everyinfra.com/en/soundcloud-api/artist?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_fields_artist>

#### `search_playlists` (playlist search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `genre` | Genre. |
| `track_count` | Number of tracks. |
| `duration_sec` | Duration in **seconds** (note: other platforms use duration_ms in milliseconds). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `repost_count` | Reposts (as distinct from quote posts). null means not disclosed. |
| `is_album` | Whether it is an album. |
| `artwork_url` | Cover image. |
| `artist_name` | Artist name. |
| `artist_url` | Artist's profile page. |
| `artist_verified` | Whether the artist is verified. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/soundcloud-api/search_playlists?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_fields_search_playlists>

### FAQ

**Do I need a SoundCloud account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_faq>

**Can I connect the SoundCloud API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_faq>.

**What legal points apply when I use SoundCloud data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which SoundCloud data can I get?**

The EveryInfra SoundCloud API has 6 capabilities:

- keyword search
- user search
- playlist search
- track
- artist details
- playlist

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search lofi --out tracks.csv` | 2026-11-29 19:16 | 20 | $0.001389 |
| `python main.py track "<track url>" --out track.json` | 2026-11-29 19:16 | 1 | $0.001389 |
| `python main.py artist "<artist url>"` | 2026-11-29 19:16 | 1 | $0.001389 |
| `python main.py playlists lofi --out playlists.csv` | 2026-11-29 19:17 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 SoundCloud 公开数据：按关键词搜曲目和歌单，读单曲详情和艺人资料。只需一把 EveryInfra API Key，不用 SoundCloud 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。SoundCloud 共 6 个能力：<https://everyinfra.com/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/soundcloud-api.git
cd soundcloud-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search lofi --out tracks.csv
python main.py track "<曲目链接>" --out track.json
python main.py artist "<艺人主页>"
python main.py playlists lofi --out playlists.csv
```

- `track` 传具体曲目链接；`artist` 传 soundcloud.com/<作者> 主页（给曲目链接也会截出作者）。两者都可用 `search` 结果里的 `url` 和 `artist_url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"soundcloud","action":"search","params":{"keyword":"lofi"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`track`、`artist`、`search_playlists` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 单曲详情 | `track` | $1.39 |
| 艺人或创作者资料 | `artist` | $1.39 |
| 播放列表搜索 | `search_playlists` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_pricing>
- SoundCloud 其他 2 个能力的单价见平台页 <https://everyinfra.com/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `tags` | 标签数组。 |
| `duration_sec` | 时长，**单位秒**（注意与别的平台 duration_ms 毫秒不同）。 |
| `artist_name` | 音乐人名称。 |
| `artist_url` | 音乐人主页。 |
| `artist_avatar_url` | 音乐人头像。 |
| `artist_follower_count` | 音乐人粉丝数。 |
| `artist_verified` | 音乐人是否认证。 |
| `play_count` | 播放量。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `download_count` | 下载数。 |
| `artwork_url` | 封面图。 |
| `license` | 版权许可类型（含 CC 协议，做二创前必看）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |
| `genre` | 流派。 |

完整参数和字段：<https://everyinfra.com/soundcloud-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_fields_search>

#### `track`（单曲详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `genre` | 流派。 |
| `tags` | 标签数组。 |
| `duration_sec` | 时长，**单位秒**（注意与别的平台 duration_ms 毫秒不同）。 |
| `artist_name` | 音乐人名称。 |
| `artist_url` | 音乐人主页。 |
| `artist_avatar_url` | 音乐人头像。 |
| `artist_follower_count` | 音乐人粉丝数。 |
| `artist_verified` | 音乐人是否认证。 |
| `play_count` | 播放量。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `download_count` | 下载数。 |
| `artwork_url` | 封面图。 |
| `license` | 版权许可类型（含 CC 协议，做二创前必看）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |

这次实测里 `text`、`genre`、`tags` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/soundcloud-api/track?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_fields_track>

#### `artist`（艺人或创作者资料）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `username` | 用户名（@handle）。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `avatar_url` | 头像图片链接。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `country` | 国家或地区。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `track_count` | 曲目数。 |
| `playlist_count` | 歌单数。 |
| `like_count` | 点赞数。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `is_pro` | 是否为 Pro 付费账号。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

这次实测里 `bio`、`city` 是空的，不是每条记录都有。

完整参数和字段：<https://everyinfra.com/soundcloud-api/artist?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_fields_artist>

#### `search_playlists`（播放列表搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `genre` | 流派。 |
| `track_count` | 曲目数。 |
| `duration_sec` | 时长，**单位秒**（注意与别的平台 duration_ms 毫秒不同）。 |
| `like_count` | 点赞数。 |
| `repost_count` | 转发数（区别于引用转发）。 |
| `is_album` | 是否为专辑。 |
| `artwork_url` | 封面图。 |
| `artist_name` | 音乐人名称。 |
| `artist_url` | 音乐人主页。 |
| `artist_verified` | 音乐人是否认证。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |

完整参数和字段：<https://everyinfra.com/soundcloud-api/search_playlists?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_fields_search_playlists>

### 常见问题

**调用时要不要提供 SoundCloud 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_faq>

**能把 SoundCloud 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_faq>。

**用 SoundCloud 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 SoundCloud 的哪些数据？**

SoundCloud 有 6 个能力：关键词搜索、用户搜索、播放列表搜索、单曲详情、艺人或创作者资料、播放列表。每个能力的参数和返回字段见平台页 <https://everyinfra.com/soundcloud-api?utm_source=github&utm_medium=example_repo&utm_campaign=soundcloud-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search lofi --out tracks.csv` | 2026-11-29 19:16 | 20 | $0.001389 |
| `python main.py track "<曲目链接>" --out track.json` | 2026-11-29 19:16 | 1 | $0.001389 |
| `python main.py artist "<艺人主页>"` | 2026-11-29 19:16 | 1 | $0.001389 |
| `python main.py playlists lofi --out playlists.csv` | 2026-11-29 19:17 | 20 | $0.001389 |

`track` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": 970578727,
  "title": "Sinh Ra Đã Là Thứ Đối Lập Nhau Freak D Lofi Ver  Emcee L Da LAB ft Badbie",
  "duration_sec": 240,
  "artist_follower_count": 3351,
  "play_count": 13344410,
  "like_count": 81025,
  "comment_count": 2448,
  "repost_count": 2003,
  "download_count": 0,
  "posted_at": "2021-01-22T14:19:24+00:00",
  "duration_seconds": 240
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
