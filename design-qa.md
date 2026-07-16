**比较目标**

- Source visual truth path: `/Users/shiwei/.codex/generated_images/019f689b-2550-7a92-b2ec-73c28066de8d/exec-79fab216-3cb4-4c9c-876c-1d3c787beee4.png`
- Implementation screenshot path: 不可用；当前环境未提供可连接的浏览器。
- Viewport: 目标为桌面端 1440px 宽视口。
- State: 首页默认浅色状态。

**Findings**

- [P1] 缺少浏览器渲染截图对照
  Location: 首页全页。
  Evidence: `npm run docs:build` 已通过，但浏览器运行时返回“没有可用浏览器”，无法取得实现截图并与选定视觉稿合成比较。
  Impact: 不能以实际渲染结果确认字体回退、插画裁切、首屏比例及移动端断点。
  Fix: 在具备浏览器的环境启动 `npm run docs:dev -- --host 0.0.0.0`，访问首页并以 1440px 与 390px 视口截图复核。

**Open Questions**

- 选定视觉稿中右侧脑部插画的面积较大；实际浏览器截图后，应优先核对该插画在窄屏下是否保留了足够留白。

**Implementation Checklist**

- [x] 首页采用浅色编辑阅读式信息层级。
- [x] 全局主题改为米白、深海军蓝与细分隔线。
- [x] 使用独立生成的科学插画资产。
- [x] 执行 `npm run docs:build` 并通过。
- [ ] 在浏览器中完成桌面端与移动端视觉对照。

**Follow-up Polish**

- 在实际设备上观察中文字体可用性；若系统未安装思源黑体，回退字体会略有差异。

**Comparison history**

- 初次比较受阻：未能获得浏览器渲染截图，未进行视觉对照迭代。
- 第二次格式对齐：依据已选 UI 稿修正首屏标题比例、插画占比，并将第二屏重构为“主题索引 + 六阶段横向学习路线”；`npm run docs:build` 已通过。浏览器截图仍不可用，无法完成最终视觉对照。

final result: blocked
