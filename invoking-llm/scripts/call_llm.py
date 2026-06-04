#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
call_llm.py - 通用大模型调用脚本

支持三种 API 风格：
  - openai   : OpenAI 兼容接口（默认，绝大多数供应商支持）
  - gemini   : Google Gemini 原生接口
  - claude   : Anthropic Claude 原生接口

用法：
  python call_llm.py [选项]

最简调用（使用默认供应商 apiyi，需先配置 API Key）：
  python call_llm.py --prompt "你好"

指定模型：
  python call_llm.py --model claude-3-5-sonnet-20241022 --prompt "你好"

直接指定 base-url 和 api-key（无需配置文件，适合临时使用）：
  python call_llm.py --base-url https://vip.apiyi.com/v1 --api-key sk-xxx --model gpt-4o --prompt "你好"

完整参数说明见 SKILL.md。
"""

import sys
import os
import json
import argparse
import base64
import urllib.request
import urllib.error

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
CONFIG_DIR = os.path.join(SKILL_DIR, ".config")

DEFAULT_PROVIDER = "apiyi"
DEFAULT_MODEL_TEXT = "claude-sonnet-4-5"
DEFAULT_MODEL_IMAGE_GEN = "gpt-image-1"

PROVIDER_REGISTRY = {
    "apiyi": {
        "base_url": "https://vip.apiyi.com/v1",
        "style": "openai",
    },
    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "style": "openai",
    },
    "openai": {
        "base_url": "https://api.openai.com/v1",
        "style": "openai",
    },
    "deepseek": {
        "base_url": "https://api.deepseek.com/v1",
        "style": "openai",
    },
    "qwen": {
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "style": "openai",
    },
    "zhipu": {
        "base_url": "https://open.bigmodel.cn/api/paas/v4",
        "style": "openai",
    },
    "moonshot": {
        "base_url": "https://api.moonshot.cn/v1",
        "style": "openai",
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "style": "openai",
    },
    "siliconflow": {
        "base_url": "https://api.siliconflow.cn/v1",
        "style": "openai",
    },
    "volcengine": {
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
        "style": "openai",
    },
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta",
        "style": "gemini",
    },
    "anthropic": {
        "base_url": "https://api.anthropic.com/v1",
        "style": "claude",
    },
}


def load_api_key(provider, api_key_arg=None):
    if api_key_arg:
        return api_key_arg

    key_file = os.path.join(CONFIG_DIR, f"{provider}_api_key.txt")
    if os.path.exists(key_file):
        with open(key_file, "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key:
                return key

    env_var = f"{provider.upper()}_API_KEY"
    env_val = os.environ.get(env_var, "")
    if env_val:
        return env_val

    print(f"错误：未找到供应商 '{provider}' 的 API Key。", file=sys.stderr)
    print(f"", file=sys.stderr)
    print(f"请选择以下任意一种方式配置：", file=sys.stderr)
    print(f"  方式一（推荐）：创建文件 {key_file}", file=sys.stderr)
    print(f"                  文件内容只需一行，填入你的 API Key 即可", file=sys.stderr)
    print(f"  方式二：设置环境变量 {env_var}", file=sys.stderr)
    print(f"  方式三：在命令行加上参数 --api-key 你的Key", file=sys.stderr)
    print(f"", file=sys.stderr)
    print(f"如果你还没有 API Key，可以：", file=sys.stderr)
    print(f"  - 使用 API 易（推荐中转，支持所有主流模型）：https://vip.apiyi.com", file=sys.stderr)
    print(f"    如果你是 C 哥 AI 成长圈圈友，可在视频课中获取 API 易的专属 API Key", file=sys.stderr)
    print(f"  - 或直接去各模型官方申请 Key（注意：官方接口在中国大陆可能无法直连）", file=sys.stderr)
    sys.exit(1)


def encode_image(image_path):
    if image_path.startswith("http://") or image_path.startswith("https://"):
        return None, image_path
    if not os.path.exists(image_path):
        print(f"错误：图片文件不存在：{image_path}", file=sys.stderr)
        sys.exit(1)
    ext = os.path.splitext(image_path)[1].lower()
    mime_map = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".gif": "image/gif",
        ".webp": "image/webp",
    }
    mime = mime_map.get(ext, "image/jpeg")
    with open(image_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    return mime, data


def http_post(url, headers, payload, timeout):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        print(f"错误：HTTP {e.code} - {e.reason}", file=sys.stderr)
        print(f"响应内容：{err_body}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"错误：网络请求失败 - {e.reason}", file=sys.stderr)
        print(f"提示：如果你在中国大陆直连官方接口，可能需要代理或改用中转供应商（如 apiyi）", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"错误：请求异常 - {e}", file=sys.stderr)
        sys.exit(1)


def build_openai_image_part(image_path):
    mime, data = encode_image(image_path)
    if mime is None:
        return {"type": "image_url", "image_url": {"url": data}}
    return {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{data}"}}


def call_openai_style(base_url, api_key, model, system, prompt, images, max_tokens, temperature, timeout):
    url = base_url.rstrip("/") + "/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    user_content = []
    if images:
        for img in images:
            user_content.append(build_openai_image_part(img))
    user_content.append({"type": "text", "text": prompt})

    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": user_content if images else prompt})

    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
    }
    result = http_post(url, headers, payload, timeout)
    text_out = result["choices"][0]["message"]["content"]
    return text_out, None


def build_gemini_image_part(image_path):
    mime, data = encode_image(image_path)
    if mime is None:
        return {"fileData": {"mimeType": "image/jpeg", "fileUri": data}}
    return {"inlineData": {"mimeType": mime, "data": data}}


def call_gemini_style(base_url, api_key, model, system, prompt, images, max_tokens, temperature, timeout):
    url = f"{base_url.rstrip('/')}/models/{model}:generateContent?key={api_key}"
    headers = {"Content-Type": "application/json"}

    parts = []
    if images:
        for img in images:
            parts.append(build_gemini_image_part(img))
    parts.append({"text": prompt})

    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "maxOutputTokens": max_tokens,
            "temperature": temperature,
        },
    }
    if system:
        payload["systemInstruction"] = {"parts": [{"text": system}]}

    result = http_post(url, headers, payload, timeout)
    candidate = result["candidates"][0]["content"]["parts"]
    text_out = None
    image_out = None
    for part in candidate:
        if "text" in part:
            text_out = part["text"]
        elif "inlineData" in part:
            image_out = part["inlineData"]["data"]
    return text_out, image_out


def call_claude_style(base_url, api_key, model, system, prompt, images, max_tokens, temperature, timeout):
    url = base_url.rstrip("/") + "/messages"
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    }
    user_content = []
    if images:
        for img in images:
            mime, data = encode_image(img)
            if mime is None:
                user_content.append({
                    "type": "image",
                    "source": {"type": "url", "url": data},
                })
            else:
                user_content.append({
                    "type": "image",
                    "source": {"type": "base64", "media_type": mime, "data": data},
                })
    user_content.append({"type": "text", "text": prompt})

    payload = {
        "model": model,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "messages": [{"role": "user", "content": user_content}],
    }
    if system:
        payload["system"] = system

    result = http_post(url, headers, payload, timeout)
    text_out = None
    image_out = None
    for block in result.get("content", []):
        if block.get("type") == "text":
            text_out = block["text"]
        elif block.get("type") == "image":
            image_out = block.get("source", {}).get("data")
    return text_out, image_out


def main():
    parser = argparse.ArgumentParser(
        description="通用大模型调用脚本，支持 OpenAI / Gemini / Claude 风格接口",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--provider", default=DEFAULT_PROVIDER,
                        help=f"供应商名称（用于查找 base-url 和 api-key），默认 {DEFAULT_PROVIDER}。"
                             f"也可直接用 --base-url 和 --api-key 跳过供应商配置")
    parser.add_argument("--model", default=None,
                        help=f"模型 ID，不指定则默认使用 {DEFAULT_MODEL_TEXT}（文本任务）。"
                             f"推荐模型列表见 SKILL.md")
    parser.add_argument("--style", default=None, choices=["openai", "gemini", "claude"],
                        help="API 风格，默认跟随供应商（apiyi/openrouter 等中转用 openai 风格）")
    parser.add_argument("--base-url", default=None,
                        help="直接指定 Base URL，指定后 --provider 仅用于查找 api-key")
    parser.add_argument("--api-key", default=None,
                        help="直接传入 API Key，优先级最高")
    parser.add_argument("--system", default=None, help="系统提示词")
    parser.add_argument("--prompt", default=None, help="用户提示词")
    parser.add_argument("--prompt-file", default=None, help="从文件读取用户提示词（与 --prompt 二选一）")
    parser.add_argument("--image", action="append", default=[], metavar="PATH_OR_URL",
                        help="图片路径或 URL（可多次使用，支持多图）")
    parser.add_argument("--output-file", default=None, help="将文字回复写入文件（默认打印到 stdout）")
    parser.add_argument("--image-out", default=None, help="将返回的图片（base64）保存到指定路径")
    parser.add_argument("--max-tokens", type=int, default=4096, help="最大输出 token 数，默认 4096")
    parser.add_argument("--temperature", type=float, default=0.7, help="温度，默认 0.7")
    parser.add_argument("--timeout", type=int, default=120, help="请求超时秒数，默认 120")

    args = parser.parse_args()

    if args.prompt and args.prompt_file:
        print("错误：--prompt 和 --prompt-file 不能同时使用", file=sys.stderr)
        sys.exit(1)
    if not args.prompt and not args.prompt_file:
        print("错误：必须提供 --prompt 或 --prompt-file", file=sys.stderr)
        sys.exit(1)

    if args.prompt_file:
        if not os.path.exists(args.prompt_file):
            print(f"错误：提示词文件不存在：{args.prompt_file}", file=sys.stderr)
            sys.exit(1)
        with open(args.prompt_file, "r", encoding="utf-8") as f:
            prompt = f.read()
    else:
        prompt = args.prompt

    provider = args.provider.lower()
    pdef = PROVIDER_REGISTRY.get(provider, {})

    base_url = args.base_url or pdef.get("base_url")
    if not base_url:
        print(f"错误：未知供应商 '{provider}'，且未指定 --base-url", file=sys.stderr)
        print(f"请通过 --base-url 直接指定接口地址，或在 SKILL.md 中查看已支持的供应商列表", file=sys.stderr)
        sys.exit(1)

    model = args.model or DEFAULT_MODEL_TEXT
    style = args.style or pdef.get("style", "openai")
    api_key = load_api_key(provider, args.api_key)

    print(f"[invoking-llm] 供应商: {provider} | 模型: {model} | 风格: {style}", file=sys.stderr)

    if style == "openai":
        text_out, image_out = call_openai_style(
            base_url, api_key, model, args.system, prompt,
            args.image, args.max_tokens, args.temperature, args.timeout
        )
    elif style == "gemini":
        text_out, image_out = call_gemini_style(
            base_url, api_key, model, args.system, prompt,
            args.image, args.max_tokens, args.temperature, args.timeout
        )
    elif style == "claude":
        text_out, image_out = call_claude_style(
            base_url, api_key, model, args.system, prompt,
            args.image, args.max_tokens, args.temperature, args.timeout
        )
    else:
        print(f"错误：不支持的 API 风格 '{style}'", file=sys.stderr)
        sys.exit(1)

    if text_out is not None:
        if args.output_file:
            with open(args.output_file, "w", encoding="utf-8") as f:
                f.write(text_out)
            print(f"[invoking-llm] 文字回复已写入：{args.output_file}", file=sys.stderr)
        else:
            print(text_out)

    if image_out is not None:
        if args.image_out:
            img_bytes = base64.b64decode(image_out)
            with open(args.image_out, "wb") as f:
                f.write(img_bytes)
            print(f"[invoking-llm] 图片已保存：{args.image_out}", file=sys.stderr)
        else:
            print(f"[invoking-llm] 收到图片输出（base64），请使用 --image-out 指定保存路径", file=sys.stderr)

    if text_out is None and image_out is None:
        print("警告：模型未返回任何内容", file=sys.stderr)


if __name__ == "__main__":
    main()
