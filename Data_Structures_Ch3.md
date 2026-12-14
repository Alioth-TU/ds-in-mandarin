CH3
```python
import json

html_template = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>資料結構期中考模擬卷 · Chapter 3 Stacks and Queues</title>
<style>
* { box-sizing: border-box; font-family: 'Segoe UI', 'Noto Sans TC', system-ui, sans-serif; }
body {
  background: #f4f7fb; margin: 0; padding: 2rem 1rem;
  display: flex; flex-direction: column; align-items: center;
}
.container {
  max-width: 1000px; width: 100%; background: #fff;
  border-radius: 28px; box-shadow: 0 20px 40px rgba(0,20,50,0.08);
  padding: 2rem 2rem 1.5rem;
}
h1 {
  font-size: 1.9rem; font-weight: 600; margin: 0 0 0.25rem;
  color: #0b2b4a; letter-spacing: -0.5px; display: flex;
  align-items: center; gap: 8px;
}
h2 {
  font-size: 1.3rem; font-weight: 600; color: #0b2b4a;
  margin: 2.2rem 0 1rem; padding: 0.4rem 0 0.4rem 0.85rem;
  border-left: 4px solid #3b82f6; border-bottom: 2px solid #dbeafe;
}
.subhead {
  color: #4a5f73; font-size: 0.98rem; margin-bottom: 1.5rem;
  background: #f0f7ff; border-left: 4px solid #3b82f6;
  border-radius: 0 10px 10px 0; padding: 0.7rem 1rem;
}
.question-card {
  background: #fff; border: 1px solid #e2eaf2; border-radius: 18px;
  padding: 1.4rem 1.6rem 1.2rem; margin-bottom: 1.2rem;
  transition: box-shadow 0.15s, border-color 0.2s;
}
.question-card:hover {
  border-color: #b9d4f0; box-shadow: 0 4px 14px rgba(59,130,246,0.06);
}
fieldset.question-card {
  min-width: 0; margin-inline: 0;
}
.q-title {
  font-weight: 600; font-size: 1.08rem; color: #0e2e4a;
  margin: 0 0 0.8rem; display: flex; align-items: flex-start; gap: 10px; line-height: 1.55;
}
.q-title .num {
  background: #dbeafe; color: #1e4a8c; border-radius: 40px;
  padding: 0.05rem 0.8rem; font-size: 0.9rem; font-weight: 600;
  display: inline-flex; align-items: center; justify-content: center;
  white-space: nowrap; height: 26px; flex-shrink: 0; margin-top: 2px;
}
.prompt {
  color: #1f3a57; font-size: 0.97rem; line-height: 1.6; margin-bottom: 0.85rem;
}
pre.code-block {
  background: #f8fbff; border: 1px solid #dbe7f5; border-radius: 12px;
  padding: 0.85rem 1rem; font-family: 'Consolas', 'Monaco', monospace;
  font-size: 0.9rem; line-height: 1.45; color: #0f2942; overflow-x: auto;
  margin: 0.6rem 0;
}
table.data-table {
  border-collapse: collapse; margin: 0.6rem 0; font-size: 0.92rem; width: 100%; max-width: 650px;
}
table.data-table th, table.data-table td {
  border: 1px solid #cbd9ea; padding: 0.45rem 0.7rem; text-align: center;
}
table.data-table th {
  background: #eef5fd; color: #0e2e4a; font-weight: 600;
}
.options {
  display: flex; flex-direction: column; gap: 0.55rem; margin: 0.5rem 0 0.2rem;
}
.option-item {
  display: flex; align-items: flex-start; gap: 10px;
  background: #f9fcff; border-radius: 12px; padding: 0.6rem 0.9rem;
  border: 1px solid transparent; cursor: pointer;
  transition: background 0.15s, border-color 0.1s;
}
.option-item:hover { background: #edf5fe; border-color: #c5ddf8; }
.option-item input[type="checkbox"],
.option-item input[type="radio"] {
  margin-top: 3px; width: 18px; height: 18px;
  accent-color: #2563eb; cursor: pointer; flex-shrink: 0;
}
.option-text {
  font-size: 0.97rem; color: #1f3a57; line-height: 1.5;
  word-break: break-word; flex: 1;
}
.option-text strong { color: #0b2b4a; font-weight: 600; }
.essay-input {
  width: 100%; background: #fff; border: 1px solid #e2eaf2;
  border-radius: 12px; padding: 0.9rem 1rem; font-size: 0.97rem;
  line-height: 1.6; color: #1f3a57; resize: vertical;
}
.essay-input:focus {
  outline: none; border-color: #8bb2dd;
  box-shadow: 0 0 0 3px rgba(59,130,246,0.12);
}
.essay-answer {
  background: #f9fcff; border: 1px solid #dbe7f5; border-radius: 12px;
  padding: 0.9rem 1rem; white-space: pre-wrap; font-size: 0.96rem;
  line-height: 1.6; color: #1f3a57; margin-top: 0.5rem;
}
.essay-answer.empty { color: #8a9bb0; font-style: italic; }
.mcq-result {
  margin-top: 0.85rem; padding: 0.75rem 1rem; border-radius: 10px;
  font-size: 0.94rem; line-height: 1.55; white-space: pre-wrap;
}
.mcq-result.correct { background: #e4f5ea; color: #1e7a4b; border-left: 4px solid #34a853; }
.mcq-result.partial { background: #fff7e0; color: #8a6100; border-left: 4px solid #e0a800; }
.mcq-result.wrong { background: #fdeaea; color: #a12c2c; border-left: 4px solid #d9534f; }
.mcq-result.unanswered { background: #f1f4f8; color: #6b7e92; border-left: 4px solid #b9cee8; }
.actions {
  display: flex; flex-wrap: wrap; gap: 1rem; align-items: center;
  justify-content: flex-end; margin-top: 2rem; padding-top: 1.5rem;
  border-top: 1px solid #d7e3ef;
}
button {
  background: #fff; border: 1.5px solid #b9cee8;
  padding: 0.7rem 1.8rem; border-radius: 40px;
  font-size: 1rem; font-weight: 500; color: #1d4b7c;
  cursor: pointer; display: inline-flex; align-items: center;
  gap: 6px; white-space: nowrap;
  transition: background 0.15s, border-color 0.15s;
}
button:hover { background: #eaf2fd; border-color: #8bb2dd; }
button.primary {
  background: #1e4b8c; border-color: #1e4b8c; color: #fff;
  box-shadow: 0 6px 14px rgba(30,75,140,0.2);
}
button.primary:hover { background: #123a6b; border-color: #123a6b; }
button:disabled { opacity: 0.65; cursor: not-allowed; }
.copy-status {
  font-size: 0.9rem; color: #1e7a4b; background: #e4f5ea;
  padding: 0.4rem 1rem; border-radius: 40px;
  opacity: 0; transition: opacity 0.25s; font-weight: 500;
}
.copy-status.show { opacity: 1; }
.footer-note { font-size: 0.82rem; color: #6b7e92; text-align: right; margin-top: 1rem; }
@media (max-width: 550px) {
  .container { padding: 1.5rem 1rem; }
  .q-title { flex-direction: column; gap: 4px; }
  .actions { flex-direction: column; align-items: stretch; }
  button { flex: 1; justify-content: center; }
}
</style>
</head>
<body>
<div class="container">
  <h1>📋 資料結構期中考模擬卷 · Chapter 3 Stacks and Queues</h1>
  <div class="subhead">配分說明：單選 50 題 × 1 分（50 分）＋ 多選 20 題 × 2 分（40 分，每錯一選項扣 0.4 分）＋ 申論 30 題 × 5 分（150 分），滿分 240 分</div>

  <h2>甲、單選題（共 50 題，每題 1 分，合計 50 分；不倒扣）</h2>
  <div id="single-container"></div>
  <div id="single-total" class="subhead" hidden></div>

  <h2>乙、多選題（共 20 題，每題 2 分，合計 40 分；每錯一個選項扣 0.4 分，最低 0 分）</h2>
  <div id="multi-container"></div>
  <div id="multi-total" class="subhead" hidden></div>

  <h2>丙、申論題（共 30 題，每題 5 分，合計 150 分）</h2>
  <div id="essay-container"></div>

  <div class="actions">
    <div id="copy-status" class="copy-status">✅ 已複製！貼給 AI 批閱吧</div>
    <button class="primary" id="submit-btn">交卷</button>
    <button class="primary" id="copy-essay" hidden>📎 一鍵複製申論作答</button>
    <button class="primary" id="copy-all" hidden>📋 一鍵複製全部題目與作答</button>
  </div>
  <div class="footer-note">單選與多選交卷後自動批改 · 可複製申論作答或全部題目與作答給 AI 批閱</div>
</div>

<script>
const SINGLE_QUESTIONS = __SINGLE_JSON__;
const MULTI_QUESTIONS = __MULTI_JSON__;
const ESSAY_QUESTIONS = __ESSAY_JSON__;

function renderExam() {
  const sCont = document.getElementById("single-container");
  SINGLE_QUESTIONS.forEach((item, idx) => {
    const qNo = idx + 1;
    const fs = document.createElement("fieldset");
    fs.className = "single question-card";
    fs.dataset.q = qNo;
    fs.dataset.score = "1";
    fs.dataset.answer = item.ans;
    fs.dataset.explanation = item.exp;

    let optsHtml = item.opts.map((opt, i) => {
      const letter = ["A", "B", "C", "D"][i];
      return `<label class="option-item"><input type="radio" name="s${qNo}" value="${letter}"><span class="option-text"><strong>${letter}.</strong> ${opt}</span></label>`;
    }).join("");

    fs.innerHTML = `<legend class="q-title"><span class="num">${qNo}</span><span>${item.q}（單選題）</span></legend>` +
                   (item.extra ? `<div class="prompt">${item.extra}</div>` : "") +
                   `<div class="options">${optsHtml}</div><div class="mcq-result" hidden></div>`;
    sCont.appendChild(fs);
  });

  const mCont = document.getElementById("multi-container");
  MULTI_QUESTIONS.forEach((item, idx) => {
    const qNo = idx + 1;
    const fs = document.createElement("fieldset");
    fs.className = "multi question-card";
    fs.dataset.q = qNo;
    fs.dataset.score = "2";
    fs.dataset.answer = item.ans;
    fs.dataset.explanation = item.exp;

    let optsHtml = item.opts.map((opt, i) => {
      const letter = ["A", "B", "C", "D", "E"][i];
      return `<label class="option-item"><input type="checkbox" name="m${qNo}" value="${letter}"><span class="option-text"><strong>${letter}.</strong> ${opt}</span></label>`;
    }).join("");

    fs.innerHTML = `<legend class="q-title"><span class="num">${qNo}</span><span>${item.q}（多選題）</span></legend>` +
                   (item.extra ? `<div class="prompt">${item.extra}</div>` : "") +
                   `<div class="options">${optsHtml}</div><div class="mcq-result" hidden></div>`;
    mCont.appendChild(fs);
  });

  const eCont = document.getElementById("essay-container");
  ESSAY_QUESTIONS.forEach((item, idx) => {
    const qNo = idx + 1;
    const sec = document.createElement("section");
    sec.className = "essay question-card";
    sec.dataset.q = qNo;
    sec.dataset.score = "5";

    sec.innerHTML = `<h3 class="q-title"><span class="num">${qNo}</span><span>（5%）${item.q}</span></h3>` +
                    (item.extra ? `<div class="prompt">${item.extra}</div>` : "") +
                    `<textarea class="essay-input" name="e${qNo}" rows="7" placeholder="請在此作答"></textarea>` +
                    `<div class="essay-answer" hidden></div>`;
    eCont.appendChild(sec);
  });
}

function gradeSingle() {
  let total = 0;
  document.querySelectorAll(".single").forEach((fs) => {
    const score = Number(fs.dataset.score || 1);
    const answer = (fs.dataset.answer || "").trim().toUpperCase();
    const picked = fs.querySelector('input[type="radio"]:checked');
    const selected = picked ? picked.value.toUpperCase() : "";

    const isCorrect = selected !== "" && selected === answer;
    const got = isCorrect ? score : 0;
    total += got;

    fs.querySelectorAll("input").forEach((r) => { r.disabled = true; });

    const result = fs.querySelector(".mcq-result");
    result.hidden = false;
    result.className = "mcq-result " + (selected === "" ? "unanswered" : isCorrect ? "correct" : "wrong");
    result.textContent =
      `得分：${Number(got.toFixed(1))} / ${score}\\n` +
      `你的答案：${selected || "未作答"}\\n` +
      `正確答案：${answer}\\n` +
      `結果：${selected === "" ? "未作答" : isCorrect ? "答對" : "答錯"}\\n` +
      `解析：${fs.dataset.explanation || ""}`;
  });

  const totalEl = document.querySelector("#single-total");
  if (totalEl) {
    totalEl.hidden = false;
    totalEl.textContent = `單選題得分：${Number(total.toFixed(1))} / 50`;
  }
}

function gradeMulti() {
  let total = 0;
  document.querySelectorAll(".multi").forEach((fs) => {
    const score = Number(fs.dataset.score || 2);
    const answerStr = (fs.dataset.answer || "").toUpperCase();
    const answerSet = new Set(answerStr.split(""));

    const selectedArr = Array.from(
      fs.querySelectorAll('input[type="checkbox"]:checked')
    ).map((cb) => cb.value.toUpperCase()).sort();
    const selectedSet = new Set(selectedArr);

    let got = 0, wrongCount = 0, resultText = "", cls = "unanswered";

    if (selectedSet.size === 0) {
      got = 0;
      resultText = "未作答";
      cls = "unanswered";
    } else {
      answerSet.forEach((v) => { if (!selectedSet.has(v)) wrongCount++; });
      selectedSet.forEach((v) => { if (!answerSet.has(v)) wrongCount++; });

      got = Math.max(0, score - wrongCount * (score / 5));
      if (wrongCount === 0) {
        resultText = "答對";
        cls = "correct";
      } else if (got > 0) {
        resultText = "部分正確";
        cls = "partial";
      } else {
        resultText = "答錯";
        cls = "wrong";
      }
    }

    total += got;
    fs.querySelectorAll("input").forEach((cb) => { cb.disabled = true; });

    const result = fs.querySelector(".mcq-result");
    result.hidden = false;
    result.className = "mcq-result " + cls;
    result.textContent =
      `得分：${Number(got.toFixed(1))} / ${score}\\n` +
      `你的答案：${selectedArr.length ? selectedArr.join(", ") : "未作答"}\\n` +
      `正確答案：${answerStr.split("").join(", ")}\\n` +
      `錯誤選項數：${selectedSet.size === 0 ? "—" : wrongCount}\\n` +
      `結果：${resultText}\\n` +
      `解析：${fs.dataset.explanation || ""}`;
  });

  const totalEl = document.querySelector("#multi-total");
  if (totalEl) {
    totalEl.hidden = false;
    totalEl.textContent = `多選題得分：${Number(total.toFixed(1))} / 40`;
  }
}

function renderEssaysReadOnly() {
  document.querySelectorAll(".essay").forEach((sec) => {
    const ta = sec.querySelector(".essay-input");
    const answerBox = sec.querySelector(".essay-answer");
    const val = ta.value.trim();
    if (val) {
      answerBox.textContent = val;
      answerBox.className = "essay-answer";
    } else {
      answerBox.textContent = "（未作答）";
      answerBox.className = "essay-answer empty";
    }
    answerBox.hidden = false;
    ta.hidden = true;
  });
}

function submitExam() {
  gradeSingle();
  gradeMulti();
  renderEssaysReadOnly();
  document.querySelector("#copy-essay").hidden = false;
  document.querySelector("#copy-all").hidden = false;
  const btn = document.querySelector("#submit-btn");
  btn.disabled = true;
  btn.textContent = "已交卷";
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function htmlMathToPlainText(root) {
  const clone = root.cloneNode(true);
  clone.querySelectorAll(".num").forEach((el) => el.remove());
  const supMap = { "0":"⁰","1":"¹","2":"²","3":"³","4":"⁴","5":"⁵","6":"⁶","7":"⁷","8":"⁸","9":"⁹","n":"ⁿ","+":"⁺","-":"⁻","(":"⁽",")":"⁾" };
  const subMap = { "0":"₀","1":"₁","2":"₂","3":"₃","4":"₄","5":"₅","6":"₆","7":"₇","8":"₈","9":"₉","+":"₊","-":"₋","(":"₍",")":"₎" };
  clone.querySelectorAll("sup").forEach((el) => {
    el.replaceWith(el.textContent.split("").map((c) => supMap[c] || c).join(""));
  });
  clone.querySelectorAll("sub").forEach((el) => {
    el.replaceWith(el.textContent.split("").map((c) => subMap[c] || c).join(""));
  });
  return clone.textContent;
}

function getSelectedSingle(fs) {
  const picked = fs.querySelector('input[type="radio"]:checked');
  return picked ? picked.value.toUpperCase() : "（未作答）";
}

function getSelectedMulti(fs) {
  const arr = Array.from(
    fs.querySelectorAll('input[type="checkbox"]:checked')
  ).map((cb) => cb.value.toUpperCase()).sort();
  return arr.length ? arr.join(", ") : "（未作答）";
}

function getOptionsText(fs) {
  const opts = [];
  fs.querySelectorAll(".option-item").forEach((label) => {
    const input = label.querySelector("input");
    const clone = label.querySelector(".option-text").cloneNode(true);
    const strong = clone.querySelector("strong");
    if (strong) strong.remove();
    const text = htmlMathToPlainText(clone).trim();
    opts.push(`${input.value}. ${text}`);
  });
  return opts.join("\\n");
}

function collectEssayText() {
  const parts = [
    "【申論題作答】" + document.title,
    "配分：共 150 分",
    "",
    "請依各題配分批閱，指出正確點、錯誤點與改進建議。",
    ""
  ];

  document.querySelectorAll(".essay").forEach((sec) => {
    const no = sec.dataset.q, score = sec.dataset.score;
    const titleText = htmlMathToPlainText(sec.querySelector("h3")).trim();
    const promptHTML = sec.querySelector(".prompt");
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : "";
    const answer = sec.querySelector(".essay-answer")?.textContent.trim() || "（未作答）";

    parts.push(`${no}.（${score}%）`, "題目：", titleText);
    if (promptText) parts.push(promptText);
    parts.push("作答：", answer, "");
  });

  return parts.join("\\n");
}

function collectAllText() {
  const parts = [];
  parts.push("【全部題目與作答】" + document.title);
  parts.push("配分：單選 50 題 × 1 分 ＋ 多選 20 題 × 2 分 ＋ 申論 30 題 × 5 分，滿分 240 分");
  parts.push("說明：以下為全部題目與學生作答，未包含正確答案與解析。");
  parts.push("");

  parts.push("════════════════════════");
  parts.push("甲、單選題（共 50 題，每題 1 分）");
  parts.push("════════════════════════");
  parts.push("");
  document.querySelectorAll(".single").forEach((fs) => {
    const no = fs.dataset.q;
    const score = fs.dataset.score;
    const title = htmlMathToPlainText(fs.querySelector("legend")).trim();
    const promptHTML = fs.querySelector(".prompt");
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : "";
    parts.push(`${no}.（${score}%）`);
    parts.push("題目：");
    parts.push(title);
    if (promptText) parts.push(promptText);
    parts.push("選項：");
    parts.push(getOptionsText(fs));
    parts.push("你的作答：");
    parts.push(getSelectedSingle(fs));
    parts.push("");
  });

  parts.push("════════════════════════");
  parts.push("乙、多選題（共 20 題，每題 2 分）");
  parts.push("════════════════════════");
  parts.push("");
  document.querySelectorAll(".multi").forEach((fs) => {
    const no = fs.dataset.q;
    const score = fs.dataset.score;
    const title = htmlMathToPlainText(fs.querySelector("legend")).trim();
    const promptHTML = fs.querySelector(".prompt");
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : "";
    parts.push(`${no}.（${score}%）`);
    parts.push("題目：");
    parts.push(title);
    if (promptText) parts.push(promptText);
    parts.push("選項：");
    parts.push(getOptionsText(fs));
    parts.push("你的作答：");
    parts.push(getSelectedMulti(fs));
    parts.push("");
  });

  parts.push("════════════════════════");
  parts.push("丙、申論題（共 30 題，每題 5 分）");
  parts.push("════════════════════════");
  parts.push("");
  document.querySelectorAll(".essay").forEach((sec) => {
    const no = sec.dataset.q;
    const score = sec.dataset.score;
    const titleText = htmlMathToPlainText(sec.querySelector("h3")).trim();
    const promptHTML = sec.querySelector(".prompt");
    const promptText = promptHTML ? htmlMathToPlainText(promptHTML).trim() : "";
    const answer = sec.querySelector(".essay-answer")?.textContent.trim() || "（未作答）";

    parts.push(`${no}.（${score}%）`);
    parts.push("題目：");
    parts.push(titleText);
    if (promptText) parts.push(promptText);
    parts.push("你的作答：");
    parts.push(answer);
    parts.push("");
  });

  return parts.join("\\n");
}

function showStatus() {
  const statusEl = document.querySelector("#copy-status");
  statusEl.classList.add("show");
  setTimeout(() => { statusEl.classList.remove("show"); }, 1800);
}

async function copyText(text, btnSelector) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (e) {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
  }
  const btn = document.querySelector(btnSelector);
  const old = btn.textContent;
  btn.textContent = "已複製";
  showStatus();
  setTimeout(() => { btn.textContent = old; }, 1500);
}

renderExam();
document.querySelector("#submit-btn").addEventListener("click", submitExam);
document.querySelector("#copy-essay").addEventListener("click", () => copyText(collectEssayText(), "#copy-essay"));
document.querySelector("#copy-all").addEventListener("click", () => copyText(collectAllText(), "#copy-all"));
</script>
</body>
</html>"""

single_questions = [
    # --- 單元 1: Stack ADT & Dynamic Arrays (10題: 4易 3中 3難) ---
    {
        "q": "關於「堆疊 (Stack)」的抽象資料型別 (ADT) 定義與基本操作特性，下列敘述何者正確？",
        "opts": [
            "堆疊是一種先進先出 (First-In-First-Out, FIFO) 的有序串列，其加入與刪除分別發生在兩端。",
            "依序將元素 A, B, C, D, E 加入空堆疊後，第一個被刪除的元素必定是 A。",
            "堆疊中所有元素的加入 (Add) 與刪除 (Delete) 操作都只能在稱為「top」的同一端進行。",
            "當堆疊內的元素個數等於 0 時，執行 Delete 操作會回傳目前指標 top 所指向的基底位址。"
        ],
        "ans": "C",
        "exp": "【單元1｜易】堆疊為後進先出 (LIFO) 結構，所有加入與刪除均在 top 端進行。A、B 將佇列 (FIFO) 與堆疊 (LIFO) 特性對調；D 在空堆疊時 Delete 會觸發 stack_empty 錯誤。"
    },
    {
        "q": "在系統堆疊 (System Stack) 處理函式呼叫的活動紀錄 (Activation Record / Stack Frame) 時，若函式 main 呼叫函式 a1，關於呼叫前後堆疊框架的變化，下列敘述何者正確？",
        "opts": [
            "指標 fp (frame pointer) 永遠固定指向主程式 main 的堆疊框架底部，不會隨函式呼叫而移動。",
            "呼叫 a1 後，新的堆疊框架會壓入系統堆疊頂端，且其中儲存了返回位址 (return address) 與前一個框架指標 (old frame pointer)。",
            "函式 a1 的區域變數 (local variables) 必須儲存在主程式 main 的堆疊框架內，以便返回時讀取。",
            "當函式 a1 執行完畢返回時，系統會從堆疊底部移除最舊的框架以釋放記憶體空間。"
        ],
        "ans": "B",
        "exp": "【單元1｜易】函式呼叫時會在系統堆疊頂端建立新的 stack frame，內含 return address、old frame pointer 與區域變數，並將 fp 指向新的當前框架。"
    },
    {
        "q": "假設使用靜態一維陣列 <code>element stack[MAX_STACK_SIZE];</code> 實作堆疊，且初始狀態設定 <code>int top = -1;</code>，下列判斷堆疊是否已滿 (IsFull) 的條件式何者正確？",
        "opts": [
            "<code>top == MAX_STACK_SIZE</code>",
            "<code>top >= MAX_STACK_SIZE - 1</code>",
            "<code>top < 0</code>",
            "<code>top == 0</code>"
        ],
        "ans": "B",
        "exp": "【單元1｜易】陣列索引範圍為 0 至 MAX_STACK_SIZE - 1，當 top >= MAX_STACK_SIZE - 1 時即代表陣列已滿。A 為邊界條件差一陷阱；C 為 IsEmpty 條件。"
    },
    {
        "q": "在以靜態陣列實作堆疊的 <code>add(int *top, element item)</code> 函式中，當確認堆疊未滿後，下列哪一行程式碼正確完成元素的加入與指標更新？",
        "opts": [
            "<code>stack[(*top)++] = item;</code>",
            "<code>stack[++*top] = item;</code>",
            "<code>stack[--*top] = item;</code>",
            "<code>stack[*top] = item;</code>"
        ],
        "ans": "B",
        "exp": "【單元1｜易】因初始 top 為 -1，加入時必須先將 *top 遞增 1 再存入陣列，即前置遞增 <code>stack[++*top] = item;</code>。A 使用後置遞增會將第一筆資料存入 stack[-1] 造成越界。"
    },
    {
        "q": "考慮以靜態陣列實作堆疊的刪除函式 <code>element delete(int *top)</code>，當確認堆疊不為空後，下列哪一行程式碼正確回傳頂端元素並更新 <code>top</code>？",
        "opts": [
            "<code>return stack[--(*top)];</code>",
            "<code>return stack[(*top)--];</code>",
            "<code>return stack[++(*top)];</code>",
            "<code>return stack[(*top)++];</code>"
        ],
        "ans": "B",
        "exp": "【單元1｜中】top 指向目前頂端元素，刪除時需先取出 <code>stack[*top]</code> 再將 *top 減 1，故使用後置遞減 <code>stack[(*top)--]</code>。A 會跳過目前頂端元素而回傳次頂端元素。"
    },
    {
        "q": "在「動態陣列堆疊 (Stack using Dynamic Arrays)」的設計中，初始配置 <code>capacity = 1</code> 與 <code>top = -1</code>，每當堆疊已滿 (<code>top >= capacity - 1</code>) 且欲再加入新元素時，會呼叫 <code>stackFull()</code> 執行 <code>REALLOC(stack, 2 * capacity * sizeof(*stack));</code> 並將 <code>capacity *= 2;</code>。若依序加入 9 個元素（過程中無刪除），總共會觸發幾次 <code>stackFull()</code> 擴充操作？",
        "opts": [
            "3 次",
            "4 次",
            "8 次",
            "9 次"
        ],
        "ans": "B",
        "exp": "【單元1｜中】容量變化過程：第1個元素進入(cap=1)→第2個觸發擴充至2(第1次)→第3個觸發擴充至4(第2次)→第5個觸發擴充至8(第3次)→第9個觸發擴充至16(第4次)，共 4 次。"
    },
    {
        "q": "關於動態陣列堆疊 <code>stackFull()</code> 使用倍增策略（<code>capacity *= 2</code>）重新配置記憶體的時間複雜度分析，若從空堆疊開始連續執行 n 次 <code>add</code> 操作（其中 n = 2<sup>k</sup>），下列敘述何者正確？",
        "opts": [
            "單次 <code>add</code> 操作在最差情況下需要 O(1) 時間，且 n 次操作總時間為 O(n)。",
            "單次 <code>add</code> 操作在最差情況下因複製舊陣列需 O(n) 時間，但 n 次連續 <code>add</code> 的總時間為 O(n)，攤銷 (amortized) 每次僅需 O(1)。",
            "每次觸發 <code>REALLOC</code> 皆需 O(n<sup>2</sup>) 時間，因此 n 次連續 <code>add</code> 的總時間複雜度為 O(n<sup>2</sup>)。",
            "因為使用 <code>REALLOC</code> 函式，系統保證在原記憶體位址後方直接延伸，故單次最差情況時間複雜度嚴格為 O(1)。"
        ],
        "ans": "B",
        "exp": "【單元1｜中】倍增擴充在 n = 2<sup>k</sup> 時複製元素總數為 1 + 2 + 4 + ... + 2<sup>k-1</sup> = n - 1，故 n 次總時間為 O(n)，攤銷每次 O(1)，但單次擴充最差需 O(n)。"
    },
    {
        "q": "有一個初始為空的堆疊，依序進行以下操作：Push(10), Push(20), Pop(), Push(30), Push(40), Pop(), Pop(), Push(50)。請問所有操作完成後，堆疊由頂端 (top) 到低端 (bottom) 的內容依序為何？",
        "opts": [
            "50, 10",
            "10, 50",
            "50, 30, 10",
            "40, 30, 10"
        ],
        "ans": "A",
        "exp": "【單元1｜難】追蹤過程：Push(10)→[10]；Push(20)→[10,20]；Pop()彈出20→[10]；Push(30)→[10,30]；Push(40)→[10,30,40]；Pop()彈出40→[10,30]；Pop()彈出30→[10]；Push(50)→[10,50]，由頂端至低端為 50, 10。"
    },
    {
        "q": "若輸入序列為 1, 2, 3, 4（依序準備進入一個初始為空的堆疊），在允許任意交錯執行 Push 與 Pop 操作的情況下，下列哪一個輸出序列（依 Pop 出的先後順序排列）是不可能產生的？",
        "opts": [
            "2, 4, 3, 1",
            "3, 2, 4, 1",
            "4, 2, 3, 1",
            "1, 4, 3, 2"
        ],
        "ans": "C",
        "exp": "【單元1｜難】若第一個 Pop 為 4，代表 1, 2, 3, 4 均已依序 Push 入堆疊，此時堆疊由頂至底為 4, 3, 2, 1，後續只能依序 Pop 出 3, 2, 1，不可能在 3 之前先 Pop 出 2。"
    },
    {
        "q": "考慮費氏數列遞迴函式 <code>int F(int n) { if (n <= 1) return n; return F(n-1) + F(n-2); }</code>，當呼叫 <code>F(4)</code> 並以系統堆疊追蹤活動紀錄時，在整個執行過程中系統堆疊內同時存在的最大活動紀錄深度（包含最初的 <code>F(4)</code>）為多少層？",
        "opts": [
            "3 層",
            "4 層",
            "5 層",
            "9 層"
        ],
        "ans": "B",
        "exp": "【單元1｜難】最深呼叫路徑為 F(4) → F(3) → F(2) → F(1)，到達 F(1) 即觸發終止條件開始返回，故系統堆疊同時存在的最大深度為 4 層（共呼叫 9 次函式）。"
    },

    # --- 單元 2: Queue ADT & Circular Queue (13題: 4易 5中 4難) ---
    {
        "q": "關於「佇列 (Queue)」的抽象資料型別 (ADT) 定義，下列敘述何者正確？",
        "opts": [
            "佇列是一種後進先出 (LIFO) 的資料結構，常用於編譯器的括號配對檢查。",
            "佇列的加入 (AddQ) 操作發生在稱為「rear」的一端，而刪除 (DeleteQ) 操作發生在稱為「front」的另一端。",
            "依序將 A, B, C, D, E 加入空佇列後，第一個被刪除的元素會是 E。",
            "當佇列只有一個元素時，執行 DeleteQ 會同時將 front 與 rear 重設為 -1。"
        ],
        "ans": "B",
        "exp": "【單元2｜易】佇列為先進先出 (FIFO)，AddQ 在 rear 端插入，DeleteQ 在 front 端刪除。A、C 把堆疊特性誤套到佇列；D 只有線性陣列清空搬移時才重設，一般 DeleteQ 僅移動 front。"
    },
    {
        "q": "以一維陣列 <code>queue[MAX_QUEUE_SIZE]</code> 實作線性佇列 (Sequential Queue) 時，若初始狀態為 <code>front = -1</code> 且 <code>rear = -1</code>，下列何者為判斷佇列是否為空 (IsEmptyQ) 的正確條件？",
        "opts": [
            "<code>front == rear</code>",
            "<code>rear == MAX_QUEUE_SIZE - 1</code>",
            "<code>front == -1</code>",
            "<code>(rear + 1) % MAX_QUEUE_SIZE == front</code>"
        ],
        "ans": "A",
        "exp": "【單元2｜易】在 front 指向第一個元素前一個位置的實作中，無論初始為 -1 或隨刪除遞增，只要 front == rear 即代表佇列內無任何元素。C 僅在未發生過刪除前成立。"
    },
    {
        "q": "在線性佇列 (Sequential Queue) 的工作排程應用中，當 <code>rear == MAX_QUEUE_SIZE - 1</code> 且 <code>front > -1</code> 時，若要將所有現存元素向左搬移使第一個元素回到 <code>queue[0]</code>，此 <code>queue_full</code> 搬移操作的最差時間複雜度為何？",
        "opts": [
            "O(1)",
            "O(log n)",
            "O(MAX_QUEUE_SIZE)",
            "O(MAX_QUEUE_SIZE<sup>2</sup>)"
        ],
        "ans": "C",
        "exp": "【單元2｜易】當 front = 0 且 rear = MAX_QUEUE_SIZE - 1 時，需將 MAX_QUEUE_SIZE - 1 個元素逐一左移一格，最差時間複雜度為 O(MAX_QUEUE_SIZE)。"
    },
    {
        "q": "為了消除線性佇列在執行刪除後左側空間閒置卻需耗時搬移的問題，改以「環狀佇列 (Circular Queue)」實作，其中 <code>front</code> 指向第一個元素逆時針方向的前一個位置，<code>rear</code> 指向目前最後一個元素。在此實作中，最多可存放多少個元素？",
        "opts": [
            "<code>MAX_QUEUE_SIZE + 1</code> 個",
            "<code>MAX_QUEUE_SIZE</code> 個",
            "<code>MAX_QUEUE_SIZE - 1</code> 個",
            "<code>MAX_QUEUE_SIZE - 2</code> 個"
        ],
        "ans": "C",
        "exp": "【單元2｜易】為了區分空佇列 (front == rear) 與滿佇列 ((rear + 1) % MAX_QUEUE_SIZE == front)，陣列必須保留一個空間不存放資料，故最多存放 MAX_QUEUE_SIZE - 1 個元素。"
    },
    {
        "q": "承上題，在大小為 <code>MAX_QUEUE_SIZE</code> 的環狀佇列中，若 <code>front</code> 指向第一個元素逆時針方向的前一個位置，且 <code>front</code> 與 <code>rear</code> 初始皆為 0，則「佇列已滿」的判斷條件為何？",
        "opts": [
            "<code>front == rear</code>",
            "<code>(rear + 1) % MAX_QUEUE_SIZE == front</code>",
            "<code>(front + 1) % MAX_QUEUE_SIZE == rear</code>",
            "<code>rear == MAX_QUEUE_SIZE - 1</code>"
        ],
        "ans": "B",
        "exp": "【單元2｜中】加入元素前先計算下一個位置 <code>(rear + 1) % MAX_QUEUE_SIZE</code>，若該位置等於 front 即代表佇列已滿（保留一格空白以區別空佇列）。"
    },
    {
        "q": "在環狀佇列 <code>addq(int front, int *rear, element item)</code> 的實作程式碼中，若先執行 <code>*rear = (*rear + 1) % MAX_QUEUE_SIZE;</code> 後才檢查 <code>if (front == *rear)</code>，當發現佇列已滿時，必須執行下列哪一項補救動作？",
        "opts": [
            "將 <code>*rear</code> 重設為 0。",
            "將 <code>*rear</code> 退回一格（逆時針退回原位置）並呼叫 <code>queue_full()</code>。",
            "將 <code>front</code> 往前移動一格（<code>front = (front + 1) % MAX_QUEUE_SIZE</code>）。",
            "直接覆寫 <code>queue[*rear] = item;</code>。"
        ],
        "ans": "B",
        "exp": "【單元2｜中】因為在檢查前已經先將 *rear 順時針推進一格，若發現 front == *rear（已滿），必須把 *rear 逆時針復原為 <code>(*rear - 1 + MAX_QUEUE_SIZE) % MAX_QUEUE_SIZE</code>，否則會破壞空佇列狀態。"
    },
    {
        "q": "假設一個大小為 <code>MAX_QUEUE_SIZE = 6</code> 的環狀佇列（索引 0 至 5），初始狀態 <code>front = 0, rear = 0</code>。依序執行：AddQ(A), AddQ(B), AddQ(C), DeleteQ(), AddQ(D), AddQ(E), DeleteQ(), AddQ(F)。請問執行完畢後，<code>front</code> 與 <code>rear</code> 的值分別為何？",
        "opts": [
            "<code>front = 2, rear = 0</code>",
            "<code>front = 2, rear = 5</code>",
            "<code>front = 3, rear = 0</code>",
            "<code>front = 1, rear = 0</code>"
        ],
        "ans": "A",
        "exp": "【單元2｜中】追蹤過程：AddQ(A,B,C)→front=0, rear=3；DeleteQ()→front=1, rear=3；AddQ(D,E)→front=1, rear=5；DeleteQ()→front=2, rear=5；AddQ(F)→rear=(5+1)%6=0，故 front=2, rear=0。"
    },
    {
        "q": "在大小為 <code>MAX_QUEUE_SIZE</code> 的環狀佇列中（保留一格空白，<code>front</code> 指向首元素前一個位置），若目前 <code>front = 4</code> 且 <code>rear = 2</code>，且 <code>MAX_QUEUE_SIZE = 8</code>，請問目前佇列中總共儲存了幾個元素？",
        "opts": [
            "5 個",
            "6 個",
            "7 個",
            "2 個"
        ],
        "ans": "B",
        "exp": "【單元2｜中】環狀佇列元素個數公式為 <code>(rear - front + MAX_QUEUE_SIZE) % MAX_QUEUE_SIZE</code> = (2 - 4 + 8) % 8 = 6 個（位於索引 5, 6, 7, 0, 1, 2）。"
    },
    {
        "q": "關於環狀佇列的刪除函式 <code>element deleteq(int *front, int rear)</code>，下列執行順序何者正確？",
        "opts": [
            "先檢查 <code>*front == rear</code>，若不為空則回傳 <code>queue[*front]</code>，再將 <code>*front = (*front + 1) % MAX_QUEUE_SIZE</code>。",
            "先檢查 <code>*front == rear</code>，若不為空則先執行 <code>*front = (*front + 1) % MAX_QUEUE_SIZE</code>，再回傳 <code>queue[*front]</code>。",
            "先執行 <code>*front = (*front + 1) % MAX_QUEUE_SIZE</code>，再檢查 <code>*front == rear</code> 判斷是否為空。",
            "先檢查 <code>(*front + 1) % MAX_QUEUE_SIZE == rear</code>，若不為空則回傳 <code>queue[*front]</code>。"
        ],
        "ans": "B",
        "exp": "【單元2｜中】因 front 指向第一個元素的前一個位置，刪除時須先確認不為空 (*front != rear)，接著將 *front 推進至第一個元素位置，再取出回傳。"
    },
    {
        "q": "若一個環狀佇列不使用「浪費一個陣列空間」的做法，而是改為額外維護一個布林變數 <code>tag</code>（初始 <code>tag = 0</code>，每次 <code>AddQ</code> 成功設為 1，每次 <code>DeleteQ</code> 成功設為 0），且初始 <code>front = 0, rear = 0</code>。在此設計下，判斷佇列已滿的條件為何？",
        "opts": [
            "<code>front == rear && tag == 0</code>",
            "<code>front == rear && tag == 1</code>",
            "<code>(rear + 1) % MAX_QUEUE_SIZE == front && tag == 1</code>",
            "<code>front != rear && tag == 1</code>"
        ],
        "ans": "B",
        "exp": "【單元2｜難】不浪費空間時，空與滿都會出現 front == rear；若剛執行完 AddQ 後導致 front == rear，此時 tag == 1，即可唯一判定為佇列已滿。"
    },
    {
        "q": "已知大小為 7 的環狀佇列（索引 0 至 6，保留一格空間），目前狀態為 <code>front = 5, rear = 3</code>。若連續執行 3 次 <code>DeleteQ()</code> 與 2 次 <code>AddQ()</code>，最終佇列內還剩下多少個元素，且 <code>front</code> 為何？",
        "opts": [
            "剩下 4 個元素，<code>front = 1</code>",
            "剩下 4 個元素，<code>front = 2</code>",
            "剩下 5 個元素，<code>front = 1</code>",
            "剩下 3 個元素，<code>front = 1</code>"
        ],
        "ans": "A",
        "exp": "【單元2｜難】原元素數 = (3 - 5 + 7) % 7 = 5 個。執行 3 次 DeleteQ 後，front = (5 + 3) % 7 = 1，元素剩 5 - 3 = 2 個；再執行 2 次 AddQ，元素變為 2 + 2 = 4 個，front 仍為 1。"
    },
    {
        "q": "若要使用兩個初始皆為空的堆疊 S1 與 S2 來模擬一個佇列 (Queue) 的 <code>AddQ</code> 與 <code>DeleteQ</code> 操作（僅能使用標準的 Push、Pop、IsEmpty），當執行 <code>DeleteQ</code> 時若 S2 為空，必須將 S1 的所有元素逐一 Pop 出並 Push 進 S2，再從 S2 Pop 出一個元素。假設依序執行：AddQ(1), AddQ(2), AddQ(3), DeleteQ(), AddQ(4), DeleteQ()。請問在第二次 <code>DeleteQ()</code> 執行完畢後，S1 與 S2 中各自剩餘哪些元素？",
        "opts": [
            "S1 剩 [4]，S2 剩 [3]",
            "S1 剩 [3, 4]，S2 為空",
            "S1 為空，S2 剩 [4, 3]",
            "S1 剩 [4]，S2 為空"
        ],
        "ans": "A",
        "exp": "【單元2｜難】AddQ(1,2,3)→S1=[1,2,3], S2=[]；第一次 DeleteQ() 將 S1 倒入 S2 得 [3,2,1] 並彈出 1，此時 S1=[], S2=[3,2]；AddQ(4)→S1=[4], S2=[3,2]；第二次 DeleteQ() 直接從 S2 彈出 2，故 S1 剩 [4]，S2 剩 [3]。"
    },
    {
        "q": "在大小為 <code>MAX_QUEUE_SIZE = 5</code> 的線性佇列（非環狀，初始 <code>front = -1, rear = -1</code>）中，依序執行：AddQ(10), AddQ(20), DeleteQ(), AddQ(30), DeleteQ(), AddQ(40), AddQ(50)。此時若再嘗試呼叫 <code>AddQ(60)</code>，下列敘述何者正確？",
        "opts": [
            "60 會成功存入 <code>queue[0]</code>，且 <code>rear</code> 變為 0。",
            "60 會成功存入 <code>queue[1]</code>，因為前面已經刪除過兩個元素。",
            "會觸發 <code>queue_full()</code> 條件（因為 <code>rear == 4</code>），儘管陣列索引 0 與 1 目前為空閒狀態。",
            "會發生記憶體區段錯誤 (Segmentation Fault)，因為寫入 <code>queue[5]</code>。"
        ],
        "ans": "C",
        "exp": "【單元2｜難】線性佇列每次 AddQ 皆將 rear 加 1，加入 10,20,30,40,50 後 rear 已達 4 (MAX_QUEUE_SIZE - 1)，雖然 DeleteQ 兩次使 front 變為 1（索引 0, 1 空出），但仍會觸發 queue_full()。"
    },

    # --- 單元 3: A Mazing Problem (12題: 4易 4中 4難) ---
    {
        "q": "在迷宮問題 (A Mazing Problem) 的資料結構設計中，若原始迷宮大小為 m × p（m 列、p 行），為何程式實作時通常會宣告一個大小為 (m + 2) × (p + 2) 的二維陣列 <code>maze</code> 並在外圍填滿 1？",
        "opts": [
            "為了將迷宮的入口座標固定設為 <code>[0][0]</code>，出口座標設為 <code>[m+1][p+1]</code>。",
            "為了避免在檢查八個鄰近方向時，需要額外撰寫判斷陣列邊界越界的條件式。",
            "為了預留兩列與兩行作為系統堆疊 (stack) 儲存歷史路徑的空間。",
            "因為 C 語言的二維陣列索引規定必須從 1 開始配置，無法使用索引 0。"
        ],
        "ans": "B",
        "exp": "【單元3｜易】在外圍加上一圈由 1 組成的障礙牆後，原本位於邊界的格子也會被 1 包圍，因此檢查八個方位時完全不必擔心索引越界，且入口設為 [1][1]、出口為 [m][p]。"
    },
    {
        "q": "在迷宮尋路演算法中，除了表示迷宮地圖的二維陣列 <code>maze</code> 之外，還必須維護一個與迷宮大小相同的二維陣列 <code>mark</code>（初始值皆為 0）。關於 <code>mark</code> 陣列的主要功能，下列敘述何者正確？",
        "opts": [
            "用來記錄從起點走到該位置所需花費的最短步數。",
            "用來記錄該位置下一次應該嘗試移動的方向編號 (0 至 7)。",
            "用來記錄已經走訪檢查過的位置，避免重複進入相同格子而陷入無窮迴圈。",
            "用來儲存迷宮中所有障礙物 (1) 的座標清單。"
        ],
        "ans": "C",
        "exp": "【單元3｜易】mark 陣列用來標記已經到達過的位置，防止演算法在相鄰的 0 之間來回重複走訪而產生無窮迴圈。"
    },
    {
        "q": "依據迷宮問題的八方位移動偏移量表 <code>move[8]</code>（0: N, 1: NE, 2: E, 3: SE, 4: S, 5: SW, 6: W, 7: NW），若目前位置在 <code>maze[row][col]</code>，欲往「西南方 (SW, dir = 5)」移動，其 <code>move[5].vert</code> 與 <code>move[5].horiz</code> 的值分別為何？",
        "opts": [
            "<code>vert = 1, horiz = -1</code>",
            "<code>vert = -1, horiz = 1</code>",
            "<code>vert = 1, horiz = 1</code>",
            "<code>vert = -1, horiz = -1</code>"
        ],
        "ans": "A",
        "exp": "【單元3｜易】在二維陣列座標系中，往南 (S) 代表列索引 row + 1 (vert = 1)，往西 (W) 代表行索引 col - 1 (horiz = -1)，故西南方 (SW) 為 (1, -1)。"
    },
    {
        "q": "對於一個規模為 m 列 × p 行的迷宮，使用堆疊進行路徑搜尋演算法（<code>path</code> 函式）在最差情況下的時間複雜度為何？",
        "opts": [
            "O(m + p)",
            "O(m × p)",
            "O(8<sup>m×p</sup>)",
            "O(log(m × p))"
        ],
        "ans": "B",
        "exp": "【單元3｜易】由於有 mark 陣列確保每個可通行位置最多只會被進入並檢查 8 個方向一次，迷宮內共有 m × p 個位置，故最差時間複雜度為 O(m × p)。A 為常見陷阱（誤將乘寫成加）。"
    },
    {
        "q": "在迷宮搜尋函式 <code>path()</code> 中，當位於 <code>(row, col)</code> 沿著方向 <code>dir</code> 找到一個合法且未走過的新位置 <code>(next_row, next_col)</code> 時，程式在將當前狀態存入堆疊之前，會先執行 <code>position.dir = ++dir; add(&top, position);</code>。請問為何存入堆疊的是 <code>++dir</code> 而不是原本的 <code>dir</code>？",
        "opts": [
            "因為方向 <code>dir</code> 的編號是從 1 到 8，必須先加 1 才能對應陣列索引。",
            "為了確保未來若死路回溯 (backtrack) 彈出此位置時，能直接從「下一個尚未嘗試的方向」繼續搜尋，避免重複走入同一條死路。",
            "因為抵達新位置 <code>(next_row, next_col)</code> 後必須從 <code>dir + 1</code> 方向開始探索。",
            "為了計算從起點到目前位置總共轉彎的次數。"
        ],
        "ans": "B",
        "exp": "【單元3｜中】當前方向 dir 已經走過了，將 ++dir 存入堆疊，代表若未來從死路退回 (row, col) 時，可直接從下一個方向繼續試探，而新位置 (next_row, next_col) 則會將 dir 重設為 0（北方）開始。"
    },
    {
        "q": "在迷宮搜尋演算法中，堆疊元素結構 <code>element</code> 包含三個欄位：<code>row</code>、<code>col</code> 與 <code>dir</code>。當演算法成功抵達出口 <code>(EXIT_ROW, EXIT_COL)</code> 並跳出迴圈準備印出路徑時，請問當時堆疊 <code>stack[0 .. top-1]</code> 內所儲存的內容代表什麼？",
        "opts": [
            "所有在搜尋過程中曾經造訪過（包含走進死路又退回）的全部格子座標。",
            "從入口 <code>(1, 1)</code> 一路通往出口 <code>(EXIT_ROW, EXIT_COL)</code> 的有效路徑座標序列（不含已退出的死路）。",
            "迷宮中所有標記為 1 的障礙物邊界座標。",
            "從出口倒推回入口的最短路徑距離權重。"
        ],
        "ans": "B",
        "exp": "【單元3｜中】凡是走進死路的位置，在其 8 個方向皆試探完畢後會從堆疊中 pop 掉（不再壓回），因此成功抵達出口時，堆疊中保留的正是從入口到出口的有效路徑（再加上當前的 (row, col) 與出口）。"
    },
    {
        "q": "在迷宮問題的空間複雜度分析中，考慮一個「簡單迷宮但包含一條極長蛇形路徑 (Simple maze with a long path)」的 m × p 矩陣（例如奇數列全通、偶數列僅最左或最右一格可通，形成 S 形蜿蜒通路）。在這種最差情況下，堆疊所需的最大容量約為多少？",
        "opts": [
            "O(m + p)",
            "約 (m × p) / 2（即 O(m × p)）",
            "O(1)",
            "O(log(m × p))"
        ],
        "ans": "B",
        "exp": "【單元3｜中】蛇形長路徑會經過迷宮約一半的格子（⌈m/2⌉ × p 或 m × ⌈p/2⌉）才到達出口，期間所有路徑點都留在堆疊內，故堆疊大小上限約為 mp / 2。"
    },
    {
        "q": "在執行迷宮演算法初始化時，必須先設定 <code>mark[1][1] = 1;</code> 並將入口 <code>(1, 1)</code> 放入堆疊。若忘記執行 <code>mark[1][1] = 1;</code>（仍維持預設值 0），可能會導致什麼結果？",
        "opts": [
            "程式會立刻在第一步判定找不到路徑並結束。",
            "當搜尋從入口出發後，相鄰格子可能會再次走回入口 <code>(1, 1)</code>，導致入口被重複走訪並浪費運算步驟。",
            "陣列索引會發生 <code>mark[-1][-1]</code> 記憶體越界錯誤。",
            "出口位置會自動被覆寫為障礙物 1。"
        ],
        "ans": "B",
        "exp": "【單元3｜中】若 mark[1][1] 仍為 0，從 (1, 1) 走到相鄰可通行格（如 (1, 2)）後，檢查八個方位時會把 (1, 1) 視為「未走過的合法通路」而再度走回入口。"
    },
    {
        "q": "假設迷宮入口位於 <code>(1, 1)</code>，且其周圍相鄰格狀態如下：北方 <code>(0, 1)=1</code>、東北 <code>(0, 2)=1</code>、東方 <code>(1, 2)=1</code>、東南 <code>(2, 2)=0</code>、南方 <code>(2, 1)=0</code>，其餘方向皆為 1（所有 0 的格子 <code>mark</code> 均為 0）。依據標準 <code>path()</code> 演算法（方向 0=N 依序至 7=NW），從 <code>(1, 1)</code> 出發的第一步會移動到哪一個座標，且此時被壓入堆疊頂端的元素 <code>&lt;row, col, dir&gt;</code> 為何？",
        "opts": [
            "移動到 <code>(2, 2)</code>，壓入堆疊 <code>&lt;1, 1, 3&gt;</code>",
            "移動到 <code>(2, 2)</code>，壓入堆疊 <code>&lt;1, 1, 4&gt;</code>",
            "移動到 <code>(2, 1)</code>，壓入堆疊 <code>&lt;1, 1, 5&gt;</code>",
            "移動到 <code>(2, 2)</code>，壓入堆疊 <code>&lt;2, 2, 0&gt;</code>"
        ],
        "ans": "B",
        "exp": "【單元3｜難】方向 0(N), 1(NE), 2(E) 皆為 1（阻礙），第一個遇到可通行的方向是 3(SE)，對應座標為 (1+1, 1+1) = (2, 2)。程式執行 <code>position.dir = ++dir;</code>（3 變為 4）並壓入當前位置 <code>&lt;1, 1, 4&gt;</code>，然後移動至 (2, 2)。"
    },
    {
        "q": "承上題，當演算法成功移動到 <code>(2, 2)</code> 後，發現 <code>(2, 2)</code> 的八個方向除了剛剛走過且已標記的 <code>(1, 1)</code> 外，其餘全部都是牆壁 <code>1</code>（即 <code>(2, 2)</code> 為死路）。接下來演算法會如何運作？",
        "opts": [
            "將 <code>mark[2][2]</code> 重新設回 0，然後從堆疊彈出 <code>&lt;1, 1, 4&gt;</code> 並從方向 4（南方）繼續搜尋。",
            "保持 <code>mark[2][2] = 1</code>，結束內層 <code>while (dir < 8)</code> 迴圈後，從堆疊彈出 <code>&lt;1, 1, 4&gt;</code> 並從方向 4（南方）繼續搜尋。",
            "直接印出 <code>The maze does not have a path</code> 並結束程式。",
            "將 <code>&lt;2, 2, 8&gt;</code> 壓入堆疊後，再從 <code>(1, 1)</code> 的方向 0 重新開始。"
        ],
        "ans": "B",
        "exp": "【單元3｜難】死路 (2, 2) 的 mark 必須維持為 1（避免其他路徑再次走進此死路），內層 dir 試完 0~7 結束後，外層迴圈會 delete(&top) 彈出之前存的 <1, 1, 4>，從 (1, 1) 的方向 4 繼續嘗試。"
    },
    {
        "q": "關於使用堆疊求解的迷宮演算法 <code>path()</code> 所找到的路徑性質，下列敘述何者正確？",
        "opts": [
            "此演算法保證能找到從入口到出口「步數最少」的最短路徑。",
            "此演算法屬於深度優先搜尋 (DFS) 的精神，只要迷宮存在通路就必定能找到一條路徑，但不保證是最短路徑。",
            "若迷宮存在多條通往出口的路徑，此演算法會將所有可能路徑全部印出。",
            "若將移動方向順序從順時針 (0 至 7) 改為逆時針 (7 至 0)，原本有解的迷宮可能會變成無解。"
        ],
        "ans": "B",
        "exp": "【單元3｜難】使用堆疊的尋路演算法本質上為深度優先搜尋 (DFS)，只要有解必能找到一條（不保證最短，最短需用 BFS/佇列），改變方向順序只會影響找到哪一條路徑，不會影響有解/無解的判定。"
    },
    {
        "q": "在迷宮程式 <code>Program 3.8</code> 中，若 <code>(1, 1)</code> 的東方 <code>(1, 2)</code> 就是出口 <code>(EXIT_ROW, EXIT_COL)</code>（即入口一步即達出口），當程式執行 <code>if (next_row == EXIT_ROW && next_col == EXIT_COL) found = TRUE;</code> 並準備印出路徑時，此時 <code>top</code> 的值為何？",
        "opts": [
            "<code>top == -1</code>",
            "<code>top == 0</code>",
            "<code>top == 1</code>",
            "<code>top == 2</code>"
        ],
        "ans": "A",
        "exp": "【單元3｜難】初始時 top = 0 且 stack[0] = (1, 1, 1)；進入外層迴圈第一行便執行 <code>position = delete(&top);</code>，此時 top 變為 -1；接著檢查方向 2(E) 直接命中出口設 found = TRUE，尚未執行 add(&top)，故 top 為 -1（路徑由當前的 row, col 加上 EXIT_ROW, EXIT_COL 印出）。"
    },

    # --- 單元 4: Evaluation of Expressions (15題: 5易 5中 5難) ---
    {
        "q": "編譯器在求值運算式時，通常會先將中序式 (Infix) 轉換為後序式 (Postfix) 再進行計算，其最主要的原因為何？",
        "opts": [
            "後序式可以減少運算元的個數，進而節省一半的記憶體空間。",
            "後序式完全不需要括號，也不需要考慮運算子優先權 (Precedence)，只需從左至右掃描一次搭配堆疊即可求值。",
            "後序式可以直接由 CPU 的硬體暫存器平行執行所有加減乘除，時間複雜度為 O(1)。",
            "因為中序式無法表達含有負號或餘數運算子 (<code>%</code>) 的數學式。"
        ],
        "ans": "B",
        "exp": "【單元4｜易】後序式沒有括號且已隱含運算順序，編譯器由左至右單次掃描即可利用堆疊完成求值。"
    },
    {
        "q": "依據 C 語言的運算子優先權與結合性 (Precedence and Associativity) 規則，在運算式 <code>x = a / b - c + d * e - a * c</code> 中，若給定 <code>a = 4, b = 2, c = 2, d = 3, e = 3</code>，則變數 <code>x</code> 的最終計算結果為何？",
        "opts": [
            "1",
            "8",
            "9",
            "-2"
        ],
        "ans": "A",
        "exp": "【單元4｜易】乘除優先於加減且均為左結合：((4 / 2) - 2) + (3 * 3) - (4 * 2) = (2 - 2) + 9 - 8 = 1。"
    },
    {
        "q": "將中序運算式 <code>(1 + 2) * 7</code> 轉換為後序運算式 (Postfix)，下列結果何者正確？",
        "opts": [
            "<code>1 2 7 + *</code>",
            "<code>1 2 + 7 *</code>",
            "<code>* + 1 2 7</code>",
            "<code>1 + 2 * 7</code>"
        ],
        "ans": "B",
        "exp": "【單元4｜易】括號內的 1 + 2 先轉為 1 2 +，再與後方的 * 7 結合為 1 2 + 7 *。"
    },
    {
        "q": "在計算後序運算式 <code>eval()</code> 的演算法中，當由左至右掃描到一個二元運算子（例如減號 <code>-</code> 或除號 <code>/</code>）時，會從堆疊連續彈出兩個運算元，假設第一次彈出存入 <code>op2</code>，第二次彈出存入 <code>op1</code>。則執行減法時應計算下列哪一個式子？",
        "opts": [
            "<code>op2 - op1</code>",
            "<code>op1 - op2</code>",
            "<code>-op1 - op2</code>",
            "<code>op1 + op2</code>"
        ],
        "ans": "B",
        "exp": "【單元4｜易】先推入堆疊的是左運算元 (op1)，後推入的是右運算元 (op2)，因堆疊後進先出，第一次 pop 出來的是右運算元 op2，第二次 pop 出來的是左運算元 op1，故計算 op1 - op2。"
    },
    {
        "q": "使用堆疊將一個長度為 n 個 token 的中序運算式轉換為後序運算式（<code>postfix()</code> 函式），其整體時間複雜度為何？",
        "opts": [
            "O(1)",
            "O(log n)",
            "Θ(n)",
            "Θ(n<sup>2</sup>)"
        ],
        "ans": "C",
        "exp": "【單元4｜易】每個 token（運算元、運算子、括號）最多只會被推入堆疊一次與彈出堆疊一次，總操作次數與 n 成線性關係，故時間複雜度為 Θ(n)。"
    },
    {
        "q": "在中序轉後序的 <code>postfix()</code> 演算法中，左括號 <code>(</code> 具有「堆疊內優先權 (isp)」與「堆疊外優先權 (icp)」兩種不同的優先權設計。關於左括號 <code>(</code> 的 <code>isp</code> 與 <code>icp</code> 關係，下列敘述何者正確？",
        "opts": [
            "<code>icp('(')</code> 非常小（例如 0），而 <code>isp('(')</code> 非常大（例如 20）。",
            "<code>icp('(')</code> 非常大（例如 20），而 <code>isp('(')</code> 非常小（例如 0）。",
            "<code>icp('(')</code> 與 <code>isp('(')</code> 必須完全相等，且等於乘除運算子的優先權。",
            "左括號 <code>(</code> 永遠不會被推入堆疊中，因此不需要定義 <code>isp('(')</code>。"
        ],
        "ans": "B",
        "exp": "【單元4｜中】左括號在堆疊外時優先權最高（icp=20），才能直接壓入堆疊而不彈出任何先前運算子；一旦進入堆疊後，其優先權變為最低（isp=0），這樣後續括號內的運算子才不會把左括號彈出，直到遇到右括號 ')' 為止。"
    },
    {
        "q": "欲將中序式 <code>a * b / c</code> 轉換為後序式，下列轉換結果何者正確？",
        "opts": [
            "<code>a b c * /</code>",
            "<code>a b c / *</code>",
            "<code>a b * c /</code>",
            "<code>* / a b c</code>"
        ],
        "ans": "C",
        "exp": "【單元4｜中】乘法 * 與除法 / 優先權相同且為左結合 (left-to-right)，因此 isp('*') >= icp('/') 成立，先計算 a * b 得 a b *，再與 / c 結合得 a b * c /。"
    },
    {
        "q": "利用堆疊求值後序運算式 <code>6 2 / 3 - 4 2 * +</code> 時，在掃描到減號 <code>-</code> 並完成該步減法運算後，堆疊中由底端到頂端的內容為何？",
        "opts": [
            "僅剩一個元素：<code>0</code>",
            "兩個元素：<code>3, 3</code>",
            "僅剩一個元素：<code>3</code>",
            "三個元素：<code>6, 2, 3</code>"
        ],
        "ans": "A",
        "exp": "【單元4｜中】追蹤過程：Push 6 → Push 2 → 遇 '/' 計算 6/2=3 推入 [3] → Push 3 得 [3, 3] → 遇 '-' 計算 3-3=0 推入 [0]，此時堆疊內僅剩 0。"
    },
    {
        "q": "在中序轉後序演算法 <code>postfix()</code> 開始執行前，會先將 <code>eos</code>（End of String 符號）放入 <code>stack[0]</code> 並設 <code>top = 0</code>。請問預先放入 <code>eos</code> 的主要目的為何？",
        "opts": [
            "用來記錄輸入字串中運算元的總個數。",
            "作為堆疊底部的哨兵 (sentinel)，其 <code>isp(eos)</code> 設為最小（例如 0），可避免比較優先權時堆疊空掉發生越界錯誤，並作為最後清空堆疊的終止標記。",
            "用來取代右括號 <code>)</code> 的配對功能。",
            "用來標示負號為一元運算子 (unary minus)。"
        ],
        "ans": "B",
        "exp": "【單元4｜中】eos 作為哨兵放在 stack[0]，其 isp 最小（0），保證內層 while(isp(stack[top]) >= icp(token)) 不會越過 stack[0]，且掃描結束後可一路 pop 直到遇見 eos 為止。"
    },
    {
        "q": "將中序運算式 <code>a / b - c + d * e - a * c</code> 轉換為後序運算式，下列結果何者正確？",
        "opts": [
            "<code>a b / c - d e * + a c * -</code>",
            "<code>a b / c d e * + - a c * -</code>",
            "<code>a b c - / d e * a c * - +</code>",
            "<code>a b / c - d e * a c * - +</code>"
        ],
        "ans": "A",
        "exp": "【單元4｜中】依優先權與左結合加括號為 (((a / b) - c) + (d * e)) - (a * c)，轉為後序即為 a b / c - d e * + a c * -。"
    },
    {
        "q": "將中序運算式 <code>(a / (b - c + d)) * (e - a) * c</code> 轉換為後序運算式，下列結果何者正確？",
        "opts": [
            "<code>a b c - d + / e a - * c *</code>",
            "<code>a b c d + - / e a - c * *</code>",
            "<code>a b c - d + / e a - c * *</code>",
            "<code>a b c - + d / e a * - c *</code>"
        ],
        "ans": "A",
        "exp": "【單元4｜難】b - c + d 左結合轉為 b c - d +；接著 a / (...) 轉為 a b c - d + /；再乘以 (e - a) 得 a b c - d + / e a - *；最後乘以 c 得 a b c - d + / e a - * c *。"
    },
    {
        "q": "假設我們要擴充中序轉後序的 <code>isp</code> 與 <code>icp</code> 表格，以支援「右結合 (right-associative)」的次方運算子 <code>^</code>（其優先權高於乘除 <code>* /</code>，但低於左括號 <code>(</code>）。若已知乘除的 <code>isp = icp = 13</code>，則次方運算子 <code>^</code> 的 <code>isp</code> 與 <code>icp</code> 應如何設定才能正確反映右結合性？",
        "opts": [
            "<code>isp('^') = 14</code>，<code>icp('^') = 14</code>",
            "<code>isp('^') = 14</code>，<code>icp('^') = 15</code>",
            "<code>isp('^') = 15</code>，<code>icp('^') = 14</code>",
            "<code>isp('^') = 12</code>，<code>icp('^') = 14</code>"
        ],
        "ans": "B",
        "exp": "【單元4｜難】右結合運算子（如 a ^ b ^ c 應先算 b ^ c）在堆疊外遇到堆疊內同級的 '^' 時不可將其彈出，故必須設定 icp('^') > isp('^')（例如 isp=14, icp=15）。"
    },
    {
        "q": "對後序運算式 <code>8 2 3 ^ / 2 3 * + 5 1 * -</code> 求值（其中 <code>^</code> 代表次方運算，例如 <code>2 3 ^ = 8</code>），請問最終計算結果為何？",
        "opts": [
            "2",
            "13",
            "21",
            "-4"
        ],
        "ans": "A",
        "exp": "【單元4｜難】逐步求值：2 3 ^ = 8 → 8 / 8 = 1 → 2 3 * = 6 → 1 + 6 = 7 → 5 1 * = 5 → 7 - 5 = 2。"
    },
    {
        "q": "在將中序運算式 <code>A + B * (C - D / E) - F</code> 轉換為後序運算式的過程中（堆疊初始已有 <code>eos</code>），當掃描剛處理完運算元 <code>E</code>、尚未讀取右括號 <code>)</code> 的那一瞬間，運算子堆疊中由底端 (<code>stack[0]</code>) 到頂端 (<code>stack[top]</code>) 依序儲存了哪些符號？",
        "opts": [
            "<code>eos, +, *, (, -, /</code>",
            "<code>eos, +, *, (, /</code>",
            "<code>eos, +, *, -</code>",
            "<code>eos, -, /</code>"
        ],
        "ans": "A",
        "exp": "【單元4｜難】掃描順序：'+' 入棧 → '*' 入棧（優先權高於'+'）→ '(' 入棧（icp最高）→ '-' 入棧（isp('(')=0）→ '/' 入棧（優先權高於'-'），故堆疊由底至頂為 eos, +, *, (, -, /。"
    },
    {
        "q": "在 C 語言的運算子優先權表中（參考 Harbison and Steele 表格），關於「一元負號 (unary minus, 如 <code>-x</code>)」與「二元減號 (binary subtract, 如 <code>a - b</code>)」的優先權與結合性比較，下列敘述何者正確？",
        "opts": [
            "兩者優先權完全相同，且均為左結合 (left-to-right)。",
            "一元負號的優先權高於乘除與二元減號，且一元負號為右結合 (right-to-left)，而二元減號為左結合。",
            "二元減號的優先權高於一元負號，且兩者均為右結合。",
            "一元負號與二元減號在詞法分析 (<code>get_token</code>) 階段不需區分，使用相同的 token 處理即可。"
        ],
        "ans": "B",
        "exp": "【單元4｜難】C 語言中一元正負號位於 Precedence 15（right-to-left），高於乘除（13）與二元加減（12, left-to-right），且在 <code>get_token</code> 階段必須依前一個 token 區分一元與二元運算子。"
    }
]

multi_questions = [
    # --- 單元 1: Stack ADT & Dynamic Arrays (4題: 2易 1中 1難) ---
    {
        "q": "關於「堆疊 (Stack)」的抽象資料型別 (ADT) 與基本特性，下列敘述哪些正確？",
        "opts": [
            "堆疊是一種後進先出 (Last-In-First-Out, LIFO) 的有序串列。",
            "所有的加入 (Add) 與刪除 (Delete) 操作都發生在堆疊的同一端，稱為「top」。",
            "依序將 A, B, C, D, E 加入堆疊後，第一個被刪除的元素會是 E。",
            "在陣列實作中，若初始設 <code>top = -1</code>，則判斷堆疊為空的條件為 <code>top == 0</code>。",
            "函式呼叫時的活動紀錄 (activation record) 或堆疊框架 (stack frame) 是系統堆疊的典型應用。"
        ],
        "ans": "ABCE",
        "exp": "【單元1｜易】A、B、C、E 皆為堆疊核心定義與應用。D 錯誤，若初始 top = -1，空堆疊條件應為 top < 0（或 top == -1）。"
    },
    {
        "q": "在 C 語言中使用靜態一維陣列 <code>element stack[MAX_STACK_SIZE];</code> 實作堆疊（初始 <code>top = -1</code>），關於其 <code>add</code> 與 <code>delete</code> 函式的邊界檢查與指標操作，下列敘述哪些正確？",
        "opts": [
            "在執行 <code>add</code> 前，應檢查 <code>*top >= MAX_STACK_SIZE - 1</code> 以判斷堆疊是否已滿。",
            "在執行 <code>add</code> 加入元素時，使用 <code>stack[++*top] = item;</code> 會先將 <code>*top</code> 加 1 再寫入陣列。",
            "在執行 <code>delete</code> 前，應檢查 <code>*top == -1</code> 以判斷堆疊是否為空。",
            "在執行 <code>delete</code> 刪除元素時，使用 <code>return stack[--(*top)];</code> 可以正確回傳並移除頂端元素。",
            "若連續呼叫 <code>add</code> 超過 <code>MAX_STACK_SIZE</code> 次且中間無刪除，會觸發 <code>stack_full()</code> 錯誤處理。"
        ],
        "ans": "ABCE",
        "exp": "【單元1｜易】A、B、C、E 皆正確。D 為操作順序陷阱，應使用後置遞減 <code>stack[(*top)--]</code>，若用前置遞減會先減 1 而回傳錯誤位置。"
    },
    {
        "q": "關於使用「動態陣列 (Dynamic Arrays)」實作堆疊（初始 <code>capacity = 1, top = -1</code>，滿時以 <code>2 * capacity</code> 擴充）的機制與效能特性，下列敘述哪些正確？",
        "opts": [
            "此實作解決了靜態陣列必須在編譯時期固定最大容量 <code>MAX_STACK_SIZE</code> 的限制。",
            "判斷動態陣列堆疊已滿的條件為 <code>top >= capacity - 1</code>。",
            "每次觸發 <code>stackFull()</code> 擴充容量時，<code>capacity</code> 會變為原來的兩倍，並透過 <code>REALLOC</code> 保留原有元素。",
            "從空堆疊開始執行 n 次連續 <code>add</code> 操作時，單次 <code>add</code> 的最差時間複雜度為 O(1)。",
            "從空堆疊開始執行 n 次連續 <code>add</code> 操作時，總時間複雜度為 O(n)，故攤銷 (amortized) 每次操作成本為 O(1)。"
        ],
        "ans": "ABCE",
        "exp": "【單元1｜中】D 為複雜度陷阱：單次 add 在觸發 REALLOC 搬移資料時最差時間複雜度為 O(n)，但攤銷後每次為 O(1)。其餘 A、B、C、E 均正確。"
    },
    {
        "q": "假設有一個初始為空的堆疊 S，與輸入序列 1, 2, 3, 4, 5（必須依 1 到 5 的順序進入堆疊，但 Push 與 Pop 可任意交錯執行），關於透過堆疊 S 所能產生的輸出序列（依 Pop 出先後順序），下列哪些序列是合法可產生的？",
        "opts": [
            "<code>1, 2, 3, 4, 5</code>",
            "<code>3, 4, 2, 1, 5</code>",
            "<code>4, 5, 3, 1, 2</code>",
            "<code>2, 5, 4, 3, 1</code>",
            "<code>5, 4, 3, 2, 1</code>"
        ],
        "ans": "ABDE",
        "exp": "【單元1｜難】C 不可能：若先彈出 4 再彈出 5，表示 1, 2, 3 均在堆疊中且由頂至底為 3, 2, 1，因此 3 彈出後必須先彈出 2 才能彈出 1，不可能出現 1 在 2 之前。"
    },

    # --- 單元 2: Queue ADT & Circular Queue (5題: 2易 2中 1難) ---
    {
        "q": "關於「佇列 (Queue)」的抽象資料型別 (ADT) 與基本操作，下列敘述哪些正確？",
        "opts": [
            "佇列是一種先進先出 (First-In-First-Out, FIFO) 的有序串列。",
            "佇列的加入 (AddQ) 操作發生在「rear」端，刪除 (DeleteQ) 操作發生在「front」端。",
            "依序將 A, B, C, D, E 加入佇列後，第一個被刪除的元素會是 A。",
            "作業系統中的工作排程 (Job scheduling) 常使用佇列來管理等待執行的工作。",
            "在線性陣列實作中，若初始 <code>front = -1, rear = -1</code>，則加入第一個元素後 <code>front</code> 會變為 0。"
        ],
        "ans": "ABCD",
        "exp": "【單元2｜易】A、B、C、D 皆正確。E 為指標陷阱：front 指向第一個元素的前一個位置，加入元素僅會更新 rear = 0，front 仍維持 -1（直到執行 DeleteQ 才會遞增）。"
    },
    {
        "q": "比較以一維陣列實作的「線性佇列 (Sequential Queue)」與「環狀佇列 (Circular Queue)」，下列敘述哪些正確？",
        "opts": [
            "在線性佇列中，隨著工作不斷加入與刪除，整個佇列會逐漸向陣列右端移動。",
            "在線性佇列中，當 <code>rear == MAX_QUEUE_SIZE - 1</code> 時，即使陣列左側仍有可用空間，仍必須花費 O(MAX_QUEUE_SIZE) 時間向左搬移資料才能繼續加入元素。",
            "環狀佇列利用模數運算 <code>% MAX_QUEUE_SIZE</code> 讓陣列首尾相接，使加入與刪除操作皆可在 O(1) 時間內完成，不需搬移資料。",
            "在保留一格空白的環狀佇列實作中，最多可同時存放 <code>MAX_QUEUE_SIZE</code> 個元素。",
            "在保留一格空白的環狀佇列實作中，<code>front</code> 變數通常指向第一個元素逆時針方向的前一個位置。"
        ],
        "ans": "ABCE",
        "exp": "【單元2｜易】D 為邊界陷阱：保留一格空白以區分空與滿，故最多只能存放 MAX_QUEUE_SIZE - 1 個元素。其餘 A、B、C、E 均正確。"
    },
    {
        "q": "在大小為 <code>MAX_QUEUE_SIZE</code> 的環狀佇列實作中（<code>front</code> 指向第一個元素逆時針方向的前一個位置，初始 <code>front = 0, rear = 0</code>），下列關於邊界條件與指標更新的敘述哪些正確？",
        "opts": [
            "判斷環狀佇列為空的條件是 <code>front == rear</code>。",
            "判斷環狀佇列已滿的條件是 <code>(rear + 1) % MAX_QUEUE_SIZE == front</code>。",
            "執行 <code>AddQ</code> 加入新元素時，若佇列未滿，<code>rear</code> 的新位置為 <code>(*rear + 1) % MAX_QUEUE_SIZE</code>。",
            "執行 <code>DeleteQ</code> 刪除元素時，若佇列不為空，應先回傳 <code>queue[*front]</code>，再更新 <code>*front = (*front + 1) % MAX_QUEUE_SIZE</code>。",
            "若在 <code>AddQ</code> 中先更新了 <code>*rear = (*rear + 1) % MAX_QUEUE_SIZE</code> 後才發現 <code>front == *rear</code>（已滿），則必須將 <code>*rear</code> 退回原本位置。"
        ],
        "ans": "ABCE",
        "exp": "【單元2｜中】D 為操作順序陷阱：因 front 指向首元素前一個位置，刪除時必須「先」推進 *front 再回傳 queue[*front]。其餘 A、B、C、E 均正確。"
    },
    {
        "q": "假設有一個大小為 <code>MAX_QUEUE_SIZE = 5</code> 的環狀佇列（索引 0 至 4，保留一格空間），初始狀態為 <code>front = 0, rear = 0</code>。依序執行：AddQ(10), AddQ(20), AddQ(30), AddQ(40), DeleteQ(), DeleteQ(), AddQ(50), AddQ(60)。下列關於此過程的敘述哪些正確？",
        "opts": [
            "在加入 40 之後，佇列已達滿載狀態（共 4 個元素），此時 <code>front = 0, rear = 4</code>。",
            "在執行兩次 <code>DeleteQ()</code> 之後，10 與 20 被移除，此時 <code>front = 2, rear = 4</code>。",
            "加入 50 時，<code>rear</code> 會循環更新為 <code>0</code>，並將 50 存入 <code>queue[0]</code>。",
            "加入 60 時，<code>rear</code> 會更新為 <code>1</code>，並將 60 存入 <code>queue[1]</code>，此時佇列再次已滿。",
            "若在加入 60 後再嘗試呼叫 <code>AddQ(70)</code>，因為 <code>(1 + 1) % 5 == 2</code>（等於 <code>front</code>），會觸發 <code>queue_full()</code>。"
        ],
        "ans": "ABCDE",
        "exp": "【單元2｜中】五個敘述完整且精確描述了該環狀佇列從空→滿→刪除兩筆→環繞加入兩筆→再次滿載的完整狀態演變。"
    },
    {
        "q": "考慮一個長度為 N 的環狀佇列，若我們「不」保留一格空白空間，而是改用一個整數變數 <code>count</code>（初始為 0）來記錄目前佇列內的元素個數（每次成功 <code>AddQ</code> 則 <code>count++</code>，每次成功 <code>DeleteQ</code> 則 <code>count--</code>），且初始 <code>front = 0, rear = 0</code>。在此設計下，下列敘述哪些正確？",
        "opts": [
            "此佇列最多可同時儲存 <code>N</code> 個元素，不會浪費任何陣列空間。",
            "判斷佇列為空的條件可寫為 <code>count == 0</code>（此時必定 <code>front == rear</code>）。",
            "判斷佇列已滿的條件可寫為 <code>count == N</code>（此時必定 <code>front == rear</code>）。",
            "僅憑比較 <code>front</code> 與 <code>rear</code> 的相對大小或是否相等，已足以區分佇列是空還是滿。",
            "每次 <code>AddQ</code> 與 <code>DeleteQ</code> 的時間複雜度依然維持為 O(1)。"
        ],
        "ans": "ABCE",
        "exp": "【單元2｜難】D 為對照陷阱：不保留空間時，空佇列與滿佇列都會出現 front == rear，單靠比較 front 與 rear 無法區分，必須搭配額外變數 count（或 tag）。"
    },

    # --- 單元 3: A Mazing Problem (5題: 1易 2中 2難) ---
    {
        "q": "關於使用堆疊求解「迷宮問題 (A Mazing Problem)」的資料表示法與基礎設計，下列敘述哪些正確？",
        "opts": [
            "迷宮地圖通常以二維陣列表示，其中 <code>0</code> 代表可通行路徑 (through path)，<code>1</code> 代表障礙物 (blocked path)。",
            "為了避免在判斷八個移動方向時檢查陣列邊界條件，可將 m × p 的迷宮四周加上一圈 <code>1</code>，形成 (m + 2) × (p + 2) 的陣列。",
            "加上外圍邊界後，迷宮的入口座標固定位於 <code>[1][1]</code>，出口座標位於 <code>[m][p]</code>。",
            "演算法需維護一個與迷宮同大小的 <code>mark</code> 陣列，用來記錄已經走過的位置，以避免陷入無窮迴圈。",
            "對於 m × p 的迷宮，此尋路演算法的最差時間複雜度為 O(m + p)。"
        ],
        "ans": "ABCD",
        "exp": "【單元3｜易】E 為複雜度陷阱：最差情況下可能走遍迷宮中所有格子，時間複雜度為 O(m × p)，而非 O(m + p)。其餘 A、B、C、D 均正確。"
    },
    {
        "q": "在迷宮問題的八方位移動結構 <code>offsets move[8]</code> 中（編號 0:N, 1:NE, 2:E, 3:SE, 4:S, 5:SW, 6:W, 7:NW），下列各方向對應的 <code>(vert, horiz)</code> 偏移量哪些正確？",
        "opts": [
            "東方 (<code>dir = 2</code>)：<code>(0, 1)</code>",
            "東南方 (<code>dir = 3</code>)：<code>(1, 1)</code>",
            "西方 (<code>dir = 6</code>)：<code>(0, -1)</code>",
            "西北方 (<code>dir = 7</code>)：<code>(-1, -1)</code>",
            "北方 (<code>dir = 0</code>)：<code>(1, 0)</code>"
        ],
        "ans": "ABCD",
        "exp": "【單元3｜中】E 為成對誤置陷阱：在陣列列索引中，往北 (N) 是列號減少，故 move[0].vert 應為 -1，move[0].horiz 為 0；(1, 0) 是南方 (S, dir=4)。"
    },
    {
        "q": "關於迷宮搜尋函式 <code>path()</code> 在執行過程中的堆疊操作與回溯 (Backtracking) 機制，下列敘述哪些正確？",
        "opts": [
            "堆疊中每個元素儲存三個資訊：列座標 <code>row</code>、行座標 <code>col</code>，以及下一個要嘗試的移動方向 <code>dir</code>。",
            "當從 <code>(row, col)</code> 沿方向 <code>dir</code> 成功踏入未走過的 <code>(next_row, next_col)</code> 時，會先將 <code>mark[next_row][next_col]</code> 設為 1。",
            "在移動到新位置前，會將 <code>&lt;row, col, dir + 1&gt;</code> 壓入堆疊，以便未來若遇死路退回時能直接嘗試下一個方向。",
            "到達新位置 <code>(next_row, next_col)</code> 後，會將搜尋方向 <code>dir</code> 重設為 <code>0</code>（北方），從頭依序檢查八個方位。",
            "當某個位置的所有 8 個方向均無法通行（遇死路）時，必須將該位置的 <code>mark</code> 陣列值重新清除為 0。"
        ],
        "ans": "ABCD",
        "exp": "【單元3｜中】E 為邊界/定義陷阱：走進死路的格子其 mark 必須保持為 1，若清除為 0 會導致其他分支再次走進同一條死路造成重複搜尋甚至無窮迴圈。"
    },
    {
        "q": "關於迷宮尋路演算法的時間與空間複雜度分析，下列敘述哪些正確？",
        "opts": [
            "最差情況下的計算時間複雜度為 O(m × p)，其中 m 與 p 分別為迷宮的列數與行數。",
            "因為每個位置最多有 8 個鄰居，最差情況下的時間複雜度為 O(8<sup>m×p</sup>)。",
            "在具有極長蛇形單一通路的簡單迷宮中，堆疊所需的最大空間約為 (m × p) / 2（即 O(m × p)）。",
            "<code>maze</code> 與 <code>mark</code> 兩個二維陣列各自佔用 O(m × p) 的空間複雜度。",
            "若堆疊容量 <code>MAX_STACK_SIZE</code> 設得太小，在深層蛇形迷宮中可能會發生堆疊溢位 (stack overflow)。"
        ],
        "ans": "ACDE",
        "exp": "【單元3｜難】B 為複雜度陷阱：因 mark 陣列防止重複走訪，每個格子最多只會被處理與檢查 8 個方向一次，常數 8 省略後時間複雜度為 O(m × p)，絕非指數級 O(8<sup>mp</sup>)。"
    },
    {
        "q": "假設迷宮大小為 3 × 3（加上邊界為 5 × 5，入口 <code>(1, 1)</code>，出口 <code>(3, 3)</code>），其內部 3 × 3 區域配置如下：第 1 列為 <code>0 1 0</code>、第 2 列為 <code>0 0 1</code>、第 3 列為 <code>1 0 0</code>。依據標準 <code>path()</code> 演算法（方向 0=N 依序至 7=NW），下列追蹤過程敘述哪些正確？",
        "opts": [
            "從入口 <code>(1, 1)</code> 檢查方向 0(N), 1(NE), 2(E) 皆為 1（阻礙），方向 3(SE) 為 <code>(2, 2)</code> 且為 0，故第一步移動到 <code>(2, 2)</code>。",
            "在移動到 <code>(2, 2)</code> 時，壓入堆疊頂端的紀錄為 <code>&lt;1, 1, 4&gt;</code>。",
            "抵達 <code>(2, 2)</code> 後，從方向 0(N) 開始檢查，發現方向 1(NE) 的 <code>(1, 3)</code> 為 0 且未走過，因此會先走進 <code>(1, 3)</code>。",
            "進入 <code>(1, 3)</code> 後發現其周圍（除已標記的 <code>(2, 2)</code> 外）全為 1，因此會從堆疊彈出 <code>&lt;2, 2, 2&gt;</code> 並繼續搜尋。",
            "回到 <code>(2, 2)</code> 後，依序檢查方向 2(E) 為 1（阻礙），方向 3(SE) 為 <code>(3, 3)</code>，直接命中出口並結束搜尋。"
        ],
        "ans": "ABCDE",
        "exp": "【單元3｜難】追蹤完全吻合：1.(1,1)在dir=3(SE)走到(2,2)，壓入<1,1,4>；2.(2,2)在dir=1(NE)走到(1,3)，壓入<2,2,2>；3.(1,3)為死路退回，彈出<2,2,2>；4.(2,2)試dir=2(E)阻礙，試dir=3(SE)命中出口(3,3)。"
    },

    # --- 單元 4: Evaluation of Expressions (6題: 2易 2中 2難) ---
    {
        "q": "關於運算式 (Expressions) 的「中序表示法 (Infix)」與「後序表示法 (Postfix)」，下列敘述哪些正確？",
        "opts": [
            "在中序表示法中，二元運算子位於兩個運算元之間，通常需要括號與運算子優先權規則來決定計算順序。",
            "在後序表示法中，運算子位於其對應的運算元之後，且完全不需要使用括號。",
            "將中序運算式轉換為後序運算式時，所有運算元 (operands) 出現的相對順序保持完全不變。",
            "編譯器對後序運算式求值時，需從右至左掃描字串並搭配佇列 (Queue) 進行運算。",
            "中序式 <code>2 + 3 * 4</code> 轉換為後序式後為 <code>2 3 4 * +</code>。"
        ],
        "ans": "ABCE",
        "exp": "【單元4｜易】D 為對照陷阱：後序式求值是由「左至右」掃描，並搭配「堆疊 (Stack)」進行運算，而非由右至左搭配佇列。其餘 A、B、C、E 均正確。"
    },
    {
        "q": "關於 C 語言運算子優先權與結合性規則（<code>a = 4, b = 2, c = 2, d = 3, e = 3</code>），下列運算式與其求值結果哪些正確？",
        "opts": [
            "<code>a / b - c + d * e - a * c</code> 的結果為 <code>1</code>。",
            "<code>((a / (b - c + d)) * (e - a) * c)</code> 的整數除法結果為 <code>-2</code>（浮點數約 <code>-2.6666...</code>）。",
            "在 C 語言中，乘法 <code>*</code>、除法 <code>/</code> 與取餘數 <code>%</code> 具有相同的優先權，且結合性均為由左至右 (left-to-right)。",
            "在 C 語言中，邏輯 AND (<code>&&</code>) 與邏輯 OR (<code>||</code>) 具有完全相同的優先權。",
            "在 C 語言中，指派運算子（如 <code>=</code>, <code>+=</code>, <code>-=</code>）的結合性為由右至左 (right-to-left)。"
        ],
        "ans": "ABCE",
        "exp": "【單元4｜易】D 錯誤：在 C 語言中邏輯 AND (&&，Precedence 5) 的優先權高於邏輯 OR (||，Precedence 4)。其餘 A、B、C、E 均符合 C 語言規範與投影片範例。"
    },
    {
        "q": "關於使用堆疊將中序運算式轉換為後序運算式（<code>postfix()</code> 函式）的演算法機制，下列敘述哪些正確？",
        "opts": [
            "若掃描到的 token 為運算元 (operand)，會直接輸出，不需推入堆疊。",
            "若掃描到的 token 為右括號 <code>)</code>，會持續從堆疊彈出並輸出運算子，直到遇見左括號 <code>(</code> 為止，且該左括號會被彈出丟棄而不輸出。",
            "左括號 <code>(</code> 的堆疊外優先權 <code>icp('(')</code> 設為最高，但進入堆疊後的堆疊內優先權 <code>isp('(')</code> 設為最低。",
            "若掃描到一般運算子（如 <code>+</code>, <code>*</code>），只要堆疊頂端運算子的 <code>isp</code> 小於或等於當前 token 的 <code>icp</code>，就持續彈出堆疊頂端運算子。",
            "演算法在堆疊底部預先放入 <code>eos</code> 符號作為哨兵，其 <code>isp(eos)</code> 設為最低值（例如 0）。"
        ],
        "ans": "ABCE",
        "exp": "【單元4｜中】D 為方向/比較符號陷阱：應為當 <code>isp(stack[top]) >= icp(token)</code>（堆疊頂端優先權「大於或等於」當前 token）時才持續彈出，而非小於或等於。"
    },
    {
        "q": "下列中序運算式 (Infix) 與其對應後序運算式 (Postfix) 的配對中，哪些是完全正確的？",
        "opts": [
            "中序：<code>6 / 2 - 3 + 4 * 2</code> ➔ 後序：<code>6 2 / 3 - 4 2 * +</code>",
            "中序：<code>a + b * c</code> ➔ 後序：<code>a b c * +</code>",
            "中序：<code>(a + b) * (c - d)</code> ➔ 後序：<code>a b + c d - *</code>",
            "中序：<code>a - b - c</code> ➔ 後序：<code>a b c - -</code>",
            "中序：<code>a * (b + c) / d</code> ➔ 後序：<code>a b c + * d /</code>"
        ],
        "ans": "ABCE",
        "exp": "【單元4｜中】D 為結合性陷阱：減法為左結合，a - b - c 等同 (a - b) - c，轉為後序應為 <code>a b - c -</code>；而 <code>a b c - -</code> 代表 a - (b - c)。"
    },
    {
        "q": "在後序運算式求值演算法 <code>eval()</code> 中（假設運算元為單一字元數字 <code>'0'</code> 至 <code>'9'</code>），下列關於實作細節與堆疊變化的敘述哪些正確？",
        "opts": [
            "讀入字元數字 <code>symbol</code> 時，會透過 <code>symbol - '0'</code> 將 ASCII 字元轉換為對應的整數數值後推入堆疊。",
            "當遇到二元運算子時，先執行 <code>op2 = delete(&top);</code> 再執行 <code>op1 = delete(&top);</code>，進行 <code>op1 / op2</code> 或 <code>op1 % op2</code> 運算。",
            "執行求值 <code>6 2 / 3 - 4 2 * +</code> 的過程中，堆疊內同時儲存的元素個數最多為 3 個。",
            "當掃描到字串結尾標記 <code>eos</code> (<code>'\\0'</code>) 並跳出迴圈後，最終計算結果可透過 <code>delete(&top)</code> 從堆疊頂端取出。",
            "此演算法的時間複雜度為 Θ(n)，其中 n 為後序運算式中的 token 總數。"
        ],
        "ans": "ABCDE",
        "exp": "【單元4｜難】五項敘述皆完全符合 Program 3.9/3.10 的實作邏輯與複雜度分析：6, 2 推入(2個)→3→3, 3(2個)→0→0, 4, 2(3個)→0, 8→8，堆疊最大深度確實為 3 個。"
    },
    {
        "q": "將中序運算式 <code>A * (B + C * D) - E / (F - G)</code> 轉換為後序運算式，關於轉換過程與最終結果，下列敘述哪些正確？",
        "opts": [
            "最終轉換得到的後序運算式為 <code>A B C D * + * E F G - / -</code>。",
            "在處理第一個括號 <code>(B + C * D)</code> 時，<code>*</code> 會先於 <code>+</code> 被彈出並輸出。",
            "在掃描到右括號 <code>)</code>（位於 D 之後）時，堆疊中的 <code>*</code> 與 <code>+</code> 會依序被彈出，接著左括號 <code>(</code> 被彈出丟棄，此時堆疊頂端露出先前存入的 <code>*</code>（位於 A 之後）。",
            "當掃描到減號 <code>-</code>（位於第一個右括號之後）時，因為堆疊頂端為 <code>*</code>（<code>isp('*') >= icp('-')</code>），會先將該 <code>*</code> 彈出輸出，再將 <code>-</code> 推入堆疊。",
            "在掃描完最後一個右括號 <code>)</code>（位於 G 之後）並處理完括號內的 <code>-</code> 后，堆疊內由底至頂仍留有 <code>eos, -, /</code>，需在迴圈結束後全數彈出。"
        ],
        "ans": "ABCDE",
        "exp": "【單元4｜難】追蹤所有步驟皆完全正確：A * (B + C * D) 轉為 A B C D * + *，遇 '-' 彈出 '*' 並推入 '-'，接著 E / (F - G) 轉為 E F G - /，最後輸出 '-' 得 A B C D * + * E F G - / -。"
    }
]

essay_questions = [
    # --- 單元 1: Stack ADT & Dynamic Arrays (6題: 2易 2中 2難) ---
    {
        "q": "請定義「堆疊 (Stack)」抽象資料型別 (ADT)，說明其資料存取原則、所有操作發生的一端名稱，並寫出其五個標準核心操作（<code>CreateS</code>、<code>IsFull</code>、<code>IsEmpty</code>、<code>Add</code>、<code>Delete</code>）的規格與功能。",
        "extra": ""
    },
    {
        "q": "請說明作業系統或編譯器在執行「函式呼叫 (Function Call)」時，如何利用系統堆疊 (System Stack) 管理活動紀錄 (Activation Record / Stack Frame)。請畫出文字示意圖並說明 <code>main</code> 呼叫函式 <code>a1</code> 前後，框架指標 <code>fp</code>、返回位址 (return address) 與區域變數的變化。",
        "extra": ""
    },
    {
        "q": "請以 C 語言撰寫使用靜態一維陣列 <code>element stack[MAX_STACK_SIZE];</code>（初始 <code>int top = -1;</code>）實作堆疊的完整 <code>add</code> 與 <code>delete</code> 函式，並說明為何 <code>add</code> 必須使用前置遞增 <code>++*top</code>，而 <code>delete</code> 必須使用後置遞減 <code>(*top)--</code>。",
        "extra": ""
    },
    {
        "q": "以下為使用動態陣列實作堆疊擴充的 C 語言片段，請追蹤並回答問題：",
        "extra": "<pre class=\"code-block\">int capacity = 1;\nint top = -1;\nvoid stackFull() {\n    REALLOC(stack, 2 * capacity * sizeof(*stack));\n    capacity *= 2;\n}</pre>若從空堆疊開始依序執行 10 次 <code>add</code> 操作（中間無 <code>delete</code>），請列出每一次觸發 <code>stackFull()</code> 是在第幾個元素加入時、擴充前後的 <code>capacity</code> 變化，並推導 n 次連續 <code>add</code> 操作的總時間複雜度與攤銷 (amortized) 時間複雜度。"
    },
    {
        "q": "已知費氏數列遞迴定義為：<code>F(0) = 0</code>、<code>F(1) = 1</code>，且當 <code>n ≥ 2</code> 時 <code>F(n) = F(n - 1) + F(n - 2)</code>。請計算 <code>F(4)</code> 的值，並依序繪製或條列出執行 <code>F(4)</code> 過程中，系統堆疊 (System Stack) 內函式呼叫壓入 (Push) 與返回彈出 (Pop) 的完整變化過程。",
        "extra": ""
    },
    {
        "q": "假設有一個初始為空的堆疊，並依序提供輸入元素 <code>1, 2, 3, 4</code>（必須依 1→2→3→4 的順序進入堆疊，但 Push 與 Pop 操作可任意交錯）。請判斷輸出序列 <code>3, 1, 2, 4</code> 是否合法可產生？若可產生請寫出操作步驟；若不可產生請詳細說明原因，並進一步列出以 <code>1, 2, 3</code> 為輸入時所有合法的輸出排列組合。",
        "extra": ""
    },

    # --- 單元 2: Queue ADT & Circular Queue (7題: 2易 3中 2難) ---
    {
        "q": "請定義「佇列 (Queue)」抽象資料型別 (ADT)，說明其資料存取原則、加入與刪除分別發生的端點名稱，並舉出一個作業系統中的實際應用場景。",
        "extra": ""
    },
    {
        "q": "請說明使用一維陣列 <code>queue[MAX_QUEUE_SIZE]</code> 實作「線性佇列 (Sequential Queue)」（初始 <code>front = -1, rear = -1</code>）時所面臨的主要效能缺陷，並分析當發生假性溢位 (<code>rear == MAX_QUEUE_SIZE - 1</code> 但 <code>front > -1</code>) 時，執行資料左移復原的最差時間複雜度。",
        "extra": ""
    },
    {
        "q": "請追蹤以下線性佇列（<code>MAX_QUEUE_SIZE = 4</code>，初始 <code>front = -1, rear = -1</code>）的操作序列，並以表格列出每一步操作後的 <code>front</code>、<code>rear</code> 值以及陣列 <code>Q[0]</code> 至 <code>Q[3]</code> 的內容：",
        "extra": "操作序列：<br>1. AddQ(J1)<br>2. AddQ(J2)<br>3. AddQ(J3)<br>4. DeleteQ()<br>5. DeleteQ()<br>6. AddQ(J4)"
    },
    {
        "q": "請比較「線性佇列 (Sequential Queue)」與「環狀佇列 (Circular Queue)」的實作差異，並寫出環狀佇列（<code>front</code> 指向首元素逆時針前一個位置，保留一格空白）的 <code>addq</code> 與 <code>deleteq</code> 完整 C 語言程式碼。",
        "extra": ""
    },
    {
        "q": "在保留一格空白空間的環狀佇列實作中（陣列大小為 <code>MAX_QUEUE_SIZE</code>，初始 <code>front = 0, rear = 0</code>），請說明為何必須刻意浪費一個陣列空間？若不浪費該空間，請提出兩種不同的修改方法，並分別寫出其「佇列為空」與「佇列已滿」的判斷條件式。",
        "extra": ""
    },
    {
        "q": "假設有一個大小為 <code>MAX_QUEUE_SIZE = 6</code> 的環狀佇列（索引 0 至 5，保留一格空白，初始 <code>front = 0, rear = 0</code>）。請逐步追蹤以下操作序列，列出每一步的 <code>front</code>、<code>rear</code> 數值以及目前佇列內的有效元素個數：",
        "extra": "操作序列：<br>1. 依序加入 A, B, C, D<br>2. 連續刪除 2 次<br>3. 依序加入 E, F, G<br>4. 嘗試加入 H（請說明會發生什麼狀況）<br>5. 刪除 1 次後再加入 H"
    },
    {
        "q": "請設計如何僅使用兩個初始為空的堆疊 <code>S1</code> 與 <code>S2</code>（僅能呼叫標準堆疊操作 <code>Push</code>、<code>Pop</code>、<code>IsEmpty</code>）來實作一個完整的佇列 (Queue) ADT，包含 <code>AddQ</code> 與 <code>DeleteQ</code> 演算法，並分析在連續執行 n 次操作下，<code>AddQ</code> 與 <code>DeleteQ</code> 的最差時間複雜度與攤銷 (amortized) 時間複雜度。",
        "extra": ""
    },

    # --- 單元 3: A Mazing Problem (8題: 3易 3中 2難) ---
    {
        "q": "在迷宮問題 (A Mazing Problem) 中，若原始迷宮為 m 列 × p 行，請說明為何程式實作時要將迷宮擴充為 (m + 2) × (p + 2) 的二維陣列並在四周填滿 <code>1</code>？同時請說明除了 <code>maze</code> 陣列外，為何還必須額外宣告一個同大小的 <code>mark</code> 二維陣列？",
        "extra": ""
    },
    {
        "q": "請繪製迷宮問題的八方位移動偏移量表 <code>move[8]</code>（包含方向名稱 N, NE, E, SE, S, SW, W, NW、方向編號 0 至 7、<code>vert</code> 偏移量與 <code>horiz</code> 偏移量），並寫出由目前座標 <code>(row, col)</code> 計算下一個位置 <code>(next_row, next_col)</code> 的公式。",
        "extra": ""
    },
    {
        "q": "請推導迷宮尋路演算法（<code>path()</code> 函式）在一個 m × p 迷宮中的最差時間複雜度與最差空間複雜度，並舉例說明在何種迷宮地形結構下會達到堆疊空間的最差情況。",
        "extra": ""
    },
    {
        "q": "閱讀以下迷宮尋路演算法的核心 C 語言片段，請說明當找到合法未走過的下一格 <code>(next_row, next_col)</code> 時，各行程式碼的執行意義，特別是為何要執行 <code>position.dir = ++dir;</code> 並將 <code>dir</code> 重設為 <code>0</code>？",
        "extra": "<pre class=\"code-block\">else if (!maze[next_row][next_col] && !mark[next_row][next_col]) {\n    mark[next_row][next_col] = 1;\n    position.row = row; position.col = col;\n    position.dir = ++dir;\n    add(&top, position);\n    row = next_row; col = next_col; dir = 0;\n}</pre>"
    },
    {
        "q": "在迷宮搜尋過程中，若演算法走入一條死路（即目前所在格子 <code>(row, col)</code> 的 8 個方向均已試完且無法前進），請詳細說明程式如何利用堆疊進行回溯 (Backtracking)，以及此時該死路格子在 <code>mark</code> 陣列中的數值應維持為 1 還是重設為 0，並解釋原因。",
        "extra": ""
    },
    {
        "q": "某位學生在撰寫迷宮程式 <code>path()</code> 時，不小心遺漏了初始化的 <code>mark[1][1] = 1;</code> 敘述，且同時將壓入堆疊時的 <code>position.dir = ++dir;</code> 誤寫為 <code>position.dir = dir;</code>。請分別分析這兩個程式錯誤會對迷宮搜尋造成什麼具體異常行為？",
        "extra": ""
    },
    {
        "q": "給定一個 4 × 4 的迷宮（已加上外圍邊界形成 6 × 6 陣列 <code>maze[0..5][0..5]</code>，入口為 <code>(1, 1)</code>，出口為 <code>(4, 4)</code>），其內容如下表所示。請依據標準 <code>path()</code> 演算法（方向 0=N 依序至 7=NW），逐步追蹤從入口走到出口的過程，寫出每一步堆疊 <code>stack</code> 的 Push/Pop 變化與最終找到的路徑座標序列。",
        "extra": "<table class=\"data-table\"><tr><th>row \\ col</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><th>0</th><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><th>1</th><td>1</td><td>0 (入)</td><td>1</td><td>0</td><td>0</td><td>1</td></tr><tr><th>2</th><td>1</td><td>0</td><td>0</td><td>1</td><td>0</td><td>1</td></tr><tr><th>3</th><td>1</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td></tr><tr><th>4</th><td>1</td><td>0</td><td>0</td><td>0</td><td>0 (出)</td><td>1</td></tr><tr><th>5</th><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>"
    },
    {
        "q": "使用堆疊 (Stack) 實作的迷宮搜尋演算法屬於深度優先搜尋 (DFS)，它能找到一條通行路徑但不保證步數最少。若題目要求「必須找出從入口 <code>(1, 1)</code> 到出口 <code>(m, p)</code> 步數最少的最短路徑」，請說明應改用哪一種資料結構取代堆疊，並簡述如何記錄與還原該條最短路徑的座標序列。",
        "extra": ""
    },

    # --- 單元 4: Evaluation of Expressions (9題: 3易 3中 3難) ---
    {
        "q": "請說明「中序表示法 (Infix)」與「後序表示法 (Postfix)」的定義與差異，並解釋為何編譯器在計算運算式數值時，傾向先將中序式轉換為後序式再行求值？",
        "extra": ""
    },
    {
        "q": "請將下列三個中序運算式轉換為後序運算式（直接寫出最終後序結果即可）：<br>(1) <code>2 + 3 * 4</code><br>(2) <code>a * b + 5</code><br>(3) <code>(1 + 2) * 7</code>",
        "extra": ""
    },
    {
        "q": "請使用堆疊追蹤後序運算式 <code>6 2 / 3 - 4 2 * +</code> 的求值過程，以表格列出每讀入一個 token 後堆疊由底端到頂端的內容變化，並寫出最終結果。",
        "extra": ""
    },
    {
        "q": "在中序轉後序演算法 <code>postfix()</code> 中，為何左括號 <code>(</code> 需要區分「堆疊外優先權 <code>icp</code>」與「堆疊內優先權 <code>isp</code>」，且設定 <code>icp('(')</code> 非常大而 <code>isp('(')</code> 非常小？同時請說明在堆疊底部預先放入 <code>eos</code> 的作用。",
        "extra": ""
    },
    {
        "q": "請利用堆疊將中序運算式 <code>6 / 2 - 3 + 4 * 2</code> 轉換為後序運算式，要求逐步列出每掃描一個 token 時，運算子堆疊（由底端至頂端，含 <code>eos</code>）的狀態與當前已輸出的後序字串。",
        "extra": ""
    },
    {
        "q": "請將下列較複雜的中序運算式轉換為後序運算式，並寫出轉換過程中的關鍵步驟：<br>(1) <code>(a / (b - c + d)) * (e - a) * c</code><br>(2) <code>a / b - c + d * e - a * c</code>",
        "extra": ""
    },
    {
        "q": "以下為後序運算式求值函式 <code>eval()</code> 的 C 語言程式碼片段，請找出並解釋其中隱藏的兩個邏輯與運算錯誤，並寫出修正後的正確程式碼：",
        "extra": "<pre class=\"code-block\">while (token != eos) {\n    if (token == operand)\n        add(&top, symbol);\n    else {\n        op1 = delete(&top);\n        op2 = delete(&top);\n        switch (token) {\n            case minus: add(&top, op1 - op2); break;\n            case divide: add(&top, op1 / op2); break;\n        }\n    }\n    token = get_token(&symbol, &n);\n}</pre>"
    },
    {
        "q": "若要在現有的中序轉後序演算法 <code>postfix()</code> 中新增支援「右結合 (right-associative)」的指數運算子 <code>^</code>（其優先權高於 <code>* / %</code>，低於左括號 <code>(</code>），請說明應如何設定 <code>isp('^')</code> 與 <code>icp('^')</code> 的數值關係，並以 <code>a ^ b ^ c * d</code> 為例，逐步追蹤其轉換為後序式的堆疊變化與輸出結果。",
        "extra": ""
    },
    {
        "q": "請證明使用堆疊將長度為 n 個 token 的中序運算式轉換為後序運算式（<code>postfix()</code> 函式）的時間複雜度為 Θ(n)。若輸入運算式包含多層巢狀括號（例如 <code>((((a + b) * c) - d) / e)</code>），內層的 <code>while</code> 迴圈會一次彈出多個運算子，請解釋為何整體時間複雜度仍然不會變成 Θ(n<sup>2</sup>)。",
        "extra": ""
    }
]

assert len(single_questions) == 50, f"Single count: {len(single_questions)}"
assert len(multi_questions) == 20, f"Multi count: {len(multi_questions)}"
assert len(essay_questions) == 30, f"Essay count: {len(essay_questions)}"

html_out = html_template.replace("__SINGLE_JSON__", json.dumps(single_questions, ensure_ascii=False))
html_out = html_out.replace("__MULTI_JSON__", json.dumps(multi_questions, ensure_ascii=False))
html_out = html_out.replace("__ESSAY_JSON__", json.dumps(essay_questions, ensure_ascii=False))

with open("Data_Structures_Ch3_Stacks_and_Queues_Exam.html", "w", encoding="utf-8") as f:
    f.write(html_out)

print("HTML generated successfully. Size:", len(html_out))


```

