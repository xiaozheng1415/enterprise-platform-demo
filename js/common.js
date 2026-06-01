/**
 * 企项一体化管控平台 - 公共JavaScript
 */

// ========== 菜单管理 ==========
const MenuManager = {
    // 初始化菜单
    init() {
        this.bindEvents();
        this.setActiveMenu();
    },

    // 绑定事件
    bindEvents() {
        // 菜单项点击事件
        document.querySelectorAll('.menu-item.has-submenu').forEach(item => {
            item.addEventListener('click', (e) => {
                e.preventDefault();
                this.toggleSubmenu(item);
            });
        });

        // 子菜单项点击事件
        document.querySelectorAll('.submenu-item').forEach(item => {
            item.addEventListener('click', (e) => {
                e.stopPropagation();
                this.setActiveSubmenu(item);
            });
        });

        // 普通菜单项点击
        document.querySelectorAll('.menu-item:not(.has-submenu)').forEach(item => {
            item.addEventListener('click', () => {
                this.setActiveMenuItem(item);
            });
        });
    },

    // 切换子菜单展开/收起
    toggleSubmenu(menuItem) {
        const submenu = menuItem.nextElementSibling;
        if (submenu && submenu.classList.contains('submenu')) {
            const isExpanded = submenu.classList.contains('expanded');
            
            // 先收起所有同级子菜单（手风琴效果）
            const parentSection = menuItem.closest('.menu-section');
            if (parentSection) {
                parentSection.querySelectorAll('.submenu.expanded').forEach(sub => {
                    if (sub !== submenu) {
                        sub.classList.remove('expanded');
                        sub.previousElementSibling?.classList.remove('expanded');
                    }
                });
            }

            // 切换当前子菜单
            submenu.classList.toggle('expanded');
            menuItem.classList.toggle('expanded');

            // 保存展开状态
            this.saveMenuState();
        }
    },

    // 设置活动子菜单
    setActiveSubmenu(submenuItem) {
        // 移除所有活动状态
        document.querySelectorAll('.submenu-item').forEach(item => {
            item.classList.remove('active');
        });
        document.querySelectorAll('.menu-item').forEach(item => {
            item.classList.remove('active');
        });

        // 设置当前为活动状态
        submenuItem.classList.add('active');
        
        // 父菜单也设为活动
        const parentSubmenu = submenuItem.closest('.submenu');
        if (parentSubmenu) {
            const parentMenu = parentSubmenu.previousElementSibling;
            if (parentMenu) {
                parentMenu.classList.add('active');
            }
        }

        // 保存活动菜单
        this.saveActiveMenu(submenuItem.getAttribute('href') || submenuItem.textContent.trim());
    },

    // 设置活动菜单项
    setActiveMenuItem(menuItem) {
        document.querySelectorAll('.menu-item, .submenu-item').forEach(item => {
            item.classList.remove('active');
        });
        menuItem.classList.add('active');
        this.saveActiveMenu(menuItem.getAttribute('href') || menuItem.textContent.trim());
    },

    // 根据当前页面设置活动菜单
    setActiveMenu() {
        const currentPage = window.location.pathname.split('/').pop() || 'index.html';
        
        // 尝试匹配链接
        document.querySelectorAll('.submenu-item').forEach(item => {
            const href = item.getAttribute('href');
            if (href && href.includes(currentPage)) {
                this.setActiveSubmenu(item);
                // 展开父菜单
                const submenu = item.closest('.submenu');
                if (submenu) {
                    submenu.classList.add('expanded');
                    submenu.previousElementSibling?.classList.add('expanded');
                }
            }
        });

        // 如果没有匹配到，尝试从localStorage恢复
        const savedMenu = localStorage.getItem('activeMenu');
        if (savedMenu && !document.querySelector('.submenu-item.active')) {
            document.querySelectorAll('.submenu-item').forEach(item => {
                if (item.textContent.trim().includes(savedMenu)) {
                    this.setActiveSubmenu(item);
                }
            });
        }
    },

    // 保存菜单展开状态
    saveMenuState() {
        const expandedMenus = [];
        document.querySelectorAll('.menu-item.expanded').forEach(item => {
            const text = item.querySelector('.menu-text')?.textContent;
            if (text) expandedMenus.push(text);
        });
        localStorage.setItem('expandedMenus', JSON.stringify(expandedMenus));
    },

    // 保存活动菜单
    saveActiveMenu(menuName) {
        localStorage.setItem('activeMenu', menuName);
    },

    // 恢复菜单状态
    restoreMenuState() {
        const expandedMenus = JSON.parse(localStorage.getItem('expandedMenus') || '[]');
        document.querySelectorAll('.menu-item').forEach(item => {
            const text = item.querySelector('.menu-text')?.textContent;
            if (text && expandedMenus.includes(text)) {
                const submenu = item.nextElementSibling;
                if (submenu && submenu.classList.contains('submenu')) {
                    submenu.classList.add('expanded');
                    item.classList.add('expanded');
                }
            }
        });
    }
};

