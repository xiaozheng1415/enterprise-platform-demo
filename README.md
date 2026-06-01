# 企项一体化管控平台

## 项目概述

企项一体化管控平台是一个多页面Web应用，采用钉钉/阿里风格设计，实现了从项目立项到项目执行的完整业务流程。

## 项目结构

```
企项一体化平台/
├── index.html              # 工作台首页（入口）
├── css/
│   └── common.css          # 公共样式（钉钉风格设计系统）
├── js/
│   └── common.js           # 公共JavaScript（菜单、标签页、消息提示等）
├── pages/                  # 页面目录
│   ├── project-init-apply.html      # 立项申请
│   ├── project-init-approval.html   # 立项审批
│   ├── project-init-list.html       # 立项台账
│   ├── project-erp-ready.html       # ERP立项准备
│   ├── resource-config.html         # 人员配置
│   ├── resource-conflict.html       # 资源冲突检测
│   ├── resource-todo.html           # 配置待办
│   ├── manager-apply.html           # 任命申请
│   ├── manager-approval.html        # 任命审批
│   ├── manager-list.html            # 任命台账
│   ├── handover-contract.html       # 合同交底
│   ├── handover-project.html        # 项目交底
│   ├── handover-list.html           # 交底记录
│   ├── plan-schedule.html           # 进度计划
│   ├── plan-budget.html             # 成本预算
│   ├── plan-risk.html               # 风险控制
│   ├── project-list.html            # 项目列表
│   ├── project-execution.html       # 项目执行
│   ├── progress-manage.html         # 进度管理
│   ├── cost-manage.html             # 成本管理
│   ├── quality-manage.html          # 质量管理
│   ├── dashboard.html               # 数据看板
│   ├── todo-list.html               # 待办列表
│   ├── todo-detail.html             # 待办详情
│   ├── position-rules.html          # 岗位配置规则
│   └── code-rules.html              # 编码规则设置
├── assets/                 # 静态资源（图片、字体等）
├── start.bat              # Windows启动脚本
└── README.md              # 项目说明
```

## 功能模块

### 1. 项目启动与策划
- **项目立项**：支持合同立项、商机立项、直接立项三种来源
- **资源配置**：按项目等级(A/B/C级)动态配置人员
- **项目经理任命**：部门提名、人事发布
- **项目交底**：合同交底、项目交底
- **项目策划**：进度计划、成本预算、风险控制

### 2. 项目执行
- 项目执行
- 进度管理
- 成本管理
- 质量管理

### 3. 系统管理
- 岗位配置规则
- 编码规则设置

## 技术特点

### 设计风格
- **钉钉/阿里风格**：蓝色主色调(#1677FF)、紧凑布局、圆角卡片
- **响应式设计**：适配桌面、平板、手机
- **SVG图标**：使用Feather风格矢量图标

### 前端技术
- **纯HTML/CSS/JS**：无框架依赖，轻量高效
- **CSS变量**：统一的设计系统
- **模块化JS**：MenuManager、TabManager、Message、Confirm等模块

### 交互特性
- **菜单状态保持**：使用localStorage保存展开状态和活动菜单
- **手风琴菜单**：点击一个菜单自动收起其他同级菜单
- **消息提示**：Toast消息提示，支持成功、错误、警告、信息
- **确认对话框**：模态确认框
- **数据模拟**：MockData提供模拟数据

## 快速开始

### 方式一：使用启动脚本（推荐）

1. 双击运行 `start.bat`
2. 浏览器自动打开 http://localhost:8080

### 方式二：使用Python

```bash
cd 企项一体化平台
python -m http.server 8080
```

然后访问 http://localhost:8080

### 方式三：使用Node.js

```bash
cd 企项一体化平台
npx http-server -p 8080
```

### 方式四：使用VS Code

安装 Live Server 插件，右键 `index.html` → "Open with Live Server"

## 浏览器支持

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## 待办任务类型

| 类型 | 说明 | 颜色 |
|------|------|------|
| 审批 | 需要审批流程的任务 | 🟠 橙色 |
| 任务 | 普通待办任务 | 🔵 蓝色 |
| 提醒 | 消息提醒类 | 🟢 绿色 |

## 项目等级

| 等级 | 规模 | 配置要求 |
|------|------|----------|
| A级 | 大型 | 项目经理+项目支持+安全员+造价员+采办员 |
| B级 | 中型 | 项目经理+项目支持+安全员（C级可省略） |
| C级 | 小型 | 项目经理即可（信息化类可省略安全员） |

## 开发计划

- [x] 工作台首页
- [x] 公共样式和JS
- [ ] 立项申请页面
- [ ] 立项审批页面
- [ ] 立项台账页面
- [ ] 资源配置页面
- [ ] 项目交底页面
- [ ] 项目策划页面
- [ ] 数据看板页面

## 更新日志

### v1.0.0 (2026-05-28)
- 初始版本发布
- 完成工作台首页
- 完成公共组件（头部、侧边栏、样式、JS）
- 实现菜单状态保持和页面跳转

## 联系方式

如有问题或建议，请联系项目管理员。