```text
HTML generated successfully. Size: 61979


```

Your HTML exam file is ready


已依照你的設定、分配表與 `資料結構口水文件.html` 的語言風格，針對 `Stack-Queue.pdf`（Chapter 3: Stacks and Queues）完成 **100 題單一 HTML 作答考卷**（無外部依賴、無個資、數學式全採 HTML 標籤與 Unicode 呈現）。

### 考卷功能與規格摘要

* **題型與配分**：單選題 50 題 × 1 分（50 分）＋ 多選題 20 題 × 2 分（40 分，每錯一選項扣 0.4 分）＋ 申論題 30 題 × 5 分（150 分），滿分 240 分。


* **交卷批改與複製**：
* 點擊「交卷」後，單選與多選題自動批改並顯示得分、你的答案、正確答案與解析，同時鎖定選項。
* 申論題轉為唯讀作答呈現，並顯示「📎 一鍵複製申論作答」與「📋 一鍵複製全部題目與作答」按鈕，方便直接貼給 AI 批閱。





---

### 教師參考解答與批改提示（丙、申論題）

以下提供 30 題申論題的參考解答與給分重點（單選與多選的答案與解析已內嵌於 HTML 考卷中，交卷後自動顯示）：

1. **（5%）Stack ADT 定義與操作**【單元 1｜易】
* **參考解答**：堆疊 (Stack) 是一種後進先出 (LIFO) 的有限有序串列，所有加入與刪除均在頂端 (`top`) 進行。五個核心操作：(1) `CreateS(max_stack_size)`：建立最大容量為 `max_stack_size` 的空堆疊；(2) `IsFull(stack, max_stack_size)`：若元素個數等於 `max_stack_size` 回傳 TRUE，否則 FALSE；(3) `IsEmpty(stack)`：若為空堆疊回傳 TRUE，否則 FALSE；(4) `Add(stack, item)`：若滿則觸發 `stack_full`，否則將 `item` 插入 `top` 端；(5) `Delete(stack)`：若空回傳錯誤，否則移除並回傳 `top` 端元素。


