# T15 data_fill 归档清单

归档日期：2026-07-01

## 归档原因

当前 data_fill 主线已经切到 OPC 暴露强度 DID 城市-行业-月份模板。旧广东区县/软件业新设取数表、旧分组口径、早期备份和同步中间记录不再放在工作根目录，统一保留到本目录，避免后续填数时误开旧表。

## 当前工作根目录保留文件

```text
00_当前取数文件说明_20260701.md
OPC暴露强度DID_实验设计.md
OPC暴露强度DID_空取数模板.csv
OPC行业口径_天眼查国标映射_20260628.md
OPC行业篮子_天眼查国标映射_20260628.csv
```

## backups/

```text
OPC暴露强度DID_空取数模板.backup_before_add_digital_content_20260628.csv
OPC暴露强度DID_空取数模板.backup_before_industry_standardization_20260628.csv
OPC暴露强度DID_空取数模板_backup_before_14行业_20260701.csv
```

这些是当前 OPC 表的历史备份，保留以便回滚。

## legacy_software_panel/

```text
README_取数说明.md
README_v2_分组口径_20260626.md
T15_广东区县_软件业新设_取数表_2024-01至2026-05.csv
T15_广东区县_软件业新设_取数表_2024-01至2026-05.backup_20260625_220953.csv
T15_v2_分组口径_软件业新设_取数表_2024-01至2026-05.csv
T15_v2_已有数据迁移审计_2024-01至2026-05.csv
T15_天眼查取数进度_20260625.md
expand_t15_city_panel_20260625.py
```

这些属于旧区县/软件业面板或旧生成脚本。除非明确回到旧广东区县/软件业取数，否则不要使用。

## source_records/

```text
data_orgin/current_missing_cells_深圳_opc_all_20260630.csv
data_orgin/current_missing_cells_深圳_opc_all_after_f42cb1d8_20260630.csv
data_orgin/derived_租赁业_from_租赁业咨询与调查_minus_咨询与调查_20260630.csv
data_orgin/derived_租赁业_sync_report_20260630.json
data_orgin/sync_missing_cells_tianyancha_count_records_2026-06-30_958.csv
data_orgin/sync_report_attachment_f42cb1d8_delete_影视数字_20260630.json
data_orgin/sync_report_tianyancha_count_records_2026-06-30_958.json
data_orgin/tianyancha_count_records_2026-06-30_701.csv
data_orgin/tianyancha_count_records_2026-06-30_958.csv
```

这些是 2026-06-30 同步/附件来源记录。保留审计用途，不作为当前手工填数入口。

## scratch/

```text
1.md
```

空白临时文件。

## 恢复方式

如需恢复某个归档文件，直接从本目录移动回：

```text
/Users/mac/computerscience/23实证选题探索/T15/data_fill/
```

恢复旧区县/软件业表前，先确认当前任务确实不是 OPC 暴露强度 DID 主线。
