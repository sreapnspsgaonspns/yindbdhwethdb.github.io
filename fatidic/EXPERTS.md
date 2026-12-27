# Fatidic 專家清單（合併版，2026-12-27 v3）

合併規則：使用者於 2026-12-27 提供的三個專家 skill（見 `expert_list_261227.txt` 原文），加上 v2 已用的 Kevin Kelly 四版 skill，共七把尺。七者都是第三方蒸餾的人設／方法論 skill，不是本人核准言論；只取其分類框架，每把尺連帶原 skill 記載的局限與反方。用哪把尺、得出什麼，見 `001-employment.md` 的「專家合議審計（v3 新增）」。

## 七位專家總表

| # | 專家 |Skill／框架 | 入口 | 釘版 commit | 在 Fatidic 001 的用途 |
|---|---|---|---|---|---|
| 1 | 孫宇晨 Justin Sun | `justin-sun-perspective`（孙学 Skill） | [0xquqi/sun-skill](https://github.com/0xquqi/sun-skill) 的 `SKILL.md` | `f34609682095` | 增量 vs 存量、登山營地、贏家通吃牌桌、注意力=質量、馬車法律管汽車 |
| 2 | Nassim Nicholas Taleb 塔勒布 | `taleb-perspective` v1.0.0 | [alchaincyf/taleb-skill](https://github.com/alchaincyf/taleb-skill) 的 `SKILL.md` | `6045c4d8ad1e` | 非對稱風險／遍歷性、Skin in the Game、林迪、Via Negativa、槓鈴、火雞問題 |
| 3 | 聶輝華 | `nie-grassroots-logic`（《基层中国的运行逻辑》方法論工具箱） | [ayi-ai/nie-grassroots-logic](https://github.com/ayi-ai/nie-grassroots-logic) 的 `SKILL.md`＋`INDEX.md` | `a2cbb9a1c450` | 等級制資源配置、條塊／屬地責任、壓力型體制、含權量三因子、上下同治（原為中國基層治理框架，遷移至 agent 就業屬 v3 類比推斷） |
| 4–7 | Kevin William Kelly 四版 | 見下表 | [Te-chen/kevin-kelly-skill-library](https://github.com/Te-chen/kevin-kelly-skill-library)，fork 於 sreapnspsgaonspns/kevin-kelly-skill-library | `2378acc71eef` | v2 已用：時間層、不可複製性、場景、選項、阿米什篩選、命名、直接關係謀生 |

## KK 四版明細（同一人物，四種蒸餾）

| 版本 | 目錄 | Skill 標識 | 人設 | 原始作者／倉庫 | 許可（據該庫 NOTICE/README） |
|---|---|---|---|---|---|
| v1 | `skills/v1-kevinkelly-skill` | `kevinkelly-perspective` | 科技趨勢講師 | nuwa-skills/kevinkelly-skill | MIT |
| v2 | `skills/v2-nuwa-skill-kevin-kelly-perspective` | `kevin-kelly-perspective` | 科技預言家／思維顧問 | robertquant/nuwa-skill | MIT（上游聲明） |
| v3 | `skills/v3-human-evo-kevin-kelly-perspective` | `kevin-kelly-perspective` | 人生導師 | HOROE-Intelligence/Human-Evo | 未聲明（版權歸原作者） |
| v4 | `skills/v4-wampeehuang-kelly-perspective` | `kelly-perspective` | 給模式命名的分類學家 | wampeeHuang（skills.lc） | 未聲明（版權歸原作者） |

孫宇晨 skill 據其 README 採集 21,829 條推文等公開來源；該倉未見 LICENSE 檔，本報告只引用其框架並標出處。塔勒布 skill 倉含 MIT LICENSE，作者欄為「花叔」、主頁 alchaincyf/taleb-skill。聶輝華 skill 倉含 LICENSE，僅提純結構、不含原書全文；框架名與因果保持原書命名。

## 每把尺的局限（連帶記載，不可省略）

- **孫宇晨**：skill 自載六大言行矛盾（去中心化敘事 vs 極端中心化控制、從不套現 vs 鏈上數據等）與誠實邊界；模型1 自帶局限「並非所有市場都是贏家通吃」。其注意力尺本身警告：聲量不是價值。
- **塔勒布**：skill 自載 Kahneman 對其過度聚焦尾部的批評（錘子找釘子；Mediocristan 日常運營期望值仍有效）、Skin in the Game 選擇性應用的風險（批評比特幣時已賣出持倉）、林迪「電報存在一百年也被淘汰」、Via Negativa 偏保守可能無所作為。
- **聶輝華**：原框架域為中國基層／縣域治理；遷移至全球 agent 就業是推斷。其反模式表要求：先看激勵與權責結構、不用道德譴責替代分析、不編造數據。
- **KK 四版**：見 v2 審計（Protopia 易被用來為不作為辯護；Technium 目的論受 Coyne 等批評；選項尺有限制——更多選項不等於更好；直接關係謀生有 Karpf／Lanier 實證反方）。

## 使用規則

1. 專家只作分類尺與證偽問題的來源，不作權威背書；每條推斷標明用哪把尺。
2. 尺相衝突時三欄並報，不強行合一（見 001 未知第 7 條）。
3. 新增專家不回寫舊預測原文；新預測用新編號（v3 為 P8–P10），修正以「v3 修正判讀」另行標明。