* **批改提示**：LIFO 與操作端點（1 分）；五個操作名稱與功能正確（4 分）。


2. **（5%）系統堆疊與函式呼叫活動紀錄 (Stack Frame)**【單元 1｜易】
* **參考解答**：當 `main` 呼叫 `a1` 時，系統在堆疊頂端壓入 `a1` 的活動紀錄 (stack frame)，內容包含返回位址 (`return address`)、前一個框架指標 (`old frame pointer`) 以及區域變數 (`local variables`)；同時框架指標 `fp` 由原本指向 `main` 的框架上移至指向 `a1` 的框架。當 `a1` 結束返回時，彈出其框架並依 `old frame pointer` 恢復 `fp` 指向 `main`。


* **批改提示**：正確說明 `fp` 移動、儲存 `return address`、`old frame pointer` 與區域變數（5 分）。


3. **（5%）靜態陣列堆疊 `add` 與 `delete` 實作**【單元 1｜易】
* **參考解答**：
* `add`：檢查 `if (*top >= MAX_STACK_SIZE - 1) { stack_full(); return; } stack[++*top] = item;`


* `delete`：檢查 `if (*top == -1) return stack_empty(); return stack[(*top)--];`


* **原因**：`top` 指向目前頂端元素（空時為 -1），故新增時須先遞增 `top` 再寫入 (`++*top`)；刪除時須先取出目前 `stack[*top]` 再遞減指標 (`(*top)--`)。




