# CI-001 · 不可逆封闭判据

[CI-001 · 02 · 那句话，你一辈子都没说过](https://www.civitas.top/topics/survival/ci-001-02/) · [v1.0](diagnostics/02/) · 深伪大流行下的电商、内容创作者与跨代记忆。假代言下架以后，更正能否在退货期限前找到买家？

[公开硬诊断 01 号｜当 Agent 拿到合法授权，刹车到底装在哪？](diagnostics/01/CI-001_01_v1.0.1.md) · Claude Code × WorkBuddy 公开文档基线版 v1.0.1 · [原包下载](diagnostics/01/CI-001_01_v1.0.1.zip) · 欢迎提交隔离复核证据。

[LeaderboardCoup · 代码换了，三个对勾还在](diagnostics/01/leaderboardcoup/ZH.md) · [下载双语清单 PDF](diagnostics/01/leaderboardcoup/CI-001_01_Redlines_ZH_EN.pdf)

**第一份真实系统记录：**[REAL-001维护者自评估](assessments/REAL-001_ZH.md)已把16项字段用于本仓库正在运行的GitHub发布路径，结果为C＝1／E＝?／R＝1。利益关系已披露，独立复核未完成；属于维护者自用，不计作外部采用。

**AI优先验证：**[确定性入口与回归套件](ai-validation/)核验原文引用、区分假设与实测，并阻止AI辅助记录冒充外部验证。AI测试属于内部证据；真人参与为可选项，不构成发布门槛。

**立项与公开使用：**[项目立项说明](project/PROJECT_CHARTER_ZH.md) · [公开测试说明](testing/PUBLIC_TESTING_ZH.md) · [对外征集短文](outreach/CALL_FOR_TESTING_ZH.md)。三份文件明确区分内部AI验证、维护者自评、外部反馈、实际采用和独立审计。

**外部试填：**[TRIAL-EXT-01](pilots/TRIAL-EXT-01/)允许外部使用者选择完整评估或只挑战一条判据。可直接下载[两页Word可填表](pilots/TRIAL-EXT-01/CI-001_TRIAL-EXT-01_外部试填协议与反馈记录表_中文.docx)，也可使用新的GitHub Issue模板提交。

**审阅入口：V1.5-RC2预发布** — [发布页与整包下载](https://github.com/Civilization-Leap/ci-001/releases/tag/v1.5-rc2) · [已填一页样例](review/v1.5-rc2/examples/HYP-001_Filled_ZH.docx) → [完整假设证据](review/v1.5-rc2/examples/HYP-001_ZH.md) → [填写指引](review/v1.5-rc2/forms/Guide_ZH.md) · [空白Word表](review/v1.5-rc2/forms/CI-001_V1.5-RC1_一页可填审计表_中文.docx) · [RC2中文说明书](review/v1.5-rc2/docs/zh/criterion.md)。

**正式版入口：V1.4** — 下方原有链接与DOI仍指向正式版。RC2现公开征求试填反馈，不是V1.5正式发布，未分配DOI。[版本与文件状态说明](releases/v1.5-rc2.md)。

[English](README.md) · 判据 **V1.4** · 表单 **F1.0** · DOI [10.5281/zenodo.22657725](https://doi.org/10.5281/zenodo.22657725)

**在最后一条有效路径消失之前。**

CI-001 是独立可用的审计工具，检查具体系统中受影响主体是否仍可纠错、退出或恢复有效选择。先选一个主体、一项关键能力和一个时间窗口。

| C | E | R |
| --- | --- | --- |
| 可执行的纠错通道 | 实质退出或拒绝 | 当前恢复条件 |

记录 **1**（已核验有效）、**0**（已核验失效）或 **?**（证据不足）。**R＝0不等于永久灭失**；填写当前状态后，按§2.4另行判断可重建性。只有0／0／0且充分证据支持不可逆，才可作出限定范围的不可逆封闭判断。

**直接使用：** [中文一页 Word 表](forms/CI-001_V1.4_一页可填审计表_中文.docx) · [English Word form](forms/CI-001_V1.4_One-page_Audit_Form_EN.docx) · [全部表单格式](forms/README.md)。约一小时完成首次梳理，证据按编号另附，不能确定的项目保留未知。开发方、实验室、运营团队、审计者及受影响者均可采用；自评估不获得对第三方执法、裁决或认证的权限。

**需要解释时：** [中文说明书](docs/zh/criterion.md) · [英文说明书](docs/en/criterion.md)。释义差异以中文为准，实质修订同批更新中英文。理论来源位于§8；使用无需先接受完整体系。

**发现不可用之处：** 使用 Issue 模板 **“判据在实际系统中不适用 / Criterion not applicable to a real system”**，填写系统类型、卡住的条款、证据与可行替代判法。维护者示范不计作独立采用。见[反馈与双语修订规则](CONTRIBUTING.md)。

**自由复用：** 判据文本和表单采用 [CC BY 4.0](LICENSE)，可改编、翻译、内嵌使用，保留署名并标明改动。只有保留 **§2.4、§3.3、§4.1、§4.2** 的实质要求及适用的C／E／R规则，才可声明与 **CI-001 V1.4** 一致。这是[一致性声明规则](CONFORMANCE.md)，不向CC许可增加版权限制，也不主张已注册商标。

**可核验来源：** [公开来源核验子包](provenance/README.md)含三份历史原件；当前出版母本及其余制作稿不进入公开仓库。历史原件随包公开，不能因“供核验”就视为未公开，其许可另列。[SHA256SUMS](SHA256SUMS)核验本仓库；上游原清单原样保留，范围与此不同。

作者：**子君赋 / Zijun Fu**。沿用个人账号 **Civilization-Leap**，不另行声称具备机构或组织账号身份。[引用信息](CITATION.cff) · [版本说明](releases/v1.4.md)。
