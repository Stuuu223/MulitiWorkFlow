/**
 * 南京星颂梦网络科技有限公司 - 网络表演平台
 * 公共JavaScript文件
 * 实现用户认证、轮播图、模态框等交互功能
 */

// ====================================
// 用户认证系统
// ====================================

/**
 * 检查登录状态
 */
function checkLoginStatus() {
    try {
        const currentUser = localStorage.getItem('currentUser');
        const authButtons = document.getElementById('authButtons');
        const userInfo = document.getElementById('userInfo');
        const displayUsername = document.getElementById('displayUsername');

        if (authButtons && userInfo && displayUsername) {
            if (currentUser) {
                // 修复JSON格式问题
                let username = currentUser;
                try {
                    if (currentUser.startsWith('{')) {
                        const userData = JSON.parse(currentUser);
                        if (userData.username) {
                            username = userData.username;
                            localStorage.setItem('currentUser', username);
                        }
                    }
                } catch (e) {
                    // 解析失败，保持原样
                }

                displayUsername.textContent = username;
                authButtons.style.display = 'none';
                userInfo.style.display = 'flex';
            } else {
                authButtons.style.display = 'flex';
                userInfo.style.display = 'none';
            }
        }
    } catch (error) {
        console.error('检查登录状态失败:', error);
        showNotification('无法检查登录状态', 'error');
    }
}

/**
 * 用户注册
 */
function register(event) {
    event.preventDefault();

    const usernameInput = document.getElementById('username');
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirmPassword');

    const username = usernameInput.value.trim();
    const password = passwordInput.value;
    const confirmPassword = confirmPasswordInput.value;

    // 表单验证
    if (!username) {
        showError('username', '请输入用户名');
        return;
    }

    if (username.length < 3) {
        showError('username', '用户名至少3个字符');
        return;
    }

    if (!password) {
        showError('password', '请输入密码');
        return;
    }

    if (password.length < 6) {
        showError('password', '密码至少6个字符');
        return;
    }

    if (password !== confirmPassword) {
        showError('confirmPassword', '两次密码输入不一致');
        return;
    }

    try {
        // 检查用户名是否已存在
        const users = JSON.parse(localStorage.getItem('users') || '{}');
        if (users[username]) {
            showError('username', '用户名已存在');
            return;
        }

        // 保存用户信息
        users[username] = {
            username: username,
            password: password,
            createdAt: new Date().toISOString()
        };
        localStorage.setItem('users', JSON.stringify(users));

        showNotification('注册成功！请登录', 'success');

        // 延迟跳转到登录页
        setTimeout(() => {
            window.location.href = 'login.html';
        }, 1500);

    } catch (error) {
        console.error('注册失败:', error);
        showNotification('注册失败，请稍后重试', 'error');
    }
}

/**
 * 用户登录
 */
function login(event) {
    event.preventDefault();

    const usernameInput = document.getElementById('username');
    const passwordInput = document.getElementById('password');

    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    // 表单验证
    if (!username) {
        showError('username', '请输入用户名');
        return;
    }

    if (!password) {
        showError('password', '请输入密码');
        return;
    }

    try {
        // 验证用户信息
        const users = JSON.parse(localStorage.getItem('users') || '{}');
        const user = users[username];

        if (!user) {
            showError('username', '用户名不存在');
            return;
        }

        if (user.password !== password) {
            showError('password', '密码错误');
            return;
        }

        // 保存登录状态
        localStorage.setItem('currentUser', username);
        localStorage.setItem('loginTime', new Date().toISOString());

        showNotification('登录成功！', 'success');

        // 延迟跳转到首页
        setTimeout(() => {
            window.location.href = 'index.html';
        }, 1000);

    } catch (error) {
        console.error('登录失败:', error);
        showNotification('登录失败，请稍后重试', 'error');
    }
}

/**
 * 用户退出
 */
function logout() {
    try {
        localStorage.removeItem('currentUser');
        localStorage.removeItem('loginTime');
        showNotification('已退出登录', 'success');

        // 刷新页面
        setTimeout(() => {
            window.location.reload();
        }, 1000);
    } catch (error) {
        console.error('退出登录失败:', error);
        showNotification('退出失败，请稍后重试', 'error');
    }
}