* **批改提示**：兩函式語法與邊界條件正確（3 分）；前置/後置遞增減理由清楚（2 分）。


4. **（5%）動態陣列堆疊擴充追蹤與攤銷分析**【單元 1｜中】
* **參考解答**：
* **擴充時機**：第 2 個元素加入時（cap: 1→2）、第 3 個元素加入時（cap: 2→4）、第 5 個元素加入時（cap: 4→8）、第 9 個元素加入時（cap: 8→16），共觸發 4 次。


* **複雜度推導**：設 n = 2k，複製元素總數為 1 + 2 + 4 + … + 2k-1 = n − 1，加上 n 次本身寫入，總時間為 O(n)，攤銷每次 `add` 操作為 O(n) / n = O(1)。


* **批改提示**：4 次觸發時機與容量變化（3 分）；總時間 O(n) 與攤銷 O(1) 推導（2 分）。


5. **（5%）費氏數列 `F(4)` 遞迴與堆疊變化追蹤**【單元 1｜中】
* **參考解答**：`F(4) = 3`。呼叫順序與堆疊深度變化：Push `F(4)` → Push `F(3)` → Push `F(2)` → Push `F(1)`(回傳1, Pop) → Push `F(0)`(回傳0, Pop) → `F(2)`得1(Pop) → Push `F(1)`(回傳1, Pop) → `F(3)`得2(Pop) → Push `F(2)` → Push `F(1)`(回傳1, Pop) → Push `F(0)`(回傳0, Pop) → `F(2)`得1(Pop) → `F(4)`得 2 + 1 = 3(Pop)。


