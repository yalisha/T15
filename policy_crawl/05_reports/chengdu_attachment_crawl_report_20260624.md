# 成都附件追爬结果（2026-06-24）

## 本轮结论

本轮追爬后，成都有 2 条从 `needs_attachment` 升为 `clean`：

| event_id | 地区 | 事件 | 时点 | 场景数 | 状态 | 关键证据 |
|---|---|---|---|---:|---|---|
| T15EVT20260624_026 | 成都高新区 | 成都高新区科技成果应用场景清单（2025年首期） | 2025-03 | 20 | clean | 发布会照片二维码解码到 PDF，PDF 有完整 20 项条目 |
| T15EVT20260624_027 | 四川天府新区 | 2025天府新区兴隆湖区域20个科技创新应用场景清单 | 2025-03 | 20 | clean | 锦观新闻/搜狐长图保留完整 20 项清单，中国日报/人民网/天府发布交叉验证 |

更新后的 clean 表：

- `policy_crawl/04_clean/clean_events_update_20260624_v2_chengdu_crawl.csv`

条目级证据表：

- `policy_crawl/03_intermediate/chengdu_attachment_crawl_items_20260624.csv`

原始材料：

- 高新区 PDF：`policy_crawl/01_raw_pages/chengdu_attachment_hunt_20260624/pdf/chengdu_hightech_20_scenarios_20250312.pdf`
- 高新区二维码照片：`policy_crawl/01_raw_pages/chengdu_attachment_hunt_20260624/hightech_images/scene_list_release.jpg`
- 天府新区长图：`policy_crawl/01_raw_pages/chengdu_attachment_hunt_20260624/tianfu_images/`
- 智慧蓉城全文抽取：`policy_crawl/02_extracted_text/chengdu_attachment_hunt_20260624/chengdu_smart_rongcheng_7_thepaper_text.txt`

## 追爬细节

### 1. 成都高新区 20 项

原页面没有普通附件链接，但发布会照片中央有二维码。二维码解码结果：

`https://qr61.cn/oCLrEI/qbxcmWp`

其 markdown 版本暴露 PDF 直链：

`https://ncstatic.clewm.net/rsrc/2025/0312/22/4ea9ada08a2c3351e8fe671580590f38.pdf`

PDF 标题为《成都高新区科技成果应用场景清单（2025年首期）》，可抽取完整 20 项，字段包括：

- 场景类型；
- 场景名称；
- 场景介绍；
- 合作方式；
- 筹备时间；
- 实施单位；
- 联系方式。

因此满足 clean event 条件，升为 `clean`，`scenario_grade=4`，`procurement_linked=1`。

### 2. 四川天府新区 20 项

中国日报、人民网、天府发布/腾讯等页面确认：

- 2025-03-10 发布；
- 发布主体为四川天府新区；
- 共 20 个应用场景；
- 覆盖人工智能、机器人、低空经济、无人驾驶、智慧交通五类；
- 合作模式包括设备采购租赁、自主合作商业运营、采购解决方案。

锦观新闻/搜狐转载页保留了完整长图，8 张图片覆盖 1-20 项清单。已下载并转成条目级表。

因此升为 `clean`，`scenario_grade=4`，`procurement_linked=1`。

### 3. 成都国资国企 48 项

仍不升 clean。

本轮找到：

- 官方/央企转载页面确认 48 项；
- 低空界页面保留低空经济部分图片；
- 页面给出 Quark 链接：`https://pan.quark.cn/s/46e377149061`，标题为“成都国资国企首批创新场景清单.pdf”。

但目前没有拿到可本地保存和抽取的完整 48 项 PDF，也没有完整条目文本。因此仍为：

`needs_attachment`

可用备注：已找到部分条目与疑似完整 PDF 网盘线索，但不能按 clean treatment 入库。

### 4. 智慧蓉城 7 项

仍不升 clean。

本轮找到成都市发改委官方澎湃号全文，确认：

- 2025-06-13 发布会；
- 发布主体为成都市城市运行和政务服务管理办公室；
- 发布 7 个应用场景；
- 可明确识别的名称包括：
  - 蓉感通事件现场通讯场景；
  - 城运平台暴雨预警影响分析及协同联动场景；
  - 兴趣点（POI）数据服务场景；
  - 智慧蓉城网络安全监测和态势感知；
  - 市政府网站集约化平台网络安全服务；
  - 应用场景测试验证。

问题是：公开正文没有把第 7 项单独命名，且后两项网络安全场景没有展开完整需求。因此按严格口径继续保留：

`needs_attachment`

## 更新后数量

| 指标 | 更新前 | 更新后 |
|---|---:|---:|
| clean events 总数 | 25 | 27 |
| 四川 clean events | 2 | 4 |
| 成都 clean events | 0 | 2 |
| needs_attachment | 10 | 8 |

四川当前 clean event 时点变为：

| 时点 | 地区 | event_id | 事件 |
|---|---|---|---|
| 2024-11 | 绵阳 | T15EVT20260624_008 | 绵阳市新一批人工智能应用场景清单 |
| 2025-03 | 四川天府新区 | T15EVT20260624_027 | 2025天府新区兴隆湖区域20个科技创新应用场景清单 |
| 2025-03 | 成都高新区 | T15EVT20260624_026 | 成都高新区科技成果应用场景清单（2025年首期） |
| 2026-01 | 绵阳 | T15EVT20260624_009 | 绵阳市第十批人工智能应用场景需求清单 |

## 判断

成都不是没招。高新区和天府新区已经能进 clean treatment。

但成都国资 48 项和智慧蓉城 7 项仍不能硬塞：前者缺完整 PDF，后者缺完整 7 项逐条展开。按当前证据，四川线从“只有绵阳”变成“绵阳 + 成都高新区 + 天府新区”，已经比之前好很多。