// ========== 标签页管理 ==========
const TabManager = {
    init() {
        document.querySelectorAll('.tabs').forEach(tabsContainer => {
            const tabs = tabsContainer.querySelectorAll('.tab');
            tabs.forEach(tab => {
                tab.addEventListener('click', () => {
                    // 移除所有活动状态
                    tabs.forEach(t => t.classList.remove('active'));
                    // 设置当前为活动
                    tab.classList.add('active');
                    
                    // 触发标签切换事件
                    const tabName = tab.textContent.trim();
                    this.onTabChange(tabName, tab);
                });
            });
        });
    },

    onTabChange(tabName, tabElement) {
        // 可以在这里添加标签切换后的逻辑
        console.log('切换到标签:', tabName);
        
        // 触发自定义事件
        window.dispatchEvent(new CustomEvent('tabChange', {
            detail: { tabName, tabElement }
        }));
    }
};

// ========== 消息提示 ==========
const Message = {
    // 成功消息
    success(message, duration = 3000) {
        this.show(message, 'success', duration);
    },

    // 错误消息
    error(message, duration = 3000) {
        this.show(message, 'error', duration);
    },

    // 警告消息
    warning(message, duration = 3000) {
        this.show(message, 'warning', duration);
    },

    // 信息显示
    info(message, duration = 3000) {
        this.show(message, 'info', duration);
    },

    // 显示消息
    show(message, type = 'info', duration = 3000) {
        // 创建消息元素
        const msgEl = document.createElement('div');
        msgEl.className = `message message-${type}`;
        msgEl.innerHTML = `
            <span class="message-icon">${this.getIcon(type)}</span>
            <span class="message-text">${message}</span>
        `;
        
        // 添加样式
        msgEl.style.cssText = `
            position: fixed;
            top: 70px;
            left: 50%;
            transform: translateX(-50%);
            background: ${this.getBgColor(type)};
            color: ${this.getTextColor(type)};
            padding: 10px 20px;
            border-radius: 6px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 14px;
            z-index: 1000;
            animation: messageSlideIn 0.3s ease;
        `;

        // 添加到页面
        document.body.appendChild(msgEl);

        // 自动移除
        setTimeout(() => {
            msgEl.style.animation = 'messageSlideOut 0.3s ease';
            setTimeout(() => msgEl.remove(), 300);
        }, duration);
    },

    getIcon(type) {
        const icons = {
            success: '✓',
            error: '✕',
            warning: '⚠',
            info: 'ℹ'
        };
        return icons[type] || icons.info;
    },

    getBgColor(type) {
        const colors = {
            success: '#E8FFF3',
            error: '#FFEDED',
            warning: '#FFF7E8',
            info: '#E8F3FF'
        };
        return colors[type] || colors.info;
    },

    getTextColor(type) {
        const colors = {
            success: '#00B578',
            error: '#FF3141',
            warning: '#FF8F1F',
            info: '#1677FF'
        };
        return colors[type] || colors.info;
    }
};

