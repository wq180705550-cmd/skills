# 详情图生成：Flyelep（飞象）参数、文案结构与禁用词

## 1. 调用方式（两条路，选一条）

| 方式 | 用法 |
|---|---|
| **连接器 MCP（推荐）** | 用户连好 `flyelep` 连接器后直接调 `mcp__flyelep__query_points` / `mcp__flyelep__generate_poster` / `mcp__flyelep__query_task_result`；连接器 OAuth 授权，无需 secretKey。连接器**没有本地上传工具**，`fileUrlList` 只吃公网 http(s) 直链。 |
| HTTP API | `POST https://www.flyelep.cn/prod-api/poster-design/api/v1/poster/generateAsync`，Header 带 `secretKey`；Body 同 MCP。 |

本地图片要先变成公网直链：临时推到自己的 GitHub 仓库取 `raw.githubusercontent.com` 直链，用完删除（注意 MCP 的 delete_file 可能 403，用 REST API `DELETE /repos/{o}/{r}/contents/{path}`）。

## 2. 生成详情图套图的参数（本次实测成功）

```json
{
  "query": "≤1000 字提示词（见模板）",
  "generateType": 200,          // 200 = 详情图套图
  "posterType": 6,
  "platformType": "pdd",        // 国内平台（按连接器枚举填）
  "languageType": "中文简体",
  "detailPictureNumber": 10,
  "modelEdition": 9,
  "channel": "promotion",
  "needText": true,
  "aspectRatio": "1:1",
  "fileUrlList": ["<原图公网直链>"]
}
```

- 任务 ID 是 19 位长整数（如 `2138126954001776641`），MCP/JSON 里**按字符串传**，否则精度丢失。
- 计费参考：10 张详情图约扣 76 算力（下单预扣 80）；补生成 2 张的小任务扣 16。
- `queryTaskResult` 里 `taskStatus=1` 表示还在跑（可能排队几分钟），全出完再下载。
- 出图链接 24 小时过期，**立刻下载落盘**。

## 3. 十屏结构（写文案与 query 时逐屏对应）

| 屏 | 文件名 | 画面要点 |
|---|---|---|
| 1 | 01_主视觉 | 产品主图级大图：左 3/4 侧 45°、米白绒面革 + 生胶齿纹底、浅灰/米色纯背景、大标题 |
| 2 | 02_质感拼接 | 绒面革磨砂颗粒 + 合成革包边特写，标签「绒面革 · 合成革拼接」 |
| 3 | 03_生胶大底 | 鞋底齿纹清晰，讲防滑/耐磨/抓地；可配示意标注 |
| 4 | 04_鞋带绳头 | 扁鞋带 + 金属绳头 + 系带孔细节特写 |
| 5 | 05_品牌印记 | 鞋舌/鞋垫 OLER 标识特写 |
| 6 | 06_上脚穿搭 | 模特上脚、裤脚/袜子搭配、全身或半身
| 7 | 07_贴合包裹 | 鞋头/鞋腰包裹、内里柔软、走线工整 |
| 8 | 08_户外场景 | 城市步道/石板路/公园，强调多场景适用 |
| 9 | 09_城市通勤 | 地铁/通勤/日常搭配场景 |
| 10 | 10_产品信息 | 参数表：款号/鞋面/鞋底/鞋帮/闭合/配色/尺码/风格等

## 4. query 提示词模板（≤1000 字）

```
为【OLER 复古机能跑鞋】生成 10 张拼多多详情页图，按屏顺序：1 主视觉、2 质感拼接、3 生胶大底、4 鞋带绳头、5 品牌印记、6 上脚穿搭、7 贴合包裹、8 户外场景、9 城市通勤、10 产品信息。
商品事实：米白/奶油色，鞋面绒面革+合成革拼接，生胶橡胶外底带齿纹，低帮系带，鞋舌为棕色 OLER 字样，复古机能风。
风格：浅灰米色纯色背景，自然柔光，高级感，中文大标题+少量卖点短句，排版留白，字体现代无衬线。
严禁出现：任何其他品牌名与商标/英文技术名（如 SALOMON、Contagrip、Quicklace、SensiFit、GORE-TEX），不得出现法国户外世家等品牌故事，不得出现二维码、水印、绝对化用语；鞋型、配色、走线必须与原图一致。
```

- 每屏文字要短：主标题 ≤12 字，卖点 3~4 条。
- 生成后核对：鞋舌字样是否为 OLER（AI 容易糊字/自编英文副标）。

## 5. 选型与健壮性

- 主图/详情图只要 1 张出现排队过久（>10 分钟 `taskStatus=1`），另提一个「`detailPictureNumber=2`」的补生成任务，原任务成功则补图进 `备选/`。
- 十屏图保存为 PNG 原尺寸进 `详情图/`，再由 `scripts/make_assets.py` 压成 750 宽 JPG。
- 算力在下单前后各查一次 `query_points`，记录扣费。
