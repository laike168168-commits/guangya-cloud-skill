# 光鸭云盘 Skill

通过 AList API 无缝连接光鸭云盘。新 Agent 加载此 Skill 后即可查询、上传、下载、管理云盘文件。

## 快速开始

```bash
# 1. 配置环境变量
export ALIST_URL="http://localhost:5244"
export ALIST_USERNAME="admin"
export ALIST_PASSWORD="your_password"

# 2. 验证连接
python3 test_connection.py
```

## 依赖

- Python 3.8+
- `requests`
- AList 服务（默认 localhost:5244）

## 目录结构

```
├── SKILL.md          # Skill 定义（加载入口）
└── scripts/
    ├── test_connection.py  # 连通性测试
    └── common_utils.py     # Python 工具封装（参考实现）
```

## License

MIT