// ========== 确认对话框 ==========
const Confirm = {
    show(options) {
        const { title = '确认', content = '', onOk, onCancel } = options;

        // 创建遮罩
        const overlay = document.createElement('div');
        overlay.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            display: flex;
            align-items: center;
            justify-content: center;
        `;

        // 创建对话框
        const dialog = document.createElement('div');
        dialog.style.cssText = `
            background: white;
            border-radius: 12px;
            padding: 24px;
            min-width: 400px;
            max-width: 90%;
            box-shadow: 0 8px 24px rgba(0,0,0,0.15);
        `;

        dialog.innerHTML = `
            <div style="font-size: 16px; font-weight: 600; margin-bottom: 12px;">${title}</div>
            <div style="font-size: 14px; color: #4E5969; margin-bottom: 24px;">${content}</div>
            <div style="display: flex; justify-content: flex-end; gap: 12px;">
                <button class="btn btn-default" id="confirm-cancel">取消</button>
                <button class="btn btn-primary" id="confirm-ok">确定</button>
            </div>
        `;

        overlay.appendChild(dialog);
        document.body.appendChild(overlay);

        // 绑定事件
        dialog.querySelector('#confirm-cancel').addEventListener('click', () => {
            overlay.remove();
            onCancel && onCancel();
        });

        dialog.querySelector('#confirm-ok').addEventListener('click', () => {
            overlay.remove();
            onOk && onOk();
        });

        // 点击遮罩关闭
        overlay.addEventListener('click', (e) => {
            if (e.target === overlay) {
                overlay.remove();
                onCancel && onCancel();
            }
        });
    }
};

// ========== 数据模拟 ==========
const MockData = {
    // 项目列表
    projects: [
        { id: 'ZY-JSGC-ZD-2026-001', name: '某油田智能化改造项目', level: 'A级', status: 'processing', amount: 15800000, applicant: '张三', date: '2026-05-28' },
        { id: 'ZY-JSFW-FZD-2026-015', name: '某供应链平台项目', level: 'B级', status: 'pending', amount: 3200000, applicant: '李四', date: '2026-05-27' },
        { id: 'GJ-GCSJ-FZD-2026-008', name: '某数字化园区项目', level: 'B级', status: 'success', amount: 5600000, applicant: '王五', date: '2026-05-26' },
        { id: 'SH-JSKF-ZD-2026-003', name: '某ERP重构项目', level: 'A级', status: 'processing', amount: 8900000, applicant: '赵六', date: '2026-05-25' },
        { id: 'DF-JSZX-FZD-2026-022', name: '某数据中心咨询项目', level: 'C级', status: 'pending', amount: 800000, applicant: '钱七', date: '2026-05-24' }
    ],

    // 待办任务
    todos: [
        { id: 1, type: 'approval', title: '某油田智能化改造项目 - 立项审批', meta: '申请人：张三 · 项目等级：A级', time: '10分钟前' },
        { id: 2, type: 'approval', title: '某供应链平台项目 - 项目经理任命审批', meta: '申请人：李四 · 建议人选：王五', time: '30分钟前' },
        { id: 3, type: 'task', title: '某数字化园区项目 - 资源配置确认', meta: '需配置：项目经理、安全员、造价员', time: '1小时前' },
        { id: 4, type: 'task', title: '某ERP重构项目 - 合同交底', meta: '项目经理：赵六 · 截止：2026-06-01', time: '2小时前' },
        { id: 5, type: 'remind', title: '某油田项目满足ERP立项条件', meta: '合同、预算、策划文件已齐全', time: '今天' }
    ],

    // 获取项目列表
    getProjects() {
        return this.projects;
    },

    // 获取待办任务
    getTodos() {
        return this.todos;
    },

    // 获取统计数据
    getStats() {
        return {
            total: 24,
            pending: 8,
            config: 5,
            erpReady: 1
        };
    }
};

// ========== 工具函数 ==========
const Utils = {
    // 格式化金额
    formatMoney(amount) {
        return '¥' + amount.toLocaleString('zh-CN');
    },

    // 格式化日期
    formatDate(date) {
        return new Date(date).toLocaleDateString('zh-CN');
    },

    // 防抖
    debounce(fn, delay = 300) {
        let timer = null;
        return function(...args) {
            if (timer) clearTimeout(timer);
            timer = setTimeout(() => fn.apply(this, args), delay);
        };
    },

    // 节流
    throttle(fn, interval = 300) {
        let last = 0;
        return function(...args) {
            const now = Date.now();
            if (now - last >= interval) {
                last = now;
                fn.apply(this, args);
            }
        };
    },

    // 生成唯一ID
    generateId() {
        return Date.now().toString(36) + Math.random().toString(36).substr(2);
    }
};

// ========== 页面初始化 ==========
document.addEventListener('DOMContentLoaded', () => {
    // 初始化菜单
    MenuManager.init();
    MenuManager.restoreMenuState();

    // 初始化标签页
    TabManager.init();

    // 添加CSS动画
    const style = document.createElement('style');
    style.textContent = `
        @keyframes messageSlideIn {
            from {
                opacity: 0;
                transform: translateX(-50%) translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(-50%) translateY(0);
            }
        }
        @keyframes messageSlideOut {
            from {
                opacity: 1;
                transform: translateX(-50%) translateY(0);
            }
            to {
                opacity: 0;
                transform: translateX(-50%) translateY(-20px);
            }
        }
    `;
    document.head.appendChild(style);

    console.log('企项一体化管控平台已初始化');
});

// 导出模块（供其他脚本使用）
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { MenuManager, TabManager, Message, Confirm, MockData, Utils };
}