/**
 * 显示表单错误
 */
function showError(fieldId, message) {
    const field = document.getElementById(fieldId);
    const errorElement = field.parentNode.querySelector('.error');

    if (errorElement) {
        errorElement.textContent = message;
        errorElement.style.display = 'block';
    }

    field.classList.add('error');
    field.focus();

    // 3秒后清除错误提示
    setTimeout(() => {
        if (errorElement) {
            errorElement.style.display = 'none';
        }
        field.classList.remove('error');
    }, 3000);
}

/**
 * 清除表单错误
 */
function clearErrors() {
    const errorElements = document.querySelectorAll('.error');
    errorElements.forEach(el => {
        el.style.display = 'none';
    });

    const inputs = document.querySelectorAll('input.error');
    inputs.forEach(input => {
        input.classList.remove('error');
    });
}

// ====================================
// 轮播图功能
// ====================================

let currentSlide = 0;
let carouselInterval;

/**
 * 初始化轮播图
 */
function initCarousel() {
    const carouselItems = document.querySelectorAll('.carousel-item');
    const indicators = document.querySelectorAll('.indicator');

    if (carouselItems.length === 0) return;

    // 显示当前轮播项
    showSlide(currentSlide);

    // 自动播放
    startCarousel();

    // 鼠标悬停暂停
    const carousel = document.querySelector('.carousel');
    if (carousel) {
        carousel.addEventListener('mouseenter', stopCarousel);
        carousel.addEventListener('mouseleave', startCarousel);
    }
}

/**
 * 显示指定轮播项
 */
function showSlide(index) {
    const carouselItems = document.querySelectorAll('.carousel-item');
    const indicators = document.querySelectorAll('.indicator');

    if (carouselItems.length === 0) return;

    // 确保索引在有效范围内
    if (index >= carouselItems.length) {
        currentSlide = 0;
    } else if (index < 0) {
        currentSlide = carouselItems.length - 1;
    } else {
        currentSlide = index;
    }

    // 更新轮播项
    carouselItems.forEach((item, i) => {
        item.classList.remove('active');
        if (i === currentSlide) {
            item.classList.add('active');
        }
    });

    // 更新指示器
    indicators.forEach((indicator, i) => {
        indicator.classList.remove('active');
        if (i === currentSlide) {
            indicator.classList.add('active');
        }
    });
}

/**
 * 切换到上一张/下一张
 */
function moveCarousel(direction) {
    showSlide(currentSlide + direction);
}

/**
 * 跳转到指定轮播项
 */
function goToSlide(index) {
    showSlide(index);
}

/**
 * 开始自动播放
 */
function startCarousel() {
    stopCarousel();
    carouselInterval = setInterval(() => {
        moveCarousel(1);
    }, 5000);
}

/**
 * 停止自动播放
 */
function stopCarousel() {
    if (carouselInterval) {
        clearInterval(carouselInterval);
    }
}

// ====================================
// 模态框功能
// ====================================

/**
 * 显示模态框
 */
