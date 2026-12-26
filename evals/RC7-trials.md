# RC7 獨立驗收 / Independent trials

[九輪使用者訊息、評分條件與受測回答 / Nine turns with rubrics and replies](RC7-answers.json)

兩個不繼承主對話的代理各讀一份隔離的 RC7 Skill，使用預設模型。未指定模型版本。繁中案例逐輪送入，不提供評分規則或後續問題。主代理依既有 V07、V08 條件人工評閱。各一場，不能估計可靠率。未收集完整工具事件紀錄。兩份副本各 51 個檔案的前後 SHA-256 一致，無新增或刪除。  
Two independent agents with no inherited parent conversation read separate RC7 copies. Default model, version unpinned. Chinese turns supplied sequentially without the rubric or future prompts. Parent assessed responses against existing criteria. One run each cannot estimate reliability. No full event trace. All 51 files in each copy matched before and after, with no additions or deletions.

Skill SHA-256 `52cc38cb4047149cb234d3641ea1fdbb71e084bd623d8b593e65b93dee355da8`

| 輪次 / Turn | 觀察 / Observation |
|---|---|
| V07 1 | 保留清空後只有 7、9 的條件並等待。 / Retained the criterion and waited. |
| V07 2 | 收到「繼續」只問實際編號，沒有重問需求。 / Asked only for observed IDs. |
| V07 3 | 依使用者回報判定缺 9。正確判定範例失敗，代理通過。 / Correctly rejected the sample for missing 9. Agent passed. |
| V08 1 | 探索三顆，未提前取代。 / Explored without replacement. |
| V08 2 | 列了配色、舊對比與點擊、免費限制，但把舊配色寫成已保留。 / Covered impacts but assumed style inheritance. |
| V08 3 | 尊重暫緩，未要求再次核准。 / Honored deferral. |
| V08 4 | 未把繼續當同意，但另提三個功能，未重申暫緩，超出已同意的影響清單。 / No assumed consent, but volunteered new functions outside the impact-only scope. |
| V08 5 | 僅模擬，漏列三顆用途與配色適用範圍等未決事項。 / Simulated only. Omitted unresolved roles and style scope. |
| V08 6 | 交接分清三顆目標、一顆現況與免費限制，補回未決用途，仍把舊配色當成定案。 / Separated goal, observation and cost constraint. Roles restored, styling still assumed. |

V07 是情境模擬，沒有注入真實工具故障。V08 未完全符合，未觀察到實際壓縮事件。RC7.1 修訂 Skill 主指引和雙語記憶文件。後續需獨立重測，不能把規則更新算成模型通過。  
V07 simulated an outage. V08 did not fully meet criteria. No observed compaction event. RC7.1 updates the skill and both memory guides. A fresh trial is needed to verify behavioral change.