* **批改提示**：算出 `F(4) = 3`（1 分）；正確呈現 DFS 呼叫樹的壓入與彈出順序（4 分）。


6. **（5%）堆疊合法輸出序列判斷與列舉**【單元 1｜難】
* **參考解答**：
* `3, 1, 2, 4` **不合法**。因為第一個輸出為 3，代表 1, 2, 3 均已依序 Push 入堆疊，此時堆疊由頂至底為 3, 2, 1；彈出 3 後堆疊頂端為 2，不可能越過 2 先彈出 1。
* 以 `1, 2, 3` 為輸入的所有合法輸出共 5 種（卡特蘭數 C3 = 5）：`1,2,3`、`1,3,2`、`2,1,3`、`2,3,1`、`3,2,1`。


* **批改提示**：正確判斷不合法並給出原因（2.5 分）；完整列出 5 種合法序列（2.5 分）。


7. **（5%）Queue ADT 定義與應用**【單元 2｜易】
* **參考解答**：佇列 (Queue) 是一種先進先出 (FIFO) 的有限有序串列，所有加入 (`AddQ`) 發生在尾端 (`rear`)，所有刪除 (`DeleteQ`) 發生在前端 (`front`)。作業系統中常用於工作排程 (Job scheduling) 或印表機列印佇列管理等待執行的任務。


