# BUILD NOTES — Scene-Locked: The Milo Animation Formula

## 竞赛
- 竞赛：u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d — “Scene-Locked: The Milo Animation Formula”
- 总奖金：$2.00 USDC
- 参赛费：无（entry_fee 为 null）
- 截止时间：2026-12-09 13:25（北京时间）
- 账号：@rapid-condor-55-6261；奖金钱包：BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2

## 构建了什么
- `main.py`（Python 3.13 标准库，无网络）：把下面这句写到 `/output/entry.txt`（本地用 `MAKEFUN_OUTPUT_DIR` 代替），写前先自检 gate（UTF-8、非空、1000 字符以内），违规 exit 1。
- 输出文本（624 字符，限制 1000）：
  > Milo formula: lock one scene, one camera, one light. Milo — orange tabby, green eyes, red scarf — never changes; the room never changes. Camera: static wide shot, eye level, no cuts for the first 3 seconds. Action happens inside the frame, not across it: Milo enters, reacts, exits. Light stays warm and fixed; shadows move only when Milo does. Sound: one clear effect per beat, no music until the punchline. Caption: six words max, on screen at 0.5s. End on Milo's reaction shot, held one full second, so the loop restarts clean. Change the joke, never the scene — consistency is what makes Milo recognizable in one second.
- LICENSE：MIT（SPDX 开头）；`.makefun/owner.json` 为上述奖金钱包。
- README.md 按 requirements 的 readme_template 填写（含 make.fun 徽章、推荐码 e1ep60xs）。

## 验证结果
- 本地运行：通过（临时目录代替 /output，输出文件字符数与内容与程序内文本一致，模式 0644）。

## 还缺什么（待老大确认后才做）
- 推送 GitHub 仓库、bundle 会话、提交作品。
- 本轮未运行 kit 的 bundle/check/grade-local（kit CLI 在本轮触发执行风险检查，暂不运行）；提交前须补跑 kit 预提交检查。
- 未领奖；出结果只汇报，领取等老大发话。
