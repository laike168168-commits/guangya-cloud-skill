---
name: guangya-cloud
description: 无缝连接光鸭云盘。AList 代理层封装，支持文件查询、上传、下载、管理。新 Agent 一键接入。
---

# 光鸭云盘连接 Skill

通过 AList API 连接光鸭云盘，提供文件操作能力。新 Agent 加载此 Skill 后可直接与云盘交互。

## 前置条件

AList 服务运行中（默认 `http://localhost:5244`），通过环境变量配置：

```bash
export ALIST_URL="http://localhost:5244"
export ALIST_USERNAME="admin"
export ALIST_PASSWORD="your_password"
```

## 核心 API 操作

### 1. 获取 Token

```bash
TOKEN=$(curl -s "$ALIST_URL/api/auth/login" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"$ALIST_USERNAME\",\"password\":\"$ALIST_PASSWORD\"}" | \
  python3 -c "import sys,json; print(json.load(sys.stdin)['data']['token'])")
```

### 2. 列出目录

```bash
curl -s "$ALIST_URL/api/fs/list" \
  -H "Authorization: $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"path":"/光鸭网盘/图片/","page":1,"per_page":50,"refresh":false}'
```

### 3. 获取文件信息

```bash
curl -s "$ALIST_URL/api/fs/get" \
  -H "Authorization: $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"path":"/光鸭网盘/图片/集图/some_file.jpg"}'
```

### 4. 上传文件

```bash
# 先获取上传链接并上传
curl -s -X PUT "$ALIST_URL/api/fs/put" \
  -H "Authorization: $TOKEN" \
  -H "File-Path: $(python3 -c 'import urllib.parse; print(urllib.parse.quote("/光鸭网盘/目标目录/filename.jpg"))')" \
  -H "Content-Type: application/octet-stream" \
  --data-binary @local_file.jpg
```

### 5. 创建目录

```bash
curl -s "$ALIST_URL/api/fs/mkdir" \
  -H "Authorization: $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"path":"/光鸭网盘/新目录"}'
```

### 6. 删除文件

```bash
curl -s "$ALIST_URL/api/fs/remove" \
  -H "Authorization: $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"names":["filename.jpg"],"dir":"/光鸭网盘/目标目录"}'
```

## 常用路径

| 路径 | 用途 |
|---|---|
| `/光鸭网盘/图片/集图` | 已归档的图片 |
| `/光鸭网盘/图片/待筛选` | 待筛选的图片池 |
| `/光鸭网盘/ai-memory` | AI 记忆文件 |
| `/光鸭网盘/集图` | 旧版集图路径 |

## Python 工具函数 (common_utils.py)

已有现成的 Python 封装，位于 `/root/M/Work/common_utils.py`：

```python
from common_utils import alist_upload, alist_list, get_alist_token, ALIST_URL

# 上传文件
alist_upload("/本地路径/file.jpg", "/光鸭网盘/目标目录")

# 列出目录
files = alist_list("/光鸭网盘/图片/集图")

# 获取 Token
token = get_alist_token()

# 判断重复上传
from common_utils import is_duplicate_in_集图
if not is_duplicate_in_集图(file_md5):
    alist_upload(path)
```

## 典型工作流

### 新 Agent 接入

1. 确认 `ALIST_URL`/`ALIST_USERNAME`/`ALIST_PASSWORD` 环境变量已配置
2. 调用 Token 获取接口验证连通性
3. 使用 `fs/list` 浏览云盘内容
4. 按需上传/下载/管理文件

### 图片存档

```bash
# 检查是否已存在（防重复）
python3 -c "
from common_utils import is_duplicate_in_集图, file_md5
md5 = file_md5('image.jpg')
if not is_duplicate_in_集图(md5):
    from common_utils import alist_upload
    alist_upload('image.jpg', '/光鸭网盘/图片/集图')
else:
    print('已存在，跳过')
"
```