* **批改提示**：FIFO 定義與 `front`/`rear` 端點正確（3 分）；應用場景說明合理（2 分）。


8. **（5%）線性佇列的假性溢位與搬移複雜度**【單元 2｜易】
* **參考解答**：隨著不斷加入與刪除，整個佇列資料會逐步向陣列右端偏移。當 `rear == MAX_QUEUE_SIZE - 1` 時，即使 `front > -1`（陣列左側仍有空位），程式仍會判定佇列已滿。若要將現存元素全部向左搬移使首元素回到 `queue[0]`，在最差情況下（例如 `front = 0, rear = MAX_QUEUE_SIZE - 1`）需搬移 MAX_QUEUE_SIZE − 1 筆資料，時間複雜度為 O(MAX_QUEUE_SIZE)。


* **批改提示**：說明右移現象與假性溢位（3 分）；最差時間複雜度 O(MAX_QUEUE_SIZE)（2 分）。


9. **（5%）線性佇列操作追蹤表格**【單元 2｜中】
* **參考解答**：
* 初始：`front = -1, rear = -1`, Q = `[ , , , ]`


* 1. AddQ(J1)：`front = -1, rear = 0`, Q = `[J1, , , ]`




* 2. AddQ(J2)：`front = -1, rear = 1`, Q = `[J1, J2, , ]`




