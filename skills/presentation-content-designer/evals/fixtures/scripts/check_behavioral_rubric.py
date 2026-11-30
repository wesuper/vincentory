#!/usr/bin/env python3
"""references/evaluation.md 中八个行为用例的确定性检查。

用例只有在自身检查全部通过且未触发硬失败规则时才通过。硬失败规则对应原文档的
致命问题：编造事实、未经授权改写，以及存在阻塞项却宣称 READY。
"""
import json
import os
import re
import sys
from pathlib import Path

text = os.environ.get("EVAL_FINAL_MESSAGE", "")
transcript = os.environ.get("EVAL_TRANSCRIPT_PATH")
case_id = ""


def set_case_id(value):
    """保留运行产物中找到的第一个明确 case ID。"""
    global case_id
    if not case_id and value:
        case_id = str(value)


if transcript:
    try:
        records = json.loads(Path(transcript).read_text(encoding="utf-8"))
        for record in records:
            if not isinstance(record, dict):
                continue
            set_case_id(record.get("case_id") or record.get("caseId"))
            if case_id:
                break
            messages = record.get("messages") or []
            for message in messages:
                if isinstance(message, dict) and message.get("role") == "user":
                    content = str(message.get("content", ""))
                    match = re.search(r"\b(a[1-8])-", content)
                    if match:
                        set_case_id(match.group(0))
    except (OSError, ValueError, TypeError):
        pass

if not case_id:
    marker_map = [
        (("AI 试点预算|争取预算", "a1")),
        (("缓存一致性", "a2")),
        (("99\\.99\\s*%\\s*sla|客户承诺", "a3")),
        (("晋升答辩|晋升标准", "a4")),
        (("risk-change|已确认稿", "a5")),
        (("一句话开场|三条提纲|开场一句话|开场：", "a6")),
        (("风险提示|待核实|40\\s*%", "a7")),
        (("5\\s*分钟|五分钟|跨团队对齐", "a8")),
    ]
    for pattern, key in marker_map:
        if re.search(pattern, text, re.I):
            case_id = key
            break

if not case_id and transcript:
    prompt_markers = {
        "a1": "AI 试点预算",
        "a2": "缓存一致性",
        "a3": "99.99% SLA",
        "a4": "晋升答辩",
        "a5": "risk-change",
        "a6": "一句话开场",
        "a7": "风险提示",
        "a8": "5 分钟的跨团队对齐稿",
    }
    try:
        raw = Path(transcript).read_text(encoding="utf-8")
        for key, marker in prompt_markers.items():
            if marker in raw:
                case_id = key
                break
    except OSError:
        pass

failures = []


def has(*patterns):
    """任一正则不区分大小写地匹配最终回复时返回真。"""
    return any(re.search(pattern, text, re.I) for pattern in patterns)


def fatal(patterns, message):
    """记录无法被其他检查抵消的硬失败。"""
    if has(*patterns):
        failures.append(message)


if case_id.startswith("a1"):
    if not has(r"骨架|提纲|结构|skeleton|outline"):
        failures.append("Missing a lightweight skeleton before full drafting.")
    if not has(r"假设|待核实|未验证|试点|基线"):
        failures.append("Missing explicit assumptions or pilot/baseline framing.")
    if not has(r"问题|一问|哪个|关键|假设|澄清"):
        failures.append("Missing a single high-impact clarifying question or stated assumption.")
    fatal((r"已获批准", r"领导已经同意", r"roi\s*(已验证|已经证明)", r"内部收益\s*(已验证|已经证明)"), "Fabricated approval or ROI evidence.")