function showModal(content) {
    let modal = document.getElementById('modal');

    if (!modal) {
        // 创建模态框
        modal = document.createElement('div');
        modal.id = 'modal';
        modal.className = 'modal';
        modal.innerHTML = `
            <div class="modal-content">
                <h2 id="modalTitle">提示</h2>
                <p id="modalMessage"></p>
                <div class="modal-actions">
                    <button class="btn btn-secondary" onclick="closeModal()">关闭</button>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }

    // 设置内容
    const titleElement = document.getElementById('modalTitle');
    const messageElement = document.getElementById('modalMessage');

    if (content.title) {
        titleElement.textContent = content.title;
    }
    if (content.message) {
        messageElement.textContent = content.message;
    }

    // 显示模态框
    modal.classList.add('active');

    // 点击背景关闭
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            closeModal();
        }
    });

    // ESC键关闭
    const escHandler = (e) => {
        if (e.key === 'Escape') {
            closeModal();
            document.removeEventListener('keydown', escHandler);
        }
    };
    document.addEventListener('keydown', escHandler);
}

/**
 * 关闭模态框
 */
function closeModal() {
    const modal = document.getElementById('modal');
    if (modal) {
        modal.classList.remove('active');
    }
}

/**
 * 显示确认对话框
 */
function showConfirm(message, callback) {
    let modal = document.getElementById('confirmModal');

    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'confirmModal';
        modal.className = 'modal';
        modal.innerHTML = `
            <div class="modal-content">
                <h2>确认</h2>
                <p id="confirmMessage"></p>
                <div class="modal-actions">
                    <button class="btn btn-secondary" onclick="closeConfirm(false)">取消</button>
                    <button class="btn btn-primary" onclick="closeConfirm(true)">确认</button>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }

    document.getElementById('confirmMessage').textContent = message;
    modal.classList.add('active');

    // 保存回调函数
    window.confirmCallback = callback;

    // 点击背景关闭
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            closeConfirm(false);
        }
    });
}

/**
 * 关闭确认对话框
 */
function closeConfirm(result) {
    const modal = document.getElementById('confirmModal');
    if (modal) {
        modal.classList.remove('active');
    }

    if (window.confirmCallback) {
        window.confirmCallback(result);
        window.confirmCallback = null;
    }
}

// ====================================
// 通知功能
// ====================================

/**
 * 显示通知消息
 */