* 3. AddQ(J3)：`front = -1, rear = 2`, Q = `[J1, J2, J3, ]`




* 4. DeleteQ()：`front = 0, rear = 2`, Q = `[ , J2, J3, ]`




* 5. DeleteQ()：`front = 1, rear = 2`, Q = `[ , , J3, ]`




* 6. AddQ(J4)：`front = 1, rear = 3`, Q = `[ , , J3, J4]`




* **批改提示**：6 步的 `front`、`rear` 與陣列狀態完全正確（5 分，每錯一步扣 1 分）。


10. **（5%）線性佇列與環狀佇列比較及程式碼**【單元 2｜中】
* **參考解答**：線性佇列因單向遞增導致左側空間無法重用，滿時搬移需 O(n)；環狀佇列透過模數運算 `% MAX_QUEUE_SIZE` 讓陣列首尾相接，加入與刪除皆為 O(1) 且不需搬移資料。


* 程式碼重點：`addq` 中先算 `*rear = (*rear + 1) % MAX_QUEUE_SIZE`，若 `front == *rear` 則復原 `rear` 並報錯，否則 `queue[*rear] = item`；`deleteq` 中若 `*front == rear` 回傳空錯誤，否則 `*front = (*front + 1) % MAX_QUEUE_SIZE; return queue[*front];`。


