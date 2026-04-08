# OpenAI 自动注册工具

自动批量注册 OpenAI 账号，支持多代理轮换、多线程并发。

---

## 快速开始

### 1. 安装依赖

```bash
pip install curl_cffi
```

### 2. 配置 .env

复制 `.env.example` 为 `.env`，填写你的配置：

```env
EMAIL_MODE=luckmail
LUCKMAIL_API_KEY=你的API密钥
LUCKMAIL_AUTO_BUY=false
PROXY_FILE=proxies.txt
TOKEN_OUTPUT_DIR=./tokens
```

### 3. 配置代理

编辑 `proxies.txt`，每行一个代理（必须加 `http://` 前缀）：

```
http://user:pass@proxy1.com:2000
http://user:pass@proxy2.com:2000
http://user:pass@proxy3.com:2000
```

> **注意**: 代理必须是**非 CN/HK 地区**的 IP（推荐 JP、US、CA 等）。
>
> 如果你的代理没有 `http://` 前缀，运行目录下的 `fix_proxies.bat` 双击即可自动补上。

### 4. 运行

```powershell
# 注册 100 个，10 线程并发
python gpt.py --count 100 --threads 10 --sleep-min 2 --sleep-max 5

# 注册 100 个，20 线程并发（需要 20+ 代理）
python gpt.py --count 100 --threads 20 --sleep-min 1 --sleep-max 3

# 无限注册，直到手动停止
python gpt.py --threads 10 --sleep-min 2 --sleep-max 5
```

---

## 邮箱模式

通过 `.env` 中的 `EMAIL_MODE` 切换邮箱来源：

| 模式 | 值 | 说明 |
|------|-----|------|
| LuckMail 接码 | `luckmail` | 通过 API 自动下单获取邮箱，全自动 |
| 文件读取 | `file` | 从 `accounts.txt` 读取自有邮箱凭据 |
| Cloudflare Worker | `cf` | 使用自有域名随机生成邮箱 |

### LuckMail 接码模式

```env
EMAIL_MODE=luckmail
LUCKMAIL_API_KEY=你的API密钥
LUCKMAIL_AUTO_BUY=false
```

每次注册自动创建接码订单，平台分配邮箱并接收验证码。

### 文件读取模式（自带邮箱）

```env
EMAIL_MODE=file
ACCOUNTS_FILE=accounts.txt
PROXY_FILE=proxies.txt
```

`accounts.txt` 格式（每行一个）：
```
邮箱----密码----client_id----refresh_token
```

---

## 代理配置

### proxies.txt 格式

每行一个代理地址，空行和 `#` 开头的注释行会被忽略：

```
# 日本节点
http://user:pass@jp-proxy1.com:2000
http://user:pass@jp-proxy2.com:2000

# 美国节点
http://user:pass@us-proxy1.com:2000
```

### 代理更换方法

1. 直接编辑 `proxies.txt`，粘贴新代理（不需要加 `http://`）
2. 双击 `fix_proxies.bat`，自动补上 `http://` 前缀
3. 重新运行脚本即可

### 并发与代理数量建议

| 代理数 | 推荐线程数 | 说明 |
|--------|------------|------|
| 1 | 1-2 | 测试用 |
| 10 | 5-10 | 小批量 |
| 50 | 10-20 | 推荐配置 |
| 50+ | 20-50 | 激进模式 |

> 线程数不要超过代理数量，避免同一 IP 并发过多被风控。

---

## 命令行参数

```
python gpt.py [参数]
```

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--count` | 无限 | 批量注册数量 |
| `--threads` | 1 | 并发线程数 |
| `--once` | - | 只注册 1 个 |
| `--proxy` | 无 | 单个代理地址 |
| `--proxy-file` | 读 .env | 代理列表文件 |
| `--sleep-min` | 5 | 注册间隔最短秒数 |
| `--sleep-max` | 30 | 注册间隔最长秒数 |
| `--email-mode` | 读 .env | 邮箱模式 |
| `--check` | - | 检测已有 token，不足时补注册 |

### 常用命令

```powershell
# 快速注册 100 个
python gpt.py --count 100 --threads 10 --sleep-min 2 --sleep-max 5

# 用文件邮箱注册
python gpt.py --count 999 --threads 20 --sleep-min 1 --sleep-max 3

# 指定单代理注册 1 个
python gpt.py --proxy http://127.0.0.1:7890 --once
```

---

## 运行控制

| 操作 | 方法 |
|------|------|
| 优雅停止 | `Ctrl+C` 一次，等当前任务完成 |
| 强制停止 | `Ctrl+C` 连按 3 次 |
| 关闭窗口 | 直接杀掉进程 |

---

## 输出文件

| 文件 | 说明 |
|------|------|
| `tokens/token_xxx.json` | 注册成功的 Token（含 access_token / refresh_token） |
| `tokens/accounts.txt` | 所有成功账号汇总 `邮箱----密码` |

Token 默认保存在 `./tokens/` 目录下。

---

## 文件说明

| 文件 | 作用 |
|------|------|
| `gpt.py` | 主程序 |
| `.env` | 配置文件 |
| `proxies.txt` | 代理列表 |
| `accounts.txt` | 邮箱凭据（file 模式用） |
| `fix_proxies.bat` | 双击自动给代理加 `http://` 前缀 |
| `start.py` | 交互式启动器 |

---

## 注意事项

1. **代理必须为非 CN/HK 地区** — 推荐 JP、US、CA 节点
2. **线程数 ≤ 代理数** — 避免同 IP 并发被封
3. **sleep 间隔** — 推荐 `--sleep-min 1 --sleep-max 3` 或 `--sleep-min 2 --sleep-max 5`
4. **邮箱质量** — 被微软标记为 abuse 的邮箱会注册失败，属正常现象
