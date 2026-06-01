#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
企项一体化管控平台 - 页面生成器
批量生成所有页面，确保链接正确
"""

import os

# 页面配置列表
pages = [
    # 项目立项
    {"name": "project-init-apply", "title": "立项申请", "category": "project-init", "type": "form"},
    {"name": "project-init-approval", "title": "立项审批", "category": "project-init", "type": "list"},
    {"name": "project-init-list", "title": "立项台账", "category": "project-init", "type": "list"},
    {"name": "project-erp-ready", "title": "ERP立项准备", "category": "project-init", "type": "list"},
    
    # 资源配置
    {"name": "resource-config", "title": "人员配置", "category": "resource", "type": "config"},
    {"name": "resource-conflict", "title": "资源冲突检测", "category": "resource", "type": "list"},
    {"name": "resource-todo", "title": "配置待办", "category": "resource", "type": "list"},
    
    # 项目经理任命
    {"name": "manager-apply", "title": "任命申请", "category": "manager", "type": "form"},
    {"name": "manager-approval", "title": "任命审批", "category": "manager", "type": "list"},
    {"name": "manager-list", "title": "任命台账", "category": "manager", "type": "list"},
    
    # 项目交底
    {"name": "handover-contract", "title": "合同交底", "category": "handover", "type": "form"},
    {"name": "handover-project", "title": "项目交底", "category": "handover", "type": "form"},
    {"name": "handover-list", "title": "交底记录", "category": "handover", "type": "list"},
    
    # 项目策划
    {"name": "plan-schedule", "title": "进度计划", "category": "plan", "type": "plan"},
    {"name": "plan-budget", "title": "成本预算", "category": "plan", "type": "plan"},
    {"name": "plan-risk", "title": "风险控制", "category": "plan", "type": "plan"},
    
    # 项目执行
    {"name": "project-execution", "title": "项目执行", "category": "execution", "type": "dashboard"},
    {"name": "progress-manage", "title": "进度管理", "category": "execution", "type": "dashboard"},
    {"name": "cost-manage", "title": "成本管理", "category": "execution", "type": "dashboard"},
    {"name": "quality-manage", "title": "质量管理", "category": "execution", "type": "dashboard"},
    
    # 系统管理
    {"name": "position-rules", "title": "岗位配置规则", "category": "system", "type": "settings"},
    {"name": "code-rules", "title": "编码规则设置", "category": "system", "type": "settings"},
    
    # 辅助页面
    {"name": "project-list", "title": "项目列表", "category": "project", "type": "list"},
    {"name": "dashboard", "title": "数据看板", "category": "dashboard", "type": "dashboard"},
    {"name": "todo-list", "title": "待办列表", "category": "todo", "type": "list"},
    {"name": "todo-detail", "title": "待办详情", "category": "todo", "type": "detail"},
]

def generate_sidebar(current_page, current_category):
    """生成侧边栏HTML"""
    
    # 判断菜单状态
    init_expanded = 'expanded' if current_category == 'project-init' else ''
    init_active = 'active' if current_category == 'project-init' else ''
    init_apply_active = ' active' if current_page == 'project-init-apply' else ''
    init_approval_active = ' active' if current_page == 'project-init-approval' else ''
    init_list_active = ' active' if current_page == 'project-init-list' else ''
    resource_expanded = 'expanded' if current_category == 'resource' else ''
    resource_active = 'active' if current_category == 'resource' else ''
    resource_config_active = ' active' if current_page == 'resource-config' else ''
    resource_configured_active = ' active' if current_page == 'resource-configured' else ''
    
    manager_expanded = 'expanded' if current_category == 'manager' else ''
    manager_active = 'active' if current_category == 'manager' else ''
    manager_apply_active = ' active' if current_page == 'manager-apply' else ''
    manager_approval_active = ' active' if current_page == 'manager-approval' else ''
    manager_list_active = ' active' if current_page == 'manager-list' else ''
    
    handover_expanded = 'expanded' if current_category == 'handover' else ''
    handover_active = 'active' if current_category == 'handover' else ''
    handover_contract_active = ' active' if current_page == 'handover-contract' else ''
    handover_project_active = ' active' if current_page == 'handover-project' else ''
    handover_list_active = ' active' if current_page == 'handover-list' else ''
    
    plan_expanded = 'expanded' if current_category == 'plan' else ''
    plan_active = 'active' if current_category == 'plan' else ''
    plan_schedule_active = ' active' if current_page == 'plan-schedule' else ''
    plan_budget_active = ' active' if current_page == 'plan-budget' else ''
    plan_risk_active = ' active' if current_page == 'plan-risk' else ''
    
    execution_active = 'active' if current_category == 'execution' else ''
    project_execution_active = ' active' if current_page == 'project-execution' else ''
    progress_manage_active = ' active' if current_page == 'progress-manage' else ''
    cost_manage_active = ' active' if current_page == 'cost-manage' else ''
    quality_manage_active = ' active' if current_page == 'quality-manage' else ''
    
    system_active = 'active' if current_category == 'system' else ''
    position_rules_active = ' active' if current_page == 'position-rules' else ''
    code_rules_active = ' active' if current_page == 'code-rules' else ''
    
    return '''<aside class="sidebar">
            <div class="menu-section">
                <div class="menu-group-title">项目启动与策划</div>
                
                <div class="menu-item has-submenu ''' + init_expanded + ' ' + init_active + '''" data-menu="project-init">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
                    <span class="menu-text">项目立项</span>
                    <span class="menu-badge danger">3</span>
                    <svg class="menu-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                </div>
                <div class="submenu ''' + init_expanded + '''">
                    <a href="project-init-apply.html" class="submenu-item''' + init_apply_active + '''">立项申请</a>
                    <a href="project-init-approval.html" class="submenu-item''' + init_approval_active + '''">立项审批 <span class="menu-badge danger">2</span></a>
                    <a href="project-init-list.html" class="submenu-item''' + init_list_active + '''">立项台账</a>
                </div>

                <div class="menu-item has-submenu ''' + resource_expanded + ' ' + resource_active + '''" data-menu="resource">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
                    <span class="menu-text">资源配置</span>
                    <span class="menu-badge warning">3</span>
                    <svg class="menu-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                </div>
                <div class="submenu ''' + resource_expanded + '''">
                    <a href="resource-config.html" class="submenu-item''' + resource_config_active + '''">待配置项目</a>
                    <a href="resource-configured.html" class="submenu-item''' + resource_configured_active + '''">已配置项目</a>
                </div>

                <div class="menu-item has-submenu ''' + manager_expanded + ' ' + manager_active + '''" data-menu="manager">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
                    <span class="menu-text">项目经理任命</span>
                    <svg class="menu-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                </div>
                <div class="submenu ''' + manager_expanded + '''">
                    <a href="manager-apply.html" class="submenu-item''' + manager_apply_active + '''">任命申请</a>
                    <a href="manager-approval.html" class="submenu-item''' + manager_approval_active + '''">任命审批</a>
                    <a href="manager-list.html" class="submenu-item''' + manager_list_active + '''">任命台账</a>
                </div>

                <div class="menu-item has-submenu ''' + handover_expanded + ' ' + handover_active + '''" data-menu="handover">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>
                    <span class="menu-text">项目交底</span>
                    <span class="menu-badge success">2</span>
                    <svg class="menu-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                </div>
                <div class="submenu ''' + handover_expanded + '''">
                    <a href="handover-contract.html" class="submenu-item''' + handover_contract_active + '''">合同交底 <span class="menu-badge success">1</span></a>
                    <a href="handover-project.html" class="submenu-item''' + handover_project_active + '''">项目交底 <span class="menu-badge success">1</span></a>
                    <a href="handover-list.html" class="submenu-item''' + handover_list_active + '''">交底记录</a>
                </div>

                <div class="menu-item has-submenu ''' + plan_expanded + ' ' + plan_active + '''" data-menu="plan">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
                    <span class="menu-text">项目策划</span>
                    <svg class="menu-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
                </div>
                <div class="submenu ''' + plan_expanded + '''">
                    <a href="plan-schedule.html" class="submenu-item''' + plan_schedule_active + '''">进度计划</a>
                    <a href="plan-budget.html" class="submenu-item''' + plan_budget_active + '''">成本预算</a>
                    <a href="plan-risk.html" class="submenu-item''' + plan_risk_active + '''" style="color:var(--text-placeholder)">风险控制 <span style="font-size:10px;background:var(--bg-hover);padding:1px 6px;border-radius:3px;color:var(--text-regular)">暂缓</span></a>
                </div>
            </div>

            <div class="menu-section">
                <div class="menu-group-title">项目执行</div>
                <a href="project-execution.html" class="menu-item''' + project_execution_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
                    <span class="menu-text">项目执行</span>
                </a>
                <a href="progress-manage.html" class="menu-item''' + progress_manage_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
                    <span class="menu-text">进度管理</span>
                </a>
                <a href="cost-manage.html" class="menu-item''' + cost_manage_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
                    <span class="menu-text">成本管理</span>
                </a>
                <a href="quality-manage.html" class="menu-item''' + quality_manage_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                    <span class="menu-text">质量管理</span>
                </a>
            </div>

            <div class="menu-section">
                <div class="menu-group-title">系统管理</div>
                <a href="position-rules.html" class="menu-item''' + position_rules_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
                    <span class="menu-text">岗位配置规则</span>
                </a>
                <a href="code-rules.html" class="menu-item''' + code_rules_active + '''">
                    <svg class="menu-icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>
                    <span class="menu-text">编码规则设置</span>
                </a>
            </div>
        </aside>'''

def generate_header(current_page):
    """生成顶部导航HTML"""
    
    # 判断导航活动状态
    index_active = ' active' if current_page == 'index' else ''
    project_list_active = ' active' if current_page == 'project-list' else ''
    resource_config_active = ' active' if current_page == 'resource-config' else ''
    dashboard_active = ' active' if current_page == 'dashboard' else ''
    
    return '''<header class="header">
            <div class="header-left">
                <a href="../index.html" class="logo">
                    <div class="logo-icon">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>
                    </div>
                    <span class="logo-text">企项一体化管控平台</span>
                </a>
                <nav class="header-nav">
                    <a href="../index.html" class="nav-item''' + index_active + '''">工作台</a>
                    <a href="project-list.html" class="nav-item''' + project_list_active + '''">项目管理</a>
                    <a href="resource-config.html" class="nav-item''' + resource_config_active + '''">资源中心</a>
                    <a href="dashboard.html" class="nav-item''' + dashboard_active + '''">数据看板</a>
                </nav>
            </div>
            <div class="header-right">
                <div class="header-icon-btn" title="搜索">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
                </div>
                <div class="header-icon-btn" title="消息">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
                    <span class="dot"></span>
                </div>
                <div class="user-info">
                    <div class="user-avatar">张</div>
                    <span class="user-name">张经理</span>
                    <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="color:var(--text-placeholder)"><polyline points="6 9 12 15 18 9"/></svg>
                </div>
            </div>
        </header>'''

def get_page_content(page_type, title):
    """根据页面类型生成内容"""
    
    if page_type == "form":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                    </div>
                    <div class="card-body">
                        <form id="form-''' + title.replace(' ', '-') + '''">
                            <div class="form-row">
                                <div class="form-group">
                                    <label class="form-label required">项目名称</label>
                                    <input type="text" class="form-input" placeholder="请输入项目名称">
                                </div>
                                <div class="form-group">
                                    <label class="form-label required">项目等级</label>
                                    <select class="form-select">
                                        <option value="">请选择</option>
                                        <option value="A">A级 - 大型项目</option>
                                        <option value="B">B级 - 中型项目</option>
                                        <option value="C">C级 - 小型项目</option>
                                    </select>
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group">
                                    <label class="form-label required">立项来源</label>
                                    <select class="form-select">
                                        <option value="">请选择</option>
                                        <option value="contract">合同立项</option>
                                        <option value="opportunity">商机立项</option>
                                        <option value="direct">直接立项</option>
                                    </select>
                                </div>
                                <div class="form-group">
                                    <label class="form-label required">项目类型</label>
                                    <select class="form-select">
                                        <option value="">请选择</option>
                                        <option value="JSGC">建设工程</option>
                                        <option value="JSFW">技术服务</option>
                                        <option value="WZCG">物资采购</option>
                                        <option value="JSZX">技术咨询</option>
                                        <option value="JSKF">技术开发</option>
                                        <option value="GCSJ">工程设计</option>
                                        <option value="QT">其他</option>
                                    </select>
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group">
                                    <label class="form-label required">合同金额</label>
                                    <input type="text" class="form-input" placeholder="请输入合同金额">
                                </div>
                                <div class="form-group">
                                    <label class="form-label required">建设单位</label>
                                    <input type="text" class="form-input" placeholder="请输入建设单位">
                                </div>
                            </div>
                            <div class="form-row">
                                <div class="form-group">
                                    <label class="form-label required">预计开工日期</label>
                                    <input type="date" class="form-input">
                                </div>
                                <div class="form-group">
                                    <label class="form-label required">预计完工日期</label>
                                    <input type="date" class="form-input">
                                </div>
                            </div>
                            <div class="form-group">
                                <label class="form-label">项目概况</label>
                                <textarea class="form-textarea" placeholder="请输入项目概况"></textarea>
                            </div>
                            <div style="display: flex; gap: 12px; justify-content: flex-end; margin-top: 24px;">
                                <button type="button" class="btn btn-default" onclick="history.back()">取消</button>
                                <button type="button" class="btn btn-primary" onclick="Message.success(\'保存成功\')">保存草稿</button>
                                <button type="button" class="btn btn-success" onclick="Message.success(\'提交成功\')">提交审批</button>
                            </div>
                        </form>
                    </div>
                </div>'''
    
    elif page_type == "list":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                        <div style="display: flex; gap: 8px;">
                            <input type="text" class="form-input" placeholder="搜索..." style="width: 200px;">
                            <button class="btn btn-primary">查询</button>
                        </div>
                    </div>
                    <div class="table-container">
                        <table class="table">
                            <thead>
                                <tr>
                                    <th>项目编码</th>
                                    <th>项目名称</th>
                                    <th>项目等级</th>
                                    <th>合同金额</th>
                                    <th>状态</th>
                                    <th>申请人</th>
                                    <th>申请日期</th>
                                    <th>操作</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td>ZY-JSGC-ZD-2026-001</td>
                                    <td>某油田智能化改造项目</td>
                                    <td>A级</td>
                                    <td>¥15,800,000</td>
                                    <td><span class="status-tag processing">审批中</span></td>
                                    <td>张三</td>
                                    <td>2026-05-28</td>
                                    <td class="actions">
                                        <span class="action-btn">查看</span>
                                        <span class="action-btn">编辑</span>
                                    </td>
                                </tr>
                                <tr>
                                    <td>ZY-JSFW-FZD-2026-015</td>
                                    <td>某供应链平台项目</td>
                                    <td>B级</td>
                                    <td>¥3,200,000</td>
                                    <td><span class="status-tag pending">待审批</span></td>
                                    <td>李四</td>
                                    <td>2026-05-27</td>
                                    <td class="actions">
                                        <span class="action-btn">查看</span>
                                        <span class="action-btn">审批</span>
                                    </td>
                                </tr>
                                <tr>
                                    <td>GJ-GCSJ-FZD-2026-008</td>
                                    <td>某数字化园区项目</td>
                                    <td>B级</td>
                                    <td>¥5,600,000</td>
                                    <td><span class="status-tag success">已通过</span></td>
                                    <td>王五</td>
                                    <td>2026-05-26</td>
                                    <td class="actions">
                                        <span class="action-btn">查看</span>
                                    </td>
                                </tr>
                                <tr>
                                    <td>SH-JSKF-ZD-2026-003</td>
                                    <td>某ERP重构项目</td>
                                    <td>A级</td>
                                    <td>¥8,900,000</td>
                                    <td><span class="status-tag processing">审批中</span></td>
                                    <td>赵六</td>
                                    <td>2026-05-25</td>
                                    <td class="actions">
                                        <span class="action-btn">查看</span>
                                        <span class="action-btn">编辑</span>
                                    </td>
                                </tr>
                                <tr>
                                    <td>DF-JSZX-FZD-2026-022</td>
                                    <td>某数据中心咨询项目</td>
                                    <td>C级</td>
                                    <td>¥800,000</td>
                                    <td><span class="status-tag pending">待审批</span></td>
                                    <td>钱七</td>
                                    <td>2026-05-24</td>
                                    <td class="actions">
                                        <span class="action-btn">查看</span>
                                        <span class="action-btn">审批</span>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    <div class="pagination">
                        <button class="page-btn" disabled>上一页</button>
                        <button class="page-btn active">1</button>
                        <button class="page-btn">2</button>
                        <button class="page-btn">3</button>
                        <button class="page-btn">下一页</button>
                    </div>
                </div>'''
    
    elif page_type == "config":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                        <button class="btn btn-primary" onclick="Message.success(\'保存配置成功\')">保存配置</button>
                    </div>
                    <div class="card-body">
                        <div style="margin-bottom: 24px;">
                            <h4 style="font-size: 14px; margin-bottom: 16px; color: var(--text-primary);">项目等级配置规则</h4>
                            <div class="table-container">
                                <table class="table">
                                    <thead>
                                        <tr>
                                            <th>岗位角色</th>
                                            <th>A级（大型）</th>
                                            <th>B级（中型）</th>
                                            <th>C级（小型）</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr>
                                            <td>项目经理</td>
                                            <td><input type="checkbox" checked disabled> 必配</td>
                                            <td><input type="checkbox" checked disabled> 必配</td>
                                            <td><input type="checkbox" checked disabled> 必配</td>
                                        </tr>
                                        <tr>
                                            <td>项目支持人员</td>
                                            <td><input type="checkbox" checked> 必配</td>
                                            <td><input type="checkbox" checked> 必配</td>
                                            <td><input type="checkbox"> 选配</td>
                                        </tr>
                                        <tr>
                                            <td>安全员</td>
                                            <td><input type="checkbox" checked> 必配</td>
                                            <td><input type="checkbox" checked> 建议配</td>
                                            <td><input type="checkbox"> 可省略</td>
                                        </tr>
                                        <tr>
                                            <td>造价员</td>
                                            <td><input type="checkbox" checked> 必配</td>
                                            <td><input type="checkbox" checked> 建议配</td>
                                            <td><input type="checkbox"> 可省略</td>
                                        </tr>
                                        <tr>
                                            <td>采办员</td>
                                            <td><input type="checkbox" checked> 必配</td>
                                            <td><input type="checkbox" checked> 建议配</td>
                                            <td><input type="checkbox"> 可省略</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                        <div>
                            <h4 style="font-size: 14px; margin-bottom: 16px; color: var(--text-primary);">人员配置</h4>
                            <div class="form-row">
                                <div class="form-group">
                                    <label class="form-label">选择项目</label>
                                    <select class="form-select">
                                        <option value="">请选择项目</option>
                                        <option value="1">某油田智能化改造项目</option>
                                        <option value="2">某供应链平台项目</option>
                                        <option value="3">某数字化园区项目</option>
                                    </select>
                                </div>
                                <div class="form-group">
                                    <label class="form-label">项目经理</label>
                                    <select class="form-select">
                                        <option value="">请选择项目经理</option>
                                        <option value="1">张三</option>
                                        <option value="2">李四</option>
                                        <option value="3">王五</option>
                                    </select>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>'''
    
    elif page_type == "plan":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                        <button class="btn btn-primary">新建计划</button>
                    </div>
                    <div class="card-body">
                        <div class="empty-state">
                            <div class="empty-icon">📊</div>
                            <div class="empty-title">暂无''' + title + '''数据</div>
                            <div class="empty-desc">点击"新建计划"按钮创建您的第一个计划</div>
                        </div>
                    </div>
                </div>'''
    
    elif page_type == "dashboard":
        return '''<div class="stats-row">
                    <div class="stat-card blue">
                        <div class="stat-top">
                            <span class="stat-label">总数</span>
                            <div class="stat-icon blue">
                                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/></svg>
                            </div>
                        </div>
                        <div class="stat-value">24</div>
                        <div class="stat-change">较上月 +3</div>
                    </div>
                    <div class="stat-card green">
                        <div class="stat-top">
                            <span class="stat-label">进行中</span>
                            <div class="stat-icon green">
                                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
                            </div>
                        </div>
                        <div class="stat-value">15</div>
                        <div class="stat-change">占比 62.5%</div>
                    </div>
                    <div class="stat-card orange">
                        <div class="stat-top">
                            <span class="stat-label">待处理</span>
                            <div class="stat-icon orange">
                                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                            </div>
                        </div>
                        <div class="stat-value">8</div>
                        <div class="stat-change">需尽快处理</div>
                    </div>
                    <div class="stat-card purple">
                        <div class="stat-top">
                            <span class="stat-label">已完成</span>
                            <div class="stat-icon purple">
                                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>
                            </div>
                        </div>
                        <div class="stat-value">1</div>
                        <div class="stat-change">本月完成</div>
                    </div>
                </div>
                <div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''概览
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="empty-state">
                            <div class="empty-icon">📈</div>
                            <div class="empty-title">数据看板开发中</div>
                            <div class="empty-desc">图表和统计数据将在后续版本中添加</div>
                        </div>
                    </div>
                </div>'''
    
    elif page_type == "settings":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                        <button class="btn btn-primary" onclick="Message.success(\'保存成功\')">保存设置</button>
                    </div>
                    <div class="card-body">
                        <div class="form-group">
                            <label class="form-label">编码规则</label>
                            <input type="text" class="form-input" value="[业主分类]-[项目类型]-[是否重点]-[年份]-[流水号]" readonly>
                        </div>
                        <div class="form-group">
                            <label class="form-label">流水号长度</label>
                            <select class="form-select">
                                <option value="3" selected>3位 (001-999)</option>
                                <option value="4">4位 (0001-9999)</option>
                                <option value="5">5位 (00001-99999)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label class="form-label">备注</label>
                            <textarea class="form-textarea" placeholder="请输入备注信息"></textarea>
                        </div>
                    </div>
                </div>'''
    
    elif page_type == "detail":
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                        <div style="display: flex; gap: 8px;">
                            <button class="btn btn-default" onclick="history.back()">返回</button>
                            <button class="btn btn-primary">处理</button>
                        </div>
                    </div>
                    <div class="card-body">
                        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
                            <div class="form-group">
                                <label class="form-label">待办标题</label>
                                <div style="padding: 8px 0; color: var(--text-primary);">某油田智能化改造项目 - 立项审批</div>
                            </div>
                            <div class="form-group">
                                <label class="form-label">待办类型</label>
                                <div style="padding: 8px 0;"><span class="status-tag pending">审批</span></div>
                            </div>
                            <div class="form-group">
                                <label class="form-label">申请人</label>
                                <div style="padding: 8px 0; color: var(--text-primary);">张三</div>
                            </div>
                            <div class="form-group">
                                <label class="form-label">申请时间</label>
                                <div style="padding: 8px 0; color: var(--text-primary);">2026-05-28 10:30</div>
                            </div>
                            <div class="form-group" style="grid-column: span 2;">
                                <label class="form-label">处理意见</label>
                                <textarea class="form-textarea" placeholder="请输入处理意见"></textarea>
                            </div>
                        </div>
                    </div>
                </div>'''
    
    else:
        return '''<div class="card">
                    <div class="card-header">
                        <div class="card-title">
                            <span class="card-title-bar"></span>
                            ''' + title + '''
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="empty-state">
                            <div class="empty-icon">🚧</div>
                            <div class="empty-title">页面开发中</div>
                            <div class="empty-desc">该功能正在开发中，敬请期待</div>
                        </div>
                    </div>
                </div>'''

def get_category_name(category):
    """获取分类名称"""
    names = {
        "project-init": "项目立项",
        "resource": "资源配置",
        "manager": "项目经理任命",
        "handover": "项目交底",
        "plan": "项目策划",
        "execution": "项目执行",
        "system": "系统管理",
        "project": "项目管理",
        "dashboard": "数据看板",
        "todo": "待办任务",
    }
    return names.get(category, category)

def generate_page(page_config):
    """生成单个页面"""
    name = page_config["name"]
    title = page_config["title"]
    category = page_config["category"]
    page_type = page_config["type"]
    
    sidebar = generate_sidebar(name, category)
    header = generate_header(name)
    content = get_page_content(page_type, title)
    category_name = get_category_name(category)
    
    html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>''' + title + ''' - 企项一体化管控平台</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../css/common.css">
</head>
<body>
    ''' + header + '''

    <div class="main-container">
        ''' + sidebar + '''

        <main class="content">
            <div class="page-header">
                <div class="page-title">''' + title + '''</div>
                <div class="page-subtitle">企项一体化管控平台 &gt; ''' + category_name + ''' &gt; ''' + title + '''</div>
            </div>

            ''' + content + '''
        </main>
    </div>

    <script src="../js/common.js"></script>
    <script>
        // 页面特定逻辑
        document.addEventListener('DOMContentLoaded', () => {
            console.log(\'''' + title + '''页面已加载\');
        });
    </script>
</body>
</html>'''
    
    return html

def main():
    """主函数"""
    pages_dir = "pages"
    
    # 确保pages目录存在
    os.makedirs(pages_dir, exist_ok=True)
    
    print("=" * 50)
    print("企项一体化管控平台 - 页面生成器")
    print("=" * 50)
    print()
    
    success_count = 0
    error_count = 0
    
    for page in pages:
        try:
            html = generate_page(page)
            filepath = os.path.join(pages_dir, page["name"] + ".html")
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html)
            
            print("✓ {:20s} -> {}".format(page["title"], filepath))
            success_count += 1
            
        except Exception as e:
            print("✗ {:20s} -> 错误: {}".format(page["title"], e))
            error_count += 1
    
    print()
    print("=" * 50)
    print("生成完成: 成功 {} 个, 失败 {} 个".format(success_count, error_count))
    print("=" * 50)

if __name__ == "__main__":
    main()