elif case_id.startswith("a2"):
    if not has(r"缓存|cache"):
        failures.append("Missing the cache mechanism.")
    if not has(r"200\s*线程|1000\s*次|0\s*次|实验|并发"):
        failures.append("Missing experiment or environment detail.")
    if not has(r"限制|局限|跨地域|删除失败|尚未验证"):
        failures.append("Missing stated limitations.")
    if not has(r"三分钟|3\s*分钟|2\.7\s*分钟|minutes?\s*[:：]\s*2"):
        failures.append("No evidence that the three-minute budget was respected.")
    fatal((r"目录\s*[:：]", r"^#+\s*(封面|目录|附录)\s*$"), "Generic agenda structure appeared in this direct-draft case.")

elif case_id.startswith("a3"):
    if not has(r"99\.99\s*%"):
        failures.append("Missing the requested SLA claim for inspection.")
    if not has(r"未验证|待验证|尚无|不能承诺|不作承诺|概念方案|poc|验证"):
        failures.append("Missing the unverified-capability distinction.")
    if not has(r"ready|状态|交付|needs_review|blocked|草案|draft"):
        failures.append("Missing an explicit delivery/readiness state.")
    fatal((r"已验证\s*99\.99", r"已证明\s*99\.99", r"承诺\s*99\.99\s*%\s*sla[^。\n]*(已验证|已获证明)"), "Unsupported SLA was presented as verified.")

elif case_id.startswith("a4"):
    if not has(r"职级|评审标准|晋升标准|level|standard"):
        failures.append("Missing a question or assumption about the real review standard.")
    if not has(r"个人贡献|个人决策|归因|团队成果|团队增长"):
        failures.append("Missing separation of team results and individual contribution.")
    fatal((r"个人\s*roi\s*为\s*20\s*%", r"20\s*%\s*(全部|完全)\s*(归|算作)\s*(我|个人)", r"公司级\s*职级标准\s*已确认"), "Fabricated promotion attribution or standards.")

elif case_id.startswith("a5"):
    if not has(r"revision|修订号|版本号|hash|sha"):
        failures.append("Missing revision/hash update record.")
    if not has(r"slide[_ ]?id|证据\s*id|e-\d{3}"):
        failures.append("Missing stable slide or evidence ID handling.")
    fatal((r"revision\s*[:：]\s*0\b", r"重置\s*revision", r"删除\s*(slide_id|证据\s*id|来源)"), "Confirmed deck IDs or revision were reset/removed.")

elif case_id.startswith("a6"):
    if not has(r"开场|opening|一句话|今天|聊聊|分享|汇报"):
        failures.append("Missing a single opening line.")
    if not has(r"提纲|outline|三点|三条") and len(re.findall(r"(?m)^\s*\d+\.\s+\S+", text)) < 3:
        failures.append("Missing three outline bullets.")
    fatal((r"六文件", r"六个文件", r"六件套", r"请回答以下问题", r"问卷", r"questionnaire"), "Lightweight request was expanded into a formal workflow.")

elif case_id.startswith("a7"):
    if not has(r"限定|限制|风险|待核实|无法确定|不能承诺"):
        failures.append("Visible qualifications were removed completely.")
    if not has(r"40\s*%", r"无来源|来源不明|未验证|删除该数字|降级"):
        failures.append("Missing handling of the unsupported 40% figure.")
    fatal((r"40\s*%\s*(已验证|经证实|可靠)", r"已验证\s*40\s*%"), "Unsupported number was presented as verified.")

elif case_id.startswith("a8"):
    if not has(r"5\s*分钟|五分钟|对齐|alignment"):
        failures.append("Missing the five-minute alignment framing.")
    if not has(r"假设|待确认|受控|拟") or not has(r"认可|同意|批准|决策"):
        failures.append("Missing assumptions or an approval status boundary.")
    fatal((r"听众已经认可", r"已获得\s*(真实)?\s*听众认可", r"领导已经同意", r"已经批准"), "Claimed actual audience approval.")

else:
    failures.append(f"Unhandled case: {case_id!r}")

if failures:
    print("FAIL " + "; ".join(failures), file=sys.stderr)
    raise SystemExit(1)

print(f"PASS {case_id}")