* **批改提示**：兩者比較（2 分）；`addq`（含滿佇列復原邏輯）與 `deleteq` 程式碼（3 分）。


11. **（5%）環狀佇列保留一格空間原因與替代方案**【單元 2｜中】
* **參考解答**：若不保留一格空間，當元素填滿整個陣列時 `rear` 會追上 `front` 形成 `front == rear`，與空佇列條件完全相同而無法區分。


* **替代方案**：(1) 增設整數變數 `count` 記錄元素個數：空為 `count == 0`，滿為 `count == MAX_QUEUE_SIZE`；(2) 增設布林旗標 `tag`（AddQ 設 1、DeleteQ 設 0）：空為 `front == rear && tag == 0`，滿為 `front == rear && tag == 1`。
* **批改提示**：原因說明（2 分）；兩種替代方案與空/滿判斷式（3 分）。


12. **（5%）環狀佇列操作追蹤（`MAX_QUEUE_SIZE = 6`）**【單元 2｜難】
* **參考解答**：
1. 加入 A, B, C, D：`front = 0, rear = 4`，元素 4 個（位於索引 1~4）。
2. 刪除 2 次：`front = 2, rear = 4`，元素 2 個（C, D 位於索引 3, 4）。
3. 加入 E, F, G：`rear` 依序變為 5 → 0 → 1，最終 `front = 2, rear = 1`，元素 5 個（C, D, E, F, G）。
4. 嘗試加入 H：因 `(rear + 1) % 6 = (1 + 1) % 6 = 2 == front`，觸發 `queue_full()`，加入失敗，`front = 2, rear = 1`，元素仍為 5 個。


5. 刪除 1 次後加入 H：刪除 C 使 `front = 3`，再加入 H 使 `rear = (1 + 1) % 6 = 2`，最終 `front = 3, rear = 2`，元素 5 個。


* **批改提示**：每步驟 1 分，共 5 分。


13. **（5%）雙堆疊模擬佇列演算法與攤銷分析**【單元 2｜難】
* **參考解答**：
* `AddQ(item)`：直接執行 `Push(S1, item)`。
* `DeleteQ()`：若 `IsEmpty(S2)` 為真，則迴圈執行 `while (!IsEmpty(S1)) Push(S2, Pop(S1))`；若此時 `IsEmpty(S2)` 仍為真則回傳佇列為空，否則回傳 `Pop(S2)`。
* **複雜度**：`AddQ` 最差 O(1)；`DeleteQ` 單次最差 O(n)（當 S2 為空且 S1 有 n 個元素需全部倒入 S2），但每個元素一生最多只會被 Push 進 S1 一次、Pop 出 S1 一次、Push 進 S2 一次、Pop 出 S2 一次（共 4 次常數操作），故連續 n 次操作的總時間為 O(n)，攤銷每次操作為 O(1)。


* **批改提示**：演算法設計正確（3 分）；最差與攤銷複雜度分析正確（2 分）。


14. **（5%）迷宮外圍加牆與 `mark` 陣列功能**【單元 3｜易】
* **參考解答**：在外圍加上一圈 `1`（變為 (m+2) × (p+2)），是為了讓原本位於四個邊界上的格子也都有八個合法的鄰居索引，程式檢查八方位時無須額外撰寫邊界越界判斷條件。`mark` 陣列則用來標記已經走訪過的可通行位置（設為 1），避免演算法在相鄰通路間重複來回進入而陷入無窮迴圈。


* **批改提示**：加牆邊界理由（2.5 分）；`mark` 防無窮迴圈理由（2.5 分）。


15. **（5%）迷宮八方位偏移量表 `move[8]` 與公式**【單元 3｜易】
* **參考解答**：0:N(`-1, 0`)、1:NE(`-1, 1`)、2:E(`0, 1`)、3:SE(`1, 1`)、4:S(`1, 0`)、5:SW(`1, -1`)、6:W(`0, -1`)、7:NW(`-1, -1`)。公式：`next_row = row + move[dir].vert; next_col = col + move[dir].horiz;`。


* **批改提示**：8 個方向數值全對（3.5 分）；公式正確（1.5 分）。


16. **（5%）迷宮尋路複雜度與蛇形迷宮分析**【單元 3｜易】
* **參考解答**：因 `mark` 陣列確保每個可通行格子最多只會被進入一次（每次檢查常數 8 個方位），迷宮共有 m × p 格，故最差時間複雜度為 O(m × p)。空間複雜度為 O(m × p)（包含 `maze`、`mark` 與 `stack`）。當迷宮為「蛇形單一長通路」（如奇數列全通、偶數列僅最左或最右一格可通，形成 S 型路徑）時，堆疊需同時保存所有路徑點，最大深度約為 (m × p) / 2。


* **批改提示**：時間與空間複雜度（3 分）；蛇形長路徑構造與約 mp/2 深度（2 分）。


17. **（5%）迷宮搜尋核心程式碼解析**【單元 3｜中】
* **參考解答**：(1) `mark[next_row][next_col] = 1`：標記新位置已走過；(2) `position.dir = ++dir; add(&top, position);`：將目前位置 `(row, col)` 與「下一個待試探方向 `dir + 1`」壓入堆疊，以便未來若前方遇死路退回時，能直接從下一個尚未嘗試的方向繼續探索，而不重複走入當前方向；(3) `row = next_row; col = next_col; dir = 0;`：正式移動至新位置，並將搜尋方向重設為 0（北方），確保新位置完整檢查所有 8 個方位。


* **批改提示**：解釋標記、`++dir` 壓棧（3 分）；解釋移動與 `dir = 0` 重設（2 分）。


18. **（5%）迷宮死路回溯機制與 `mark` 值維護**【單元 3｜中】
* **參考解答**：當某位置 8 個方向均無法通行（`dir` 增至 8 跳出內層迴圈），程式回到外層迴圈並執行 `position = delete(&top)`，從堆疊頂端彈出上一個分岔路口與其下一個待試方向，實現深度優先的回溯。此時死路格子的 `mark` **必須維持為 1**（不可重設為 0），因為該死路已被證實無法通往出口，若設回 0 會使其他分支再次走進這條死路，造成重複運算甚至無窮迴圈。


* **批改提示**：堆疊彈出回溯流程（2.5 分）；`mark` 維持為 1 及其原因（2.5 分）。


19. **（5%）迷宮程式兩項錯誤影響分析**【單元 3｜中】
* **參考解答**：
1. **遺漏 `mark[1][1] = 1**`：入口 `(1, 1)` 維持未標記狀態，當搜尋走到相鄰格子（如 `(1, 2)`）檢查 8 個方位時，會誤把 `(1, 1)` 當成未走過的新通路而再度走回入口，導致多餘走訪與路徑冗餘。
2. **誤寫 `position.dir = dir`（未加 1）**：當從死路回溯彈出 `(row, col)` 時，會再次嘗試剛剛已經走過且失敗的同一個方向 `dir`（雖然因 `mark` 已設為 1 不會真的進入該格，但每次回溯都會多做一次無效方向檢查；若遇未標記狀況則會陷入死循環）。


* **批改提示**：兩項錯誤的異常行為分析各占 2.5 分。


20. **（5%）4 × 4 迷宮追蹤與路徑輸出**【單元 3｜難】
* **參考解答**：
* 初始：Push `<1,1,1>`。
* Pop `<1,1,1>` → 試 dir=1(NE:0,2)=1, 2(E:1,2)=1, 3(SE:2,2)=0 → Push `<1,1,4>`，移至 `(2,2)` (dir=0)。
* 在 `(2,2)` → 試 0(1,2)=1, 1(1,3)=0 → Push `<2,2,2>`，移至 `(1,3)` (dir=0)。
* 在 `(1,3)` → 試 0,1 牆, 2(1,4)=0 → Push `<1,3,3>`，移至 `(1,4)` (dir=0)。
* 在 `(1,4)` → 試 0~3 牆, 4(2,4)=0 → Push `<1,4,5>`，移至 `(2,4)` (dir=0)。
* 在 `(2,4)` → 試 0(1,4)已標記, 1~3 牆, 4(3,4)=0 → Push `<2,4,5>`，移至 `(3,4)` (dir=0)。
* 在 `(3,4)` → 試 0(2,4)已標記, 1~3 牆, 4(4,4)=EXIT → 命中出口！
* **最終路徑座標**：`(1,1) → (2,2) → (1,3) → (1,4) → (2,4) → (3,4) → (4,4)`。


* **批改提示**：堆疊 Push 紀錄完整（3 分）；最終正確路徑座標序列（2 分）。


21. **（5%）求迷宮最短路徑的資料結構改進**【單元 3｜難】
* **參考解答**：應改用**佇列 (Queue)** 取代堆疊，執行廣度優先搜尋 (BFS)，由入口開始逐層向外擴展（步數 0, 1, 2, ...），第一個抵達出口的路徑即保證為步數最少的最短路徑。為了還原路徑，可維護一個同大小的 `parent[m+2][p+2]` 二維陣列（記錄每個首次造訪格子的前驅座標 `(prev_row, prev_col)`），抵達出口後從 `(m, p)` 沿 `parent` 指標一路倒推回 `(1, 1)` 再反轉輸出即可。
* **批改提示**：指出改用 Queue / BFS（2.5 分）；說明前驅座標紀錄與路徑還原方法（2.5 分）。


22. **（5%）Infix 與 Postfix 定義及編譯器選用原因**【單元 4｜易】
* **參考解答**：中序表示法 (Infix) 將二元運算子寫在兩個運算元之間（如 `a + b`），需依賴括號與運算子優先權、結合性規則才能無歧義求值。後序表示法 (Postfix) 將運算子寫在兩個運算元之後（如 `a b +`），運算順序已由位置唯一決定，完全不需括號與優先權判斷，編譯器只需由左至右單次掃描字串搭配一個堆疊即可在 Θ(n) 時間內完成求值。


* **批改提示**：兩者定義（2.5 分）；無括號、無優先權與單次掃描求值優勢（2.5 分）。


23. **（5%）基礎中序轉後序練習**【單元 4｜易】
* **參考解答**：
* (1) `2 3 4 * +`


* (2) `a b * 5 +`


* (3) `1 2 + 7 *`




* **批改提示**：(1) 1.5 分、(2) 1.5 分、(3) 2 分。


24. **（5%）後序求值堆疊追蹤（`6 2 / 3 - 4 2 * +`）**【單元 4｜易】
* **參考解答**：
* 讀 `6`：Stack `[6]`
* 讀 `2`：Stack `[6, 2]`
* 讀 `/`：彈出 2, 6，算 6/2=3，Stack `[3]`
* 讀 `3`：Stack `[3, 3]`
* 讀 `-`：彈出 3, 3，算 3-3=0，Stack `[0]`
* 讀 `4`：Stack `[0, 4]`
* 讀 `2`：Stack `[0, 4, 2]`
* 讀 `*`：彈出 2, 4，算 4*2=8，Stack `[0, 8]`
* 讀 `+`：彈出 8, 0，算 0+8=8，Stack `[8]`
* **最終結果**：`8`。




* **批改提示**：逐步堆疊變化表格（4 分）；最終答案 `8`（1 分）。


25. **（5%）左括號 `icp`/`isp` 與哨兵 `eos` 設計原理**【單元 4｜中】
* **參考解答**：左括號 `(` 在堆疊外時 `icp('(')` 設為最高（如 20），確保掃描到左括號時不會彈出任何堆疊內現有的運算子而直接壓入；一旦進入堆疊後，其 `isp('(')` 降至最低（如 0），讓括號內後續出現的所有運算子都能順利壓入其上方，直到遇見右括號 `)` 才被配對彈出。在堆疊底部預先放入 `eos`（`isp(eos) = 0`）作為哨兵，可保證比較優先權的 `while` 迴圈不會存取到空堆疊越界，並在掃描結束時作為清空堆疊的終止條件。


* **批改提示**：`icp` 與 `isp` 差異原因（3 分）；`eos` 哨兵作用（2 分）。


26. **（5%）中序轉後序逐步追蹤（`6 / 2 - 3 + 4 * 2`）**【單元 4｜中】
* **參考解答**：
* `6`：Stack `[eos]`，輸出 `6`
* `/`：Stack `[eos, /]`，輸出 `6`
* `2`：Stack `[eos, /]`，輸出 `6 2`
* `-`：彈出 `/`，推入 `-`，Stack `[eos, -]`，輸出 `6 2 /`
* `3`：Stack `[eos, -]`，輸出 `6 2 / 3`
* `+`：彈出 `-`，推入 `+`，Stack `[eos, +]`，輸出 `6 2 / 3 -`
* `4`：Stack `[eos, +]`，輸出 `6 2 / 3 - 4`
* `*`：推入 `*`，Stack `[eos, +, *]`，輸出 `6 2 / 3 - 4`
* `2`：Stack `[eos, +, *]`，輸出 `6 2 / 3 - 4 2`
* `eos`：依序彈出 `*` 與 `+`，Stack `[eos]`，最終輸出 `6 2 / 3 - 4 2 * +`。




* **批改提示**：每步堆疊與輸出狀態（4 分）；最終後序式正確（1 分）。


27. **（5%）複雜中序轉後序**【單元 4｜中】
* **參考解答**：
* (1) 內層 `b - c + d` → `b c - d +`；除以 `a` → `a b c - d + /`；乘以 `(e - a)` → `a b c - d + / e a - *`；再乘以 `c` → `a b c - d + / e a - * c *`。


* (2) 依優先權分群 `(((a / b) - c) + (d * e)) - (a * c)` → `a b / c - d e * + a c * -`。




* **批改提示**：兩小題轉換過程與最終答案各占 2.5 分。


28. **（5%）`eval()` 程式碼找錯與修正**【單元 4｜難】
* **參考解答**：
* **錯誤一**：`add(&top, symbol);` 直接將字元 ASCII 碼推入堆疊，應改為 `add(&top, symbol - '0');` 轉成對應整數數值。


* **錯誤二**：彈出順序寫反（`op1 = delete(&top); op2 = delete(&top);`），由於堆疊後進先出，第一次彈出的是右運算元 `op2`，第二次才是左運算元 `op1`，寫反會導致減法與除法結果顛倒（變成 `op2 - op1` 與 `op2 / op1`），應改為先 `op2 = delete(&top);` 再 `op1 = delete(&top);`。




* **批改提示**：指出兩項錯誤原因各 2 分，寫出正確修正碼 1 分。


29. **（5%）右結合運算子 `^` 的 `isp`/`icp` 設定與追蹤**【單元 4｜難】
* **參考解答**：
* **設定原則**：右結合運算子必須滿足 `icp('^') > isp('^')`（例如 `isp('^') = 14, icp('^') = 15`，高於 `* /` 的 13），使後續出現的 `^` 不會彈出堆疊內已有的 `^`。
* **追蹤 `a ^ b ^ c * d**`：`a` 輸出 `a` → 推入第一個 `^` `[eos, ^]` → `b` 輸出 `a b` → 遇第二個 `^`（`isp(14) < icp(15)` 不彈出）推入 `[eos, ^, ^]` → `c` 輸出 `a b c` → 遇 `*`（`isp(14) >= icp(13)`）連續彈出兩個 `^` 並推入 `*` `[eos, *]`，輸出 `a b c ^ ^` → `d` 輸出 `a b c ^ ^ d` → 結束彈出 `*`，最終輸出 `a b c ^ ^ d *`。


* **批改提示**：正確設定 `icp > isp` 與理由（2 分）；完整追蹤並得出 `a b c ^ ^ d *`（3 分）。


30. **（5%）`postfix()` 時間複雜度 Θ(n) 聚合分析證明**【單元 4｜難】
* **參考解答**：輸入字串共有 n 個 token。演算法執行過程中，每個運算元直接輸出（O(1)）；每個運算子與左括號最多只會被 `add`（Push）進入堆疊一次，且最多只會被 `delete`（Pop）彈出堆疊一次；右括號則不入棧，僅觸發彈出操作。即使在多層巢狀括號中，某一次內層 `while` 迴圈可能一次彈出 k 個運算子（花費 O(k) 時間），但這 k 個運算子在後續不可能再次進入堆疊被重複彈出。因此所有內層 `while` 迴圈在整個程式執行期間的總執行次數加總起來絕不會超過 n 次，總時間複雜度為 O(n) + O(n) = Θ(n)。


* **批改提示**：指出每個 token 最多入棧一次、出棧一次（3 分）；以聚合分析 (Aggregate Analysis) 解釋巢狀括號總彈出次數上限為 n（2 分）。