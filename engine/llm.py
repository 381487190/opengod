# -*- coding: utf-8 -*-
"""OpenGod 智商增强引擎 v12 — LLM 调用封装

模型无关（OpenAI 兼容 Chat Completions），默认走 agnes-ai.com 平台：
  - 优先 agnes-2.5-flash，失败自动回退 agnes-2.0-flash
  - API Key 从环境变量 AGNES_API_KEY 或 ~/.workbuddy/skills/.agnes_env 读取
纯标准库实现（urllib），无需安装任何依赖。
"""
import json
import os
import re
import ssl
import urllib.request

DEFAULT_BASE_URL = "https://apihub.agnes-ai.com/v1"
DEFAULT_MODELS = ["agnes-2.5-flash", "agnes-2.0-flash"]

# agnes-ai.com 为自有平台（自签名证书），本机可信端点场景放宽证书校验
SSL_CONTEXT = ssl._create_unverified_context()

_CONFIG_CACHE = None


def _load_config():
    """读取 engine/config.json 的 llm 配置（base_url / models / timeout）"""
    global _CONFIG_CACHE
    if _CONFIG_CACHE is not None:
        return _CONFIG_CACHE
    cfg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
    cfg = {}
    if os.path.exists(cfg_path):
        try:
            with open(cfg_path, encoding="utf-8") as f:
                cfg = json.load(f).get("llm", {})
        except Exception:
            cfg = {}
    _CONFIG_CACHE = cfg
    return cfg


def _effective_base_url(base_url):
    return base_url or _load_config().get("base_url") or DEFAULT_BASE_URL


def _effective_models(model):
    if model:
        return [model]
    return _load_config().get("models") or DEFAULT_MODELS


def _find_env_file():
    """定位 .agnes_env：向上找 skills 目录下的配置"""
    here = os.path.dirname(os.path.abspath(__file__))
    for _ in range(4):
        candidate = os.path.join(here, ".agnes_env")
        if os.path.exists(candidate):
            return candidate
        here = os.path.dirname(here)
    return None


def load_api_key():
    key = os.environ.get("AGNES_API_KEY")
    if key:
        return key.strip()
    env_file = _find_env_file()
    if env_file:
        with open(env_file, "r", encoding="utf-8") as f:
            m = re.search(r'AGNES_API_KEY="([^"]+)"', f.read())
            if m:
                return m.group(1).strip()
    return None


def generate(prompt, system=None, model=None, temperature=0.2, max_tokens=3000,
             base_url=None, timeout=None, _retried=False):
    """单次生成。失败时自动回退到候选模型列表中的下一个。"""
    key = load_api_key()
    if not key:
        raise RuntimeError("未找到 AGNES_API_KEY，请配置环境变量或 .agnes_env")

    cfg = _load_config()
    models = _effective_models(model)
    url = _effective_base_url(base_url).rstrip("/") + "/chat/completions"
    timeout = timeout or cfg.get("timeout") or 120
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": models[0],
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + key,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CONTEXT) as resp:
            raw = resp.read().decode("utf-8")
            try:
                body = json.loads(raw)
                return body["choices"][0]["message"]["content"].strip()
            except json.JSONDecodeError:
                # OmniRoute 网关可能返回 SSE 流式（data: {...} 逐行），提取 content
                content = ""
                for line in raw.splitlines():
                    line = line.strip()
                    if not line.startswith("data:"):
                        continue
                    payload = line[5:].strip()
                    if payload == "[DONE]":
                        break
                    try:
                        obj = json.loads(payload)
                        delta = obj.get("choices", [{}])[0].get("delta", {})
                        chunk = delta.get("content")
                        if chunk:
                            content += chunk
                    except Exception:
                        continue
                if content.strip():
                    return content.strip()
                raise RuntimeError("LLM 响应解析失败（非 JSON 非 SSE）: " + raw[:200])
    except Exception as e:
        if not _retried and len(models) > 1:
            return generate(prompt, system, models[1], temperature, max_tokens,
                            base_url, timeout, _retried=True)
        raise RuntimeError("LLM 调用失败: %s" % e)


if __name__ == "__main__":
    print(generate("用一句话介绍你自己"))