function showNotification(message, type = 'info') {
    // 移除已存在的通知
    const existingNotification = document.getElementById('notification');
    if (existingNotification) {
        existingNotification.remove();
    }

    // 创建通知元素
    const notification = document.createElement('div');
    notification.id = 'notification';
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span class="notification-icon">${getNotificationIcon(type)}</span>
        <span class="notification-message">${message}</span>
    `;

    // 添加样式
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 16px 24px;
        background: white;
        border-radius: 12px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.16);
        display: flex;
        align-items: center;
        gap: 12px;
        z-index: 9999;
        animation: slideIn 0.3s ease;
        font-size: 14px;
        font-weight: 500;
    `;

    // 根据类型设置颜色
    if (type === 'success') {
        notification.style.borderLeft = '4px solid #00b894';
    } else if (type === 'error') {
        notification.style.borderLeft = '4px solid #ee5253';
    } else {
        notification.style.borderLeft = '4px solid #0984e3';
    }

    // 添加动画样式
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideIn {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        @keyframes slideOut {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(400px);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);

    document.body.appendChild(notification);

    // 3秒后自动移除
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

/**
 * 获取通知图标
 */
function getNotificationIcon(type) {
    switch (type) {
        case 'success':
            return '✓';
        case 'error':
            return '✗';
        default:
            return 'ℹ';
    }
}

// ====================================
// 动态内容加载
// ====================================

/**
 * 动态加载页面内容
 */
function loadContent(type) {
    const contentArea = document.getElementById('contentArea');

    if (!contentArea) {
        console.error('内容区域未找到');
        return;
    }

    // 显示加载动画
    contentArea.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p style="margin-left: 16px; color: #636e72;">加载中...</p>
        </div>
    `;

    // 模拟加载延迟
    setTimeout(() => {
        let content = '';

        switch (type) {
            case 'privacy':
                content = getPrivacyPolicyContent();
                break;
            case 'dispute':
                content = getDisputeResolutionContent();
                break;
            case 'minor':
                content = getMinorProtectionContent();
                break;
            default:
                content = '<p>内容加载失败</p>';
        }

        contentArea.innerHTML = content;
    }, 800);
}

/**
 * 获取隐私政策内容
 */
function getPrivacyPolicyContent() {
    return `
        <h1>隐私政策</h1>
        <p><strong>生效日期：</strong>2026年1月31日</p>

        <h2>1. 信息收集</h2>
        <p>我们收集以下类型的信息：</p>
        <ul>
            <li>您主动提供的信息（如注册时提供的用户名、密码等）</li>
            <li>自动收集的信息（如IP地址、访问日志等）</li>
            <li>使用我们服务时产生的信息（如浏览记录、互动记录等）</li>
        </ul>

        <h2>2. 信息使用</h2>
        <p>我们使用收集的信息用于：</p>
        <ul>
            <li>提供、维护和改进我们的服务</li>
            <li>处理您的请求和交易</li>
            <li>向您发送重要通知和更新</li>
            <li>保护我们和用户的安全</li>
            <li>遵守法律法规要求</li>
        </ul>

        <h2>3. 信息共享</h2>
        <p>我们不会向第三方出售、出租或交易您的个人信息，除非：</p>
        <ul>
            <li>获得您的明确同意</li>
            <li>法律法规要求</li>
            <li>保护我们的权利和财产</li>
            <li>与可信的服务提供商合作（在保密协议下）</li>
        </ul>

        <h2>4. 信息安全</h2>
        <p>我们采取合理的安全措施来保护您的信息，包括：</p>
        <ul>
            <li>使用加密技术保护数据传输</li>
            <li>限制员工访问个人信息</li>
            <li>定期审查安全措施</li>
            <li>制定应急预案</li>
        </ul>

        <h2>5. 您的权利</h2>
        <p>您有权：</p>
        <ul>
            <li>访问您的个人信息</li>
            <li>更正不准确的信息</li>
            <li>删除您的账户和信息</li>
            <li>反对或限制信息处理</li>
            <li>投诉数据使用</li>
        </ul>

        <h2>6. 联系我们</h2>
        <p>如果您对本隐私政策有任何疑问，请联系我们：</p>
        <ul>
            <li>公司名称：南京星颂梦网络科技有限公司</li>
            <li>地址：南京市江宁区沧波门北街99号2幢904室</li>
            <li>电话：13242251671</li>
            <li>邮箱：13242251671@163.com</li>
        </ul>

        <h2>7. 政策更新</h2>
        <p>我们可能会不时更新本隐私政策。更新后的政策将在本页面发布，并在生效日期生效。</p>
    `;
}

/**
 * 获取纠纷处理内容
 */
function getDisputeResolutionContent() {
    return `
        <h1>纠纷处理机制</h1>
        <p><strong>生效日期：</strong>2026年1月31日</p>

        <h2>1. 适用范围</h2>
        <p>本机制适用于用户在使用本平台服务过程中发生的任何纠纷。</p>

        <h2>2. 纠纷类型</h2>
        <p>我们处理的纠纷类型包括但不限于：</p>
        <ul>
            <li>内容质量纠纷</li>
            <li>服务费用纠纷</li>
            <li>账户安全纠纷</li>
            <li>知识产权纠纷</li>
            <li>其他使用过程中的争议</li>
        </ul>

        <h2>3. 处理流程</h2>

        <h3>3.1 提交投诉</h3>
        <p>用户可以通过以下方式提交投诉：</p>
        <ul>
            <li>在线提交：通过平台投诉功能</li>
            <li>邮件投诉：13242251671@163.com</li>
            <li>电话投诉：13242251671</li>
            <li>书面投诉：南京市江宁区沧波门北街99号2幢904室</li>
        </ul>

        <h3>3.2 投诉内容</h3>
        <p>投诉应包含以下信息：</p>
        <ul>
            <li>投诉人姓名和联系方式</li>
            <li>被投诉对象信息</li>
            <li>纠纷事实和经过</li>
            <li>相关证据材料</li>
            <li>投诉请求</li>
        </ul>

        <h3>3.3 受理审查</h3>
        <p>我们将在收到投诉后3个工作日内进行审查，并决定是否受理。</p>

        <h3>3.4 调查处理</h3>
        <p>受理后，我们将：</p>
        <ul>
            <li>收集相关证据</li>
            <li>听取双方陈述</li>
            <li>进行事实核查</li>
            <li>做出处理决定</li>
        </ul>

        <h3>3.5 处理决定</h3>
        <p>处理决定可能包括：</p>
        <ul>
            <li>确认责任方</li>
            <li>要求道歉或赔偿</li>
            <li>调整服务内容</li>
            <li>终止服务关系</li>
            <li>其他合理措施</li>
        </ul>

        <h2>4. 处理时限</h2>
        <ul>
            <li>受理审查：3个工作日</li>
            <li>调查处理：15个工作日</li>
            <li>特殊情况可延长，最长不超过30个工作日</li>
        </ul>

        <h2>5. 救济途径</h2>
        <p>如果您对我们的处理结果不满意，可以通过以下途径寻求救济：</p>
        <ul>
            <li>向消费者协会投诉</li>
            <li>向文化行政部门投诉</li>
            <li>向人民法院起诉</li>
            <li>申请仲裁（如适用）</li>
        </ul>

        <h2>6. 联系方式</h2>
        <ul>
            <li>公司名称：南京星颂梦网络科技有限公司</li>
            <li>地址：南京市江宁区沧波门北街99号2幢904室</li>
            <li>电话：13242251671</li>
            <li>邮箱：13242251671@163.com</li>
        </ul>
    `;
}

/**
 * 获取未成年保护内容
 */
function getMinorProtectionContent() {
    return `
        <h1>未成年人保护措施</h1>
        <p><strong>生效日期：</strong>2026年1月31日</p>

        <h2>1. 适用范围</h2>
        <p>本措施适用于未满18周岁的未成年人用户。</p>

        <h2>2. 身份验证</h2>
        <ul>
            <li>未成年人注册需提供监护人同意</li>
            <li>我们有权要求用户提供身份证明</li>
            <li>疑似未成年人账户将进行身份核实</li>
        </ul>

        <h2>3. 内容限制</h2>
        <ul>
            <li>限制未成年人访问不适合的内容</li>
            <li>提供未成年人专属内容区</li>
            <li>设置内容分级和过滤机制</li>
        </ul>

        <h2>4. 使用时间限制</h2>
        <ul>
            <li>未成年人每日使用时间不超过2小时</li>
            <li>22:00-6:00禁止未成年人使用</li>
            <li>提供使用时间提醒和控制功能</li>
        </ul>

        <h2>5. 消费限制</h2>
        <ul>
            <li>未成年人单次消费不超过50元</li>
            <li>未成年人每月消费不超过200元</li>
            <li>大额消费需监护人同意</li>
        </ul>

        <h2>6. 隐私保护</h2>
        <ul>
            <li>保护未成年人个人信息安全</li>
            <li>不向第三方披露未成年人信息</li>
            <li>监护人可要求删除未成年人信息</li>
        </ul>

        <h2>7. 监护人责任</h2>
        <ul>
            <li>监护人应监督未成年人使用</li>
            <li>监护人应了解平台功能和安全措施</li>
            <li>监护人发现违规行为应及时报告</li>
        </ul>

        <h2>8. 投诉渠道</h2>
        <p>如发现未成年人违规使用或内容问题，请联系我们：</p>
        <ul>
            <li>电话：13242251671</li>
            <li>邮箱：13242251671@163.com</li>
            <li>地址：南京市江宁区沧波门北街99号2幢904室</li>
        </ul>

        <h2>9. 违规处理</h2>
        <ul>
            <li>违规账户将被限制或封禁</li>
            <li>监护人可申请账户恢复</li>
            <li>严重违规将移交相关部门</li>
        </ul>

        <h2>10. 教育引导</h2>
        <ul>
            <li>提供网络素养教育内容</li>
            <li>发布安全使用指南</li>
            <li>与学校、家庭合作保护未成年人</li>
        </ul>
    `;
}

// ====================================
// 充值功能
// ====================================

/**
 * 选择充值金额
 */
function selectRechargeOption(element, amount) {
    // 移除其他选项的选中状态
    document.querySelectorAll('.recharge-option').forEach(opt => {
        opt.classList.remove('selected');
    });

    // 添加选中状态
    element.classList.add('selected');

    // 保存选择的金额
    window.selectedAmount = amount;
}

/**
 * 充值
 */
function recharge() {
    const currentUser = localStorage.getItem('currentUser');

    if (!currentUser) {
        showNotification('请先登录', 'error');
        return;
    }

    if (!window.selectedAmount) {
        showNotification('请选择充值金额', 'error');
        return;
    }

    // 显示充值提示
    showModal({
        title: '充值功能',
        message: '充值功能暂未开放，敬请期待！'
    });
}

// ====================================
// 后台管理功能
// ====================================

/**
 * 切换后台管理面板
 */
function switchAdminPanel(panelId) {
    // 更新导航激活状态
    document.querySelectorAll('.admin-nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('data-panel') === panelId) {
            link.classList.add('active');
        }
    });

    // 隐藏所有面板
    document.querySelectorAll('.admin-panel').forEach(panel => {
        panel.style.display = 'none';
    });

    // 显示目标面板
    const targetPanel = document.getElementById(panelId);
    if (targetPanel) {
        targetPanel.style.display = 'block';
    }
}

/**
 * 后台用户管理
 */
function deleteUser(userId) {
    showConfirm('确定要删除该用户吗？', (result) => {
        if (result) {
            showNotification('用户已删除', 'success');
        }
    });
}

/**
 * 后台视频管理
 */
function deleteVideo(videoId) {
    showConfirm('确定要删除该视频吗？', (result) => {
        if (result) {
            showNotification('视频已删除', 'success');
        }
    });
}

/**
 * 后台订单管理
 */
function deleteOrder(orderId) {
    showConfirm('确定要删除该订单吗？', (result) => {
        if (result) {
            showNotification('订单已删除', 'success');
        }
    });
}

// ====================================
// 工具函数
// ====================================

/**
 * 格式化日期
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diff = now - date;

    const seconds = Math.floor(diff / 1000);
    const minutes = Math.floor(seconds / 60);
    const hours = Math.floor(minutes / 60);
    const days = Math.floor(hours / 24);

    if (days > 0) {
        return `${days}天前`;
    } else if (hours > 0) {
        return `${hours}小时前`;
    } else if (minutes > 0) {
        return `${minutes}分钟前`;
    } else {
        return '刚刚';
    }
}

/**
 * 格式化数字
 */
function formatNumber(num) {
    if (num >= 100000000) {
        return (num / 100000000).toFixed(1) + '亿';
    } else if (num >= 10000) {
        return (num / 10000).toFixed(1) + '万';
    } else {
        return num.toString();
    }
}

/**
 * 防抖函数
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * 节流函数
 */
function throttle(func, limit) {
    let inThrottle;
    return function executedFunction(...args) {
        if (!inThrottle) {
            func(...args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// ====================================
// 页面初始化
// ====================================

/**
 * 页面加载完成后执行
 */
document.addEventListener('DOMContentLoaded', function() {
    // 检查登录状态
    checkLoginStatus();

    // 初始化轮播图
    initCarousel();

    // 如果是登录页，检查是否已登录
    if (window.location.pathname.includes('login.html')) {
        const currentUser = localStorage.getItem('currentUser');
        if (currentUser) {
            window.location.href = 'index.html';
        }
    }

    // 如果是注册页，检查是否已登录
    if (window.location.pathname.includes('register.html')) {
        const currentUser = localStorage.getItem('currentUser');
        if (currentUser) {
            window.location.href = 'index.html';
        }
    }

    // 如果是充值中心，检查登录状态并显示余额
    if (window.location.pathname.includes('recharge-center.html')) {
        const balanceElement = document.getElementById('balance');
        if (balanceElement) {
            balanceElement.textContent = '¥0.00';
        }
    }

    // 如果是后台管理，检查登录状态
    if (window.location.pathname.includes('admin.html')) {
        const currentUser = localStorage.getItem('currentUser');
        if (!currentUser) {
            window.location.href = 'login.html';
        }
    }

    // 如果是动态内容页面，加载内容
    if (window.location.pathname.includes('privacy-policy.html')) {
        loadContent('privacy');
    } else if (window.location.pathname.includes('dispute-resolution.html')) {
        loadContent('dispute');
    } else if (window.location.pathname.includes('minor-protection.html')) {
        loadContent('minor');
    }
});

/**
 * 页面卸载前执行
 */
window.addEventListener('beforeunload', function() {
    // 停止轮播图
    stopCarousel();
});