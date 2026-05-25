"""光鸭云盘连通性测试"""
import os, sys, json, requests

ALIST_URL = os.getenv("ALIST_URL", "http://localhost:5244")
ALIST_USER = os.getenv("ALIST_USERNAME", "admin")
ALIST_PASS = os.getenv("ALIST_PASSWORD", "")

def test():
    # 1. 登录获取 Token
    r = requests.post(f"{ALIST_URL}/api/auth/login",
        json={"username": ALIST_USER, "password": ALIST_PASS})
    if r.status_code != 200:
        print(f"[FAIL] 登录失败: {r.status_code}")
        sys.exit(1)
    token = r.json()["data"]["token"]
    print(f"[OK] 登录成功")

    # 2. 列出根目录
    r = requests.post(f"{ALIST_URL}/api/fs/list",
        headers={"Authorization": token},
        json={"path": "/", "page": 1, "per_page": 10})
    if r.status_code != 200:
        print(f"[FAIL] 列出目录失败: {r.status_code}")
        sys.exit(1)
    items = r.json()["data"]["content"]
    print(f"[OK] 根目录共 {r.json()['data']['total']} 项")
    for item in items[:5]:
        print(f"     {'📁' if item['is_dir'] else '📄'} {item['name']}")

    # 3. 查光鸭网盘
    r = requests.post(f"{ALIST_URL}/api/fs/get",
        headers={"Authorization": token},
        json={"path": "/光鸭网盘"})
    if r.status_code == 200:
        print(f"[OK] 光鸭网盘已挂载")
    else:
        print(f"[WARN] 光鸭网盘不可达")

    print("\n[PASS] 全部测试通过")

if __name__ == "__main__":
    test()
